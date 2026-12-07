"""Go static analyzer powered by tree-sitter-go."""

from __future__ import annotations

import tree_sitter_go as tsgo
from tree_sitter import Node

from docagent.analyzers.base import BaseAnalyzer, infer_layer, module_name_from_path
from docagent.analyzers.treesitter_utils import (
    extract_preceding_comments,
    make_parser,
    node_text,
)
from docagent.ir.models import (
    DependencyIR,
    FieldIR,
    Language,
    ModuleIR,
    ParameterIR,
    SchemaIR,
    SourceLocation,
    SymbolIR,
    SymbolKind,
    Visibility,
)
from docagent.scanner.scanner import ScannedFile


def _go_visibility(name: str) -> Visibility:
    """Go exports identifiers starting with an uppercase letter."""
    return Visibility.PUBLIC if name[:1].isupper() else Visibility.INTERNAL


class GoAnalyzer(BaseAnalyzer):
    """Static analyzer for Go source files using tree-sitter-go."""

    language = Language.GO

    def __init__(self) -> None:
        """Initialize tree-sitter parser for Go."""
        self._parser = make_parser(tsgo.language())

    def analyze_source(self, source: str, file_info: ScannedFile) -> ModuleIR:
        """Parse Go source into a ModuleIR."""
        rel_path = file_info.relative_path
        source_bytes = source.encode("utf-8", errors="replace")
        tree = self._parser.parse(source_bytes)

        symbols: list[SymbolIR] = []
        schemas: list[SchemaIR] = []
        dependencies: list[DependencyIR] = []
        parse_errors: list[str] = []

        if tree.root_node.has_error:
            parse_errors.append(f"Tree-sitter reported syntax errors in {rel_path}")

        for child in tree.root_node.children:
            if child.type == "import_declaration":
                dependencies.extend(self._extract_imports(child, source_bytes, rel_path))
            elif child.type == "function_declaration":
                sym = self._extract_function(child, source_bytes, rel_path)
                if sym is not None:
                    symbols.append(sym)
            elif child.type == "method_declaration":
                sym = self._extract_method(child, source_bytes, rel_path)
                if sym is not None:
                    symbols.append(sym)
            elif child.type == "type_declaration":
                syms, scs = self._extract_type_declaration(child, source_bytes, rel_path)
                symbols.extend(syms)
                schemas.extend(scs)

        module = ModuleIR(
            path=rel_path,
            name=module_name_from_path(rel_path),
            language=Language.GO,
            sha256=file_info.sha256,
            layer=infer_layer(rel_path),
            symbols=symbols,
            schemas=schemas,
            dependencies=dependencies,
            parse_errors=parse_errors,
            lines_of_code=len(source.splitlines()),
        )
        module.sort_deterministic()
        return module

    def _extract_imports(self, node: Node, source_bytes: bytes, rel_path: str) -> list[DependencyIR]:
        """Extract single or grouped Go import specifications."""
        deps: list[DependencyIR] = []
        stack = [node]
        while stack:
            curr = stack.pop()
            if curr.type == "import_spec":
                path_node = curr.child_by_field_name("path")
                target = node_text(path_node, source_bytes).strip('"')
                if target:
                    deps.append(
                        DependencyIR(
                            source_module=rel_path,
                            target_module=target,
                            is_external="." in target.split("/")[0] or "/" not in target,
                            kind="go_import",
                        )
                    )
            else:
                stack.extend(curr.children)
        return deps

    def _extract_params(self, params_node: Node | None, source_bytes: bytes) -> list[ParameterIR]:
        """Extract Go parameter list."""
        if params_node is None:
            return []
        params: list[ParameterIR] = []
        for child in params_node.children:
            if child.type != "parameter_declaration":
                continue
            type_node = child.child_by_field_name("type")
            ptype = node_text(type_node, source_bytes) or None
            names = [node_text(sub, source_bytes) for sub in child.children if sub.type == "identifier"]
            if not names:
                params.append(ParameterIR(name="_", type_annotation=ptype, required=True))
            else:
                for pname in names:
                    params.append(ParameterIR(name=pname, type_annotation=ptype, required=True))
        return params

    def _extract_function(self, node: Node, source_bytes: bytes, rel_path: str) -> SymbolIR | None:
        """Extract top-level Go function declaration."""
        name_node = node.child_by_field_name("name")
        fname = node_text(name_node, source_bytes)
        if not fname:
            return None
        params = self._extract_params(node.child_by_field_name("parameters"), source_bytes)
        res_node = node.child_by_field_name("result")
        ret_type = node_text(res_node, source_bytes) or None
        param_sig = ", ".join(f"{p.name} {p.type_annotation or ''}".strip() for p in params)
        sig = f"func {fname}({param_sig})" + (f" {ret_type}" if ret_type else "")
        return SymbolIR(
            id=f"{rel_path}::{fname}",
            name=fname,
            qualified_name=fname,
            kind=SymbolKind.FUNCTION,
            visibility=_go_visibility(fname),
            signature=sig,
            parameters=params,
            return_type=ret_type,
            docstring=extract_preceding_comments(node, source_bytes),
            location=SourceLocation(
                file_path=rel_path,
                start_line=node.start_point[0] + 1,
                end_line=node.end_point[0] + 1,
            ),
        )

    def _extract_method(self, node: Node, source_bytes: bytes, rel_path: str) -> SymbolIR | None:
        """Extract Go method with receiver."""
        name_node = node.child_by_field_name("name")
        mname = node_text(name_node, source_bytes)
        if not mname:
            return None
        recv_node = node.child_by_field_name("receiver")
        recv_txt = node_text(recv_node, source_bytes)
        recv_type = recv_txt.strip("() ").split()[-1].lstrip("*") if recv_txt else "Receiver"
        params = self._extract_params(node.child_by_field_name("parameters"), source_bytes)
        res_node = node.child_by_field_name("result")
        ret_type = node_text(res_node, source_bytes) or None
        qual = f"{recv_type}.{mname}"
        param_sig = ", ".join(f"{p.name} {p.type_annotation or ''}".strip() for p in params)
        sig = f"func {recv_txt} {mname}({param_sig})" + (f" {ret_type}" if ret_type else "")
        return SymbolIR(
            id=f"{rel_path}::{qual}",
            name=mname,
            qualified_name=qual,
            kind=SymbolKind.METHOD,
            visibility=_go_visibility(mname),
            signature=sig,
            parameters=params,
            return_type=ret_type,
            docstring=extract_preceding_comments(node, source_bytes),
            location=SourceLocation(
                file_path=rel_path,
                start_line=node.start_point[0] + 1,
                end_line=node.end_point[0] + 1,
            ),
        )

    def _extract_type_declaration(
        self, node: Node, source_bytes: bytes, rel_path: str
    ) -> tuple[list[SymbolIR], list[SchemaIR]]:
        """Extract Go struct and interface type declarations."""
        symbols: list[SymbolIR] = []
        schemas: list[SchemaIR] = []
        doc = extract_preceding_comments(node, source_bytes)

        for child in node.children:
            if child.type != "type_spec":
                continue
            name_node = child.child_by_field_name("name")
            tname = node_text(name_node, source_bytes)
            type_node = child.child_by_field_name("type")
            if not tname or type_node is None:
                continue

            loc = SourceLocation(
                file_path=rel_path,
                start_line=child.start_point[0] + 1,
                end_line=child.end_point[0] + 1,
            )

            if type_node.type == "struct_type":
                fields = self._extract_struct_fields(type_node, source_bytes)
                symbols.append(
                    SymbolIR(
                        id=f"{rel_path}::{tname}",
                        name=tname,
                        qualified_name=tname,
                        kind=SymbolKind.STRUCT,
                        visibility=_go_visibility(tname),
                        signature=f"type {tname} struct",
                        docstring=doc,
                        location=loc,
                    )
                )
                schemas.append(
                    SchemaIR(
                        name=tname,
                        module_path=rel_path,
                        kind="go_struct",
                        fields=fields,
                        description=doc,
                        location=loc,
                    )
                )
            elif type_node.type == "interface_type":
                symbols.append(
                    SymbolIR(
                        id=f"{rel_path}::{tname}",
                        name=tname,
                        qualified_name=tname,
                        kind=SymbolKind.INTERFACE,
                        visibility=_go_visibility(tname),
                        signature=f"type {tname} interface",
                        docstring=doc,
                        location=loc,
                    )
                )
        return symbols, schemas

    def _extract_struct_fields(self, struct_node: Node, source_bytes: bytes) -> list[FieldIR]:
        """Extract fields from a Go struct_type node."""
        fields: list[FieldIR] = []
        for child in struct_node.children:
            if child.type == "field_declaration_list":
                for decl in child.children:
                    if decl.type != "field_declaration":
                        continue
                    fname_node = decl.child_by_field_name("name")
                    ftype_node = decl.child_by_field_name("type")
                    fname = node_text(fname_node, source_bytes)
                    ftype = node_text(ftype_node, source_bytes) or None
                    if fname:
                        fields.append(
                            FieldIR(
                                name=fname,
                                type_annotation=ftype,
                                required=not (ftype or "").startswith("*"),
                            )
                        )
        return fields
