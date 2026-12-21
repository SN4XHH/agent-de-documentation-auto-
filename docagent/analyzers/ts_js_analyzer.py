"""TypeScript and JavaScript static analyzer powered by tree-sitter."""

from __future__ import annotations

import re

import tree_sitter_javascript as tsjs
import tree_sitter_typescript as tsts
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


class TypeScriptJavaScriptAnalyzer(BaseAnalyzer):
    """Static analyzer for TypeScript (.ts/.tsx) and JavaScript (.js/.jsx) files."""

    language = Language.TYPESCRIPT

    def __init__(self, target_language: Language = Language.TYPESCRIPT) -> None:
        """Initialize tree-sitter parsers for TS, TSX, and JS."""
        self.language = target_language
        self._ts_parser = make_parser(tsts.language_typescript())
        self._tsx_parser = make_parser(tsts.language_tsx())
        self._js_parser = make_parser(tsjs.language())

    def analyze_source(self, source: str, file_info: ScannedFile) -> ModuleIR:
        """Parse TypeScript/JavaScript source into a ModuleIR."""
        rel_path = file_info.relative_path
        source_bytes = source.encode("utf-8", errors="replace")
        if file_info.language == Language.JAVASCRIPT:
            parser = self._js_parser
        elif rel_path.endswith(".tsx"):
            parser = self._tsx_parser
        else:
            parser = self._ts_parser

        tree = parser.parse(source_bytes)
        symbols: list[SymbolIR] = []
        schemas: list[SchemaIR] = []
        dependencies: list[DependencyIR] = []
        parse_errors: list[str] = []

        if tree.root_node.has_error:
            parse_errors.append(f"Tree-sitter reported syntax errors in {rel_path}")

        for child in tree.root_node.children:
            self._process_top_level(
                node=child,
                source_bytes=source_bytes,
                rel_path=rel_path,
                symbols=symbols,
                schemas=schemas,
                dependencies=dependencies,
            )

        module = ModuleIR(
            path=rel_path,
            name=module_name_from_path(rel_path),
            language=file_info.language,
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

    def _process_top_level(
        self,
        node: Node,
        source_bytes: bytes,
        rel_path: str,
        symbols: list[SymbolIR],
        schemas: list[SchemaIR],
        dependencies: list[DependencyIR],
        exported: bool = False,
        leading_doc: str | None = None,
        extra_decorators: list[str] | None = None,
    ) -> None:
        """Extract top-level declarations, exports, and imports."""
        ntype = node.type

        if ntype == "import_statement":
            dep = self._extract_import(node, source_bytes, rel_path)
            if dep is not None:
                dependencies.append(dep)
            return

        if ntype == "export_statement":
            doc = extract_preceding_comments(node, source_bytes)
            export_decs = [node_text(c, source_bytes).strip() for c in node.children if c.type == "decorator"]
            for sub in node.children:
                if sub.type in {
                    "function_declaration",
                    "class_declaration",
                    "interface_declaration",
                    "type_alias_declaration",
                    "enum_declaration",
                    "lexical_declaration",
                }:
                    self._process_top_level(
                        node=sub,
                        source_bytes=source_bytes,
                        rel_path=rel_path,
                        symbols=symbols,
                        schemas=schemas,
                        dependencies=dependencies,
                        exported=True,
                        leading_doc=doc,
                        extra_decorators=export_decs,
                    )
            return

        doc = leading_doc or extract_preceding_comments(node, source_bytes)
        vis = Visibility.PUBLIC if exported else Visibility.INTERNAL

        if ntype == "function_declaration":
            sym = self._extract_function(node, source_bytes, rel_path, vis=vis, doc=doc)
            if sym is not None:
                symbols.append(sym)
        elif ntype == "class_declaration":
            sym, schema = self._extract_class(
                node,
                source_bytes,
                rel_path,
                vis=vis,
                doc=doc,
                extra_decorators=extra_decorators,
            )
            if sym is not None:
                symbols.append(sym)
            if schema is not None:
                schemas.append(schema)
        elif ntype == "interface_declaration":
            sym, schema = self._extract_interface(node, source_bytes, rel_path, vis=vis, doc=doc)
            if sym is not None:
                symbols.append(sym)
            if schema is not None:
                schemas.append(schema)
        elif ntype == "type_alias_declaration":
            sym = self._extract_type_alias(node, source_bytes, rel_path, vis=vis, doc=doc)
            if sym is not None:
                symbols.append(sym)
        elif ntype == "enum_declaration":
            sym, schema = self._extract_enum(node, source_bytes, rel_path, vis=vis, doc=doc)
            if sym is not None:
                symbols.append(sym)
            if schema is not None:
                schemas.append(schema)
        elif ntype == "lexical_declaration":
            self._extract_lexical(node, source_bytes, rel_path, vis, doc, symbols, dependencies)

    def _extract_import(self, node: Node, source_bytes: bytes, rel_path: str) -> DependencyIR | None:
        """Extract ES module import statement into a DependencyIR."""
        source_node = node.child_by_field_name("source")
        target = node_text(source_node, source_bytes).strip("'\"")
        if not target:
            return None
        imported: list[str] = []
        raw = node_text(node, source_bytes)
        match = re.search(r"\{([^}]+)\}", raw)
        if match:
            imported = [part.strip().split(" as ")[0].strip() for part in match.group(1).split(",") if part.strip()]
        return DependencyIR(
            source_module=rel_path,
            target_module=target,
            imported_symbols=imported,
            is_external=not target.startswith("."),
            kind="es_import",
        )

    def _extract_parameters(self, params_node: Node | None, source_bytes: bytes) -> list[ParameterIR]:
        """Extract TS/JS function or method parameters."""
        if params_node is None:
            return []
        params: list[ParameterIR] = []
        for child in params_node.children:
            if child.type not in {"required_parameter", "optional_parameter", "rest_pattern", "identifier"}:
                continue
            if child.type == "identifier":
                params.append(ParameterIR(name=node_text(child, source_bytes), required=True))
                continue
            raw_param = node_text(child, source_bytes)
            is_optional = child.type == "optional_parameter" or "?" in raw_param or "=" in raw_param
            name_node = child.child_by_field_name("pattern") or child.child_by_field_name("name")
            pname = (
                node_text(name_node, source_bytes)
                if name_node
                else raw_param.split(":")[0].split("=")[0].strip().removeprefix("...")
            )
            pname = pname.rstrip("?")
            pname = " ".join(pname.split())
            type_node = child.child_by_field_name("type")
            ptype = node_text(type_node, source_bytes).lstrip(":").strip() if type_node else None
            val_node = child.child_by_field_name("value")
            pval = " ".join(node_text(val_node, source_bytes).split()) if val_node else None
            params.append(
                ParameterIR(
                    name=pname,
                    type_annotation=ptype,
                    default_value=pval,
                    required=not is_optional,
                    kind="var_positional" if child.type == "rest_pattern" else "positional",
                )
            )
        return params

    def _extract_function(
        self,
        node: Node,
        source_bytes: bytes,
        rel_path: str,
        vis: Visibility,
        doc: str | None,
    ) -> SymbolIR | None:
        """Extract a TS/JS function_declaration."""
        name_node = node.child_by_field_name("name")
        fname = node_text(name_node, source_bytes)
        if not fname:
            return None
        params = self._extract_parameters(node.child_by_field_name("parameters"), source_bytes)
        ret_node = node.child_by_field_name("return_type")
        ret_type = node_text(ret_node, source_bytes).lstrip(":").strip() if ret_node else None
        is_async = "async " in node_text(node, source_bytes).split("function")[0]
        param_sig = ", ".join(f"{p.name}{': ' + p.type_annotation if p.type_annotation else ''}" for p in params)
        sig = f"{'async ' if is_async else ''}function {fname}({param_sig})" + (f": {ret_type}" if ret_type else "")
        return SymbolIR(
            id=f"{rel_path}::{fname}",
            name=fname,
            qualified_name=fname,
            kind=SymbolKind.FUNCTION,
            visibility=vis,
            signature=sig,
            parameters=params,
            return_type=ret_type,
            docstring=doc,
            is_async=is_async,
            location=SourceLocation(
                file_path=rel_path,
                start_line=node.start_point[0] + 1,
                end_line=node.end_point[0] + 1,
            ),
        )

    def _extract_class(
        self,
        node: Node,
        source_bytes: bytes,
        rel_path: str,
        vis: Visibility,
        doc: str | None,
        extra_decorators: list[str] | None = None,
    ) -> tuple[SymbolIR | None, SchemaIR | None]:
        """Extract a TS/JS class, its decorators, methods, and fields."""
        name_node = node.child_by_field_name("name")
        cname = node_text(name_node, source_bytes)
        if not cname:
            return None, None

        decorators = list(extra_decorators or []) + [
            node_text(c, source_bytes).strip() for c in node.children if c.type == "decorator"
        ]
        children: list[SymbolIR] = []
        fields: list[FieldIR] = []

        body = node.child_by_field_name("body")
        if body is not None:
            pending_decs: list[str] = []
            for member in body.children:
                if member.type == "decorator":
                    pending_decs.append(node_text(member, source_bytes).strip())
                    continue
                if member.type == "method_definition":
                    mname_node = member.child_by_field_name("name")
                    mname = node_text(mname_node, source_bytes)
                    if not mname:
                        pending_decs.clear()
                        continue
                    mparams = self._extract_parameters(member.child_by_field_name("parameters"), source_bytes)
                    mret_node = member.child_by_field_name("return_type")
                    mret = node_text(mret_node, source_bytes).lstrip(":").strip() if mret_node else None
                    mdecs = pending_decs + [
                        node_text(c, source_bytes).strip() for c in member.children if c.type == "decorator"
                    ]
                    pending_decs = []
                    m_is_async = "async " in node_text(member, source_bytes).split(mname)[0]
                    param_sig = ", ".join(
                        f"{p.name}{': ' + p.type_annotation if p.type_annotation else ''}" for p in mparams
                    )
                    children.append(
                        SymbolIR(
                            id=f"{rel_path}::{cname}.{mname}",
                            name=mname,
                            qualified_name=f"{cname}.{mname}",
                            kind=SymbolKind.METHOD,
                            visibility=Visibility.PRIVATE if mname.startswith("_") else Visibility.PUBLIC,
                            signature=(
                                f"{'async ' if m_is_async else ''}{mname}({param_sig})" + (f": {mret}" if mret else "")
                            ),
                            parameters=mparams,
                            return_type=mret,
                            decorators=mdecs,
                            docstring=extract_preceding_comments(member, source_bytes),
                            is_async=m_is_async,
                            location=SourceLocation(
                                file_path=rel_path,
                                start_line=member.start_point[0] + 1,
                                end_line=member.end_point[0] + 1,
                            ),
                        )
                    )
                elif member.type in {"public_field_definition", "field_definition"}:
                    pending_decs.clear()
                    fname_node = member.child_by_field_name("name")
                    fname = node_text(fname_node, source_bytes)
                    ftype_node = member.child_by_field_name("type")
                    ftype = node_text(ftype_node, source_bytes).lstrip(":").strip() if ftype_node else None
                    if fname:
                        raw_m = node_text(member, source_bytes)
                        fields.append(
                            FieldIR(
                                name=fname,
                                type_annotation=ftype,
                                required="?" not in raw_m.split(":")[0],
                            )
                        )
                else:
                    pending_decs.clear()

        sym = SymbolIR(
            id=f"{rel_path}::{cname}",
            name=cname,
            qualified_name=cname,
            kind=SymbolKind.CLASS,
            visibility=vis,
            signature=f"class {cname}",
            decorators=decorators,
            docstring=doc,
            children=children,
            location=SourceLocation(
                file_path=rel_path,
                start_line=node.start_point[0] + 1,
                end_line=node.end_point[0] + 1,
            ),
        )
        schema = (
            SchemaIR(
                name=cname,
                module_path=rel_path,
                kind="dto" if "dto" in cname.lower() else "other",
                fields=fields,
                description=doc,
                location=sym.location,
            )
            if fields
            else None
        )
        return sym, schema

    def _extract_interface(
        self,
        node: Node,
        source_bytes: bytes,
        rel_path: str,
        vis: Visibility,
        doc: str | None,
    ) -> tuple[SymbolIR | None, SchemaIR | None]:
        """Extract a TypeScript interface into SymbolIR and SchemaIR."""
        name_node = node.child_by_field_name("name")
        iname = node_text(name_node, source_bytes)
        if not iname:
            return None, None

        fields: list[FieldIR] = []
        body = node.child_by_field_name("body")
        if body is not None:
            for member in body.children:
                if member.type == "property_signature":
                    fname_node = member.child_by_field_name("name")
                    fname = node_text(fname_node, source_bytes)
                    ftype_node = member.child_by_field_name("type")
                    ftype = node_text(ftype_node, source_bytes).lstrip(":").strip() if ftype_node else None
                    raw_prop = node_text(member, source_bytes)
                    if fname:
                        fields.append(
                            FieldIR(
                                name=fname,
                                type_annotation=ftype,
                                required="?" not in raw_prop.split(":")[0],
                            )
                        )

        loc = SourceLocation(
            file_path=rel_path,
            start_line=node.start_point[0] + 1,
            end_line=node.end_point[0] + 1,
        )
        sym = SymbolIR(
            id=f"{rel_path}::{iname}",
            name=iname,
            qualified_name=iname,
            kind=SymbolKind.INTERFACE,
            visibility=vis,
            signature=f"interface {iname}",
            docstring=doc,
            location=loc,
        )
        schema = SchemaIR(
            name=iname,
            module_path=rel_path,
            kind="ts_interface",
            fields=fields,
            description=doc,
            location=loc,
        )
        return sym, schema

    def _extract_type_alias(
        self,
        node: Node,
        source_bytes: bytes,
        rel_path: str,
        vis: Visibility,
        doc: str | None,
    ) -> SymbolIR | None:
        """Extract a TypeScript type alias declaration."""
        name_node = node.child_by_field_name("name")
        tname = node_text(name_node, source_bytes)
        if not tname:
            return None
        val_node = node.child_by_field_name("value")
        val_txt = node_text(val_node, source_bytes)
        return SymbolIR(
            id=f"{rel_path}::{tname}",
            name=tname,
            qualified_name=tname,
            kind=SymbolKind.TYPE_ALIAS,
            visibility=vis,
            signature=f"type {tname} = {val_txt}" if val_txt else f"type {tname}",
            docstring=doc,
            location=SourceLocation(
                file_path=rel_path,
                start_line=node.start_point[0] + 1,
                end_line=node.end_point[0] + 1,
            ),
        )

    def _extract_enum(
        self,
        node: Node,
        source_bytes: bytes,
        rel_path: str,
        vis: Visibility,
        doc: str | None,
    ) -> tuple[SymbolIR | None, SchemaIR | None]:
        """Extract a TypeScript enum declaration."""
        name_node = node.child_by_field_name("name")
        ename = node_text(name_node, source_bytes)
        if not ename:
            return None, None
        values: list[str] = []
        body = node.child_by_field_name("body")
        if body is not None:
            for member in body.children:
                if member.type in {"property_identifier", "enum_assignment"}:
                    values.append(node_text(member, source_bytes).strip())

        loc = SourceLocation(
            file_path=rel_path,
            start_line=node.start_point[0] + 1,
            end_line=node.end_point[0] + 1,
        )
        sym = SymbolIR(
            id=f"{rel_path}::{ename}",
            name=ename,
            qualified_name=ename,
            kind=SymbolKind.ENUM,
            visibility=vis,
            signature=f"enum {ename}",
            docstring=doc,
            location=loc,
        )
        schema = SchemaIR(
            name=ename,
            module_path=rel_path,
            kind="enum",
            enum_values=values,
            description=doc,
            location=loc,
        )
        return sym, schema

    def _extract_lexical(
        self,
        node: Node,
        source_bytes: bytes,
        rel_path: str,
        vis: Visibility,
        doc: str | None,
        symbols: list[SymbolIR],
        dependencies: list[DependencyIR],
    ) -> None:
        """Extract arrow functions and CommonJS require() calls in const/let declarations."""
        for decl in node.children:
            if decl.type != "variable_declarator":
                continue
            name_node = decl.child_by_field_name("name")
            val_node = decl.child_by_field_name("value")
            vname = node_text(name_node, source_bytes)
            if not vname or val_node is None:
                continue
            val_text = node_text(val_node, source_bytes)
            req_match = re.match(r"""^require\(\s*['"]([^'"]+)['"]\s*\)$""", val_text.strip())
            if req_match:
                target = req_match.group(1)
                dependencies.append(
                    DependencyIR(
                        source_module=rel_path,
                        target_module=target,
                        imported_symbols=[vname],
                        is_external=not target.startswith("."),
                        kind="require",
                    )
                )
                continue
            if val_node.type == "arrow_function":
                params = self._extract_parameters(val_node.child_by_field_name("parameters"), source_bytes)
                ret_node = val_node.child_by_field_name("return_type")
                ret_type = node_text(ret_node, source_bytes).lstrip(":").strip() if ret_node else None
                is_async = val_text.lstrip().startswith("async ")
                param_sig = ", ".join(f"{p.name}{': ' + p.type_annotation if p.type_annotation else ''}" for p in params)
                symbols.append(
                    SymbolIR(
                        id=f"{rel_path}::{vname}",
                        name=vname,
                        qualified_name=vname,
                        kind=SymbolKind.FUNCTION,
                        visibility=vis,
                        signature=f"{'async ' if is_async else ''}const {vname} = ({param_sig})"
                        + (f": {ret_type}" if ret_type else ""),
                        parameters=params,
                        return_type=ret_type,
                        docstring=doc,
                        is_async=is_async,
                        location=SourceLocation(
                            file_path=rel_path,
                            start_line=node.start_point[0] + 1,
                            end_line=node.end_point[0] + 1,
                        ),
                    )
                )
