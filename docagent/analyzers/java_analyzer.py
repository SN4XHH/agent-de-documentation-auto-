"""Java static analyzer powered by tree-sitter-java."""

from __future__ import annotations

import tree_sitter_java as tsjava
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


def _java_visibility(modifiers_text: str) -> Visibility:
    """Infer Java visibility from modifier keywords."""
    if "private" in modifiers_text:
        return Visibility.PRIVATE
    if "protected" in modifiers_text:
        return Visibility.PROTECTED
    if "public" in modifiers_text:
        return Visibility.PUBLIC
    return Visibility.INTERNAL


def _extract_annotations(node: Node, source_bytes: bytes) -> list[str]:
    """Extract Java annotations from a declaration's modifiers node."""
    annotations: list[str] = []
    for child in node.children:
        if child.type == "modifiers":
            for mod in child.children:
                if mod.type in {"marker_annotation", "annotation"}:
                    annotations.append(node_text(mod, source_bytes).strip())
    return annotations


class JavaAnalyzer(BaseAnalyzer):
    """Static analyzer for Java source files using tree-sitter-java."""

    language = Language.JAVA

    def __init__(self) -> None:
        """Initialize tree-sitter parser for Java."""
        self._parser = make_parser(tsjava.language())

    def analyze_source(self, source: str, file_info: ScannedFile) -> ModuleIR:
        """Parse Java source into a ModuleIR."""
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
                raw = node_text(child, source_bytes)
                target = raw.replace("import", "").replace("static", "").rstrip(";").strip()
                if target:
                    dependencies.append(
                        DependencyIR(
                            source_module=rel_path,
                            target_module=target,
                            is_external=True,
                            kind="java_import",
                        )
                    )
            elif child.type in {"class_declaration", "interface_declaration", "enum_declaration", "record_declaration"}:
                sym, schema = self._extract_type(child, source_bytes, rel_path)
                if sym is not None:
                    symbols.append(sym)
                if schema is not None:
                    schemas.append(schema)

        module = ModuleIR(
            path=rel_path,
            name=module_name_from_path(rel_path),
            language=Language.JAVA,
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

    def _extract_type(self, node: Node, source_bytes: bytes, rel_path: str) -> tuple[SymbolIR | None, SchemaIR | None]:
        """Extract Java class, interface, enum, or record."""
        name_node = node.child_by_field_name("name")
        tname = node_text(name_node, source_bytes)
        if not tname:
            return None, None

        mod_node = next((c for c in node.children if c.type == "modifiers"), None)
        mod_text = node_text(mod_node, source_bytes)
        vis = _java_visibility(mod_text)
        annotations = _extract_annotations(node, source_bytes)
        doc = extract_preceding_comments(node, source_bytes)

        kind = (
            SymbolKind.INTERFACE
            if node.type == "interface_declaration"
            else SymbolKind.ENUM
            if node.type == "enum_declaration"
            else SymbolKind.CLASS
        )

        children: list[SymbolIR] = []
        fields: list[FieldIR] = []
        enum_values: list[str] = []

        body = node.child_by_field_name("body")
        if body is not None:
            for member in body.children:
                if member.type == "method_declaration":
                    m_sym = self._extract_method(member, source_bytes, rel_path, tname)
                    if m_sym is not None:
                        children.append(m_sym)
                elif member.type == "field_declaration":
                    ftype_node = member.child_by_field_name("type")
                    ftype = node_text(ftype_node, source_bytes) or None
                    for sub in member.children:
                        if sub.type == "variable_declarator":
                            fname_node = sub.child_by_field_name("name")
                            fname = node_text(fname_node, source_bytes)
                            if fname:
                                fields.append(
                                    FieldIR(
                                        name=fname,
                                        type_annotation=ftype,
                                        required=True,
                                    )
                                )
                elif member.type == "enum_constant":
                    cname_node = member.child_by_field_name("name")
                    cval = node_text(cname_node, source_bytes)
                    if cval:
                        enum_values.append(cval)

        loc = SourceLocation(
            file_path=rel_path,
            start_line=node.start_point[0] + 1,
            end_line=node.end_point[0] + 1,
        )
        sym = SymbolIR(
            id=f"{rel_path}::{tname}",
            name=tname,
            qualified_name=tname,
            kind=kind,
            visibility=vis,
            signature=f"{kind.value} {tname}",
            decorators=annotations,
            docstring=doc,
            children=children,
            location=loc,
        )

        schema: SchemaIR | None = None
        if kind == SymbolKind.ENUM:
            schema = SchemaIR(
                name=tname,
                module_path=rel_path,
                kind="enum",
                enum_values=enum_values,
                description=doc,
                location=loc,
            )
        elif fields:
            is_dto = "dto" in tname.lower() or any("Entity" in a or "Schema" in a for a in annotations)
            schema = SchemaIR(
                name=tname,
                module_path=rel_path,
                kind="dto" if is_dto else "java_class",
                fields=fields,
                description=doc,
                location=loc,
            )
        return sym, schema

    def _extract_method(
        self,
        node: Node,
        source_bytes: bytes,
        rel_path: str,
        class_name: str,
    ) -> SymbolIR | None:
        """Extract a Java method declaration."""
        name_node = node.child_by_field_name("name")
        mname = node_text(name_node, source_bytes)
        if not mname:
            return None

        mod_node = next((c for c in node.children if c.type == "modifiers"), None)
        vis = _java_visibility(node_text(mod_node, source_bytes))
        annotations = _extract_annotations(node, source_bytes)
        ret_node = node.child_by_field_name("type")
        ret_type = node_text(ret_node, source_bytes) or None
        params = self._extract_params(node.child_by_field_name("parameters"), source_bytes)
        qual = f"{class_name}.{mname}"
        param_sig = ", ".join(f"{p.type_annotation or 'Object'} {p.name}" for p in params)
        return SymbolIR(
            id=f"{rel_path}::{qual}",
            name=mname,
            qualified_name=qual,
            kind=SymbolKind.METHOD,
            visibility=vis,
            signature=f"{ret_type or 'void'} {mname}({param_sig})",
            parameters=params,
            return_type=ret_type,
            decorators=annotations,
            docstring=extract_preceding_comments(node, source_bytes),
            location=SourceLocation(
                file_path=rel_path,
                start_line=node.start_point[0] + 1,
                end_line=node.end_point[0] + 1,
            ),
        )

    def _extract_params(self, params_node: Node | None, source_bytes: bytes) -> list[ParameterIR]:
        """Extract Java formal parameters."""
        if params_node is None:
            return []
        params: list[ParameterIR] = []
        for child in params_node.children:
            if child.type not in {"formal_parameter", "spread_parameter"}:
                continue
            name_node = child.child_by_field_name("name")
            type_node = child.child_by_field_name("type")
            pname = node_text(name_node, source_bytes)
            ptype = node_text(type_node, source_bytes) or None
            if pname:
                params.append(ParameterIR(name=pname, type_annotation=ptype, required=True))
        return params
