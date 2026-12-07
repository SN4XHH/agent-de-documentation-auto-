"""Python static analyzer using native `ast` with `tree-sitter-python` fallback."""

from __future__ import annotations

import ast
import re

import tree_sitter_python as tspython

from docagent.analyzers.base import BaseAnalyzer, infer_layer, module_name_from_path
from docagent.analyzers.treesitter_utils import make_parser, node_text
from docagent.ir.models import (
    DependencyIR,
    FieldIR,
    Language,
    ModuleIR,
    ParameterIR,
    SchemaIR,
    SchemaKind,
    SourceLocation,
    SymbolIR,
    SymbolKind,
    Visibility,
)
from docagent.scanner.scanner import ScannedFile

_PARAM_DOC_RE = re.compile(r"^\s*(?::param\s+|(\w+)\s*(?:\([^)]+\))?:)\s*(.*)$")


def _visibility_from_name(name: str) -> Visibility:
    """Infer Python visibility convention from identifier prefix."""
    if name.startswith("__") and not name.endswith("__"):
        return Visibility.PRIVATE
    if name.startswith("_") and not (name.startswith("__") and name.endswith("__")):
        return Visibility.PROTECTED
    return Visibility.PUBLIC


def _safe_unparse(node: ast.AST | None) -> str | None:
    """Safely unparse an AST node back into Python source syntax."""
    if node is None:
        return None
    try:
        return ast.unparse(node)
    except Exception:
        return None


def _parse_docstring_params(docstring: str | None) -> dict[str, str]:
    """Extract parameter descriptions from Google/Sphinx style docstrings."""
    if not docstring:
        return {}
    result: dict[str, str] = {}
    in_args_section = False
    for line in docstring.splitlines():
        stripped = line.strip()
        if stripped.lower() in {"args:", "arguments:", "parameters:"}:
            in_args_section = True
            continue
        if stripped.lower() in {"returns:", "raises:", "yields:", "examples:", "note:"}:
            in_args_section = False
            continue
        if stripped.startswith(":param "):
            rest = stripped[7:]
            if ":" in rest:
                pname, desc = rest.split(":", 1)
                result[pname.strip().lstrip("*")] = desc.strip()
            continue
        if in_args_section and ":" in stripped:
            head, desc = stripped.split(":", 1)
            pname = head.split("(")[0].strip().lstrip("*")
            if pname.isidentifier():
                result[pname] = desc.strip()
    return result


def _extract_leading_comments(lines: list[str], start_line: int) -> list[str]:
    """Extract contiguous `#` comment lines directly preceding `start_line` (1-indexed)."""
    comments: list[str] = []
    idx = start_line - 2
    while idx >= 0:
        stripped = lines[idx].strip()
        if stripped.startswith("#"):
            comments.append(stripped.lstrip("#").strip())
            idx -= 1
        else:
            break
    comments.reverse()
    return [c for c in comments if c]


def _extract_parameters(
    args: ast.arguments,
    param_docs: dict[str, str],
    skip_first_self_cls: bool = False,
) -> list[ParameterIR]:
    """Extract structured ParameterIR list from an AST arguments node."""
    params: list[ParameterIR] = []

    positional = list(args.posonlyargs) + list(args.args)
    pos_defaults_offset = len(positional) - len(args.defaults)

    for idx, arg in enumerate(positional):
        if idx == 0 and skip_first_self_cls and arg.arg in {"self", "cls"}:
            continue
        default_idx = idx - pos_defaults_offset
        default_node = args.defaults[default_idx] if default_idx >= 0 else None
        default_val = _safe_unparse(default_node)
        params.append(
            ParameterIR(
                name=arg.arg,
                type_annotation=_safe_unparse(arg.annotation),
                default_value=default_val,
                required=default_node is None,
                description=param_docs.get(arg.arg),
                kind="positional",
            )
        )

    if args.vararg is not None:
        params.append(
            ParameterIR(
                name=args.vararg.arg,
                type_annotation=_safe_unparse(args.vararg.annotation),
                required=False,
                description=param_docs.get(args.vararg.arg),
                kind="var_positional",
            )
        )

    for kw_arg, kw_default in zip(args.kwonlyargs, args.kw_defaults, strict=False):
        default_val = _safe_unparse(kw_default)
        params.append(
            ParameterIR(
                name=kw_arg.arg,
                type_annotation=_safe_unparse(kw_arg.annotation),
                default_value=default_val,
                required=kw_default is None,
                description=param_docs.get(kw_arg.arg),
                kind="keyword",
            )
        )

    if args.kwarg is not None:
        params.append(
            ParameterIR(
                name=args.kwarg.arg,
                type_annotation=_safe_unparse(args.kwarg.annotation),
                required=False,
                description=param_docs.get(args.kwarg.arg),
                kind="var_keyword",
            )
        )

    return params


def _format_signature(
    name: str,
    params: list[ParameterIR],
    return_type: str | None,
    is_async: bool = False,
) -> str:
    """Build a deterministic human-readable Python signature string."""
    parts: list[str] = []
    for param in params:
        prefix = "*" if param.kind == "var_positional" else "**" if param.kind == "var_keyword" else ""
        item = f"{prefix}{param.name}"
        if param.type_annotation:
            item += f": {param.type_annotation}"
        if param.default_value is not None:
            item += f" = {param.default_value}"
        parts.append(item)
    async_kw = "async " if is_async else ""
    ret = f" -> {return_type}" if return_type else ""
    return f"{async_kw}def {name}({', '.join(parts)}){ret}"


class PythonAnalyzer(BaseAnalyzer):
    """Static analyzer for Python source files using `ast` and `tree-sitter-python`."""

    language = Language.PYTHON

    def __init__(self) -> None:
        """Initialize the tree-sitter Python fallback parser."""
        self._ts_parser = make_parser(tspython.language())

    def analyze_source(self, source: str, file_info: ScannedFile) -> ModuleIR:
        """Parse Python source into a ModuleIR, falling back to tree-sitter on SyntaxError."""
        lines = source.splitlines()
        rel_path = file_info.relative_path
        mod_name = module_name_from_path(rel_path)
        layer = infer_layer(rel_path)

        try:
            tree = ast.parse(source, filename=rel_path)
        except SyntaxError as exc:
            return self._fallback_treesitter(source, file_info, str(exc))

        mod_doc = ast.get_docstring(tree)
        symbols: list[SymbolIR] = []
        schemas: list[SchemaIR] = []
        dependencies: list[DependencyIR] = []

        for node in tree.body:
            if isinstance(node, ast.Import):
                for alias in node.names:
                    dependencies.append(
                        DependencyIR(
                            source_module=rel_path,
                            target_module=alias.name,
                            imported_symbols=[alias.asname or alias.name],
                            is_external=True,
                            kind="import",
                        )
                    )
            elif isinstance(node, ast.ImportFrom):
                target = ("." * node.level) + (node.module or "")
                imported = [alias.name for alias in node.names]
                dependencies.append(
                    DependencyIR(
                        source_module=rel_path,
                        target_module=target or ".",
                        imported_symbols=imported,
                        is_external=node.level == 0,
                        kind="from_import",
                    )
                )
            elif isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
                symbols.append(self._extract_function(node, rel_path, lines))
            elif isinstance(node, ast.ClassDef):
                class_sym, schema = self._extract_class(node, rel_path, lines)
                symbols.append(class_sym)
                if schema is not None:
                    schemas.append(schema)
            elif isinstance(node, (ast.Assign, ast.AnnAssign)):
                const_sym = self._extract_constant(node, rel_path, lines)
                if const_sym is not None:
                    symbols.append(const_sym)

        module = ModuleIR(
            path=rel_path,
            name=mod_name,
            language=Language.PYTHON,
            sha256=file_info.sha256,
            docstring=mod_doc,
            layer=layer,
            symbols=symbols,
            schemas=schemas,
            dependencies=dependencies,
            lines_of_code=len(lines),
        )
        module.sort_deterministic()
        return module

    def _extract_function(
        self,
        node: ast.FunctionDef | ast.AsyncFunctionDef,
        rel_path: str,
        lines: list[str],
        class_name: str | None = None,
    ) -> SymbolIR:
        """Convert an AST function or method definition into a SymbolIR."""
        is_async = isinstance(node, ast.AsyncFunctionDef)
        doc = ast.get_docstring(node)
        param_docs = _parse_docstring_params(doc)
        params = _extract_parameters(
            node.args,
            param_docs=param_docs,
            skip_first_self_cls=class_name is not None,
        )
        return_type = _safe_unparse(node.returns)
        decorators = [d for d in (_safe_unparse(dec) for dec in node.decorator_list) if d]
        qual = f"{class_name}.{node.name}" if class_name else node.name
        kind = SymbolKind.METHOD if class_name else SymbolKind.FUNCTION
        end_line = getattr(node, "end_lineno", None) or node.lineno

        return SymbolIR(
            id=f"{rel_path}::{qual}",
            name=node.name,
            qualified_name=qual,
            kind=kind,
            visibility=_visibility_from_name(node.name),
            signature=_format_signature(node.name, params, return_type, is_async=is_async),
            parameters=params,
            return_type=return_type,
            decorators=decorators,
            docstring=doc,
            comments=_extract_leading_comments(lines, node.lineno),
            is_async=is_async,
            location=SourceLocation(
                file_path=rel_path,
                start_line=node.lineno,
                end_line=end_line,
            ),
        )

    def _extract_class(
        self,
        node: ast.ClassDef,
        rel_path: str,
        lines: list[str],
    ) -> tuple[SymbolIR, SchemaIR | None]:
        """Convert an AST ClassDef into a SymbolIR and optional SchemaIR."""
        doc = ast.get_docstring(node)
        bases = [b for b in (_safe_unparse(base) for base in node.bases) if b]
        decorators = [d for d in (_safe_unparse(dec) for dec in node.decorator_list) if d]
        end_line = getattr(node, "end_lineno", None) or node.lineno

        children: list[SymbolIR] = []
        fields: list[FieldIR] = []
        enum_values: list[str] = []
        table_name: str | None = None

        schema_kind: SchemaKind | None = self._detect_schema_kind(bases, decorators)

        for item in node.body:
            if isinstance(item, (ast.FunctionDef, ast.AsyncFunctionDef)):
                children.append(self._extract_function(item, rel_path, lines, class_name=node.name))
            elif isinstance(item, ast.AnnAssign) and isinstance(item.target, ast.Name):
                fname = item.target.id
                ftype = _safe_unparse(item.annotation)
                fdefault = _safe_unparse(item.value)
                is_req = self._is_field_required(item.value, ftype)
                fields.append(
                    FieldIR(
                        name=fname,
                        type_annotation=ftype,
                        required=is_req,
                        default_value=fdefault,
                        nested_ref=self._extract_nested_ref(ftype),
                    )
                )
                children.append(
                    SymbolIR(
                        id=f"{rel_path}::{node.name}.{fname}",
                        name=fname,
                        qualified_name=f"{node.name}.{fname}",
                        kind=SymbolKind.PROPERTY,
                        visibility=_visibility_from_name(fname),
                        signature=f"{fname}: {ftype or 'Any'}" + (f" = {fdefault}" if fdefault else ""),
                        return_type=ftype,
                        location=SourceLocation(
                            file_path=rel_path,
                            start_line=item.lineno,
                            end_line=getattr(item, "end_lineno", None) or item.lineno,
                        ),
                    )
                )
            elif isinstance(item, ast.Assign):
                for target in item.targets:
                    if isinstance(target, ast.Name):
                        if target.id == "__tablename__" and isinstance(item.value, ast.Constant):
                            table_name = str(item.value.value)
                            schema_kind = "sqlalchemy"
                        elif schema_kind == "enum":
                            enum_val = _safe_unparse(item.value) or target.id
                            enum_values.append(f"{target.id}={enum_val}")
                        elif self._is_sqlalchemy_column(item.value):
                            schema_kind = "sqlalchemy"
                            col_type = self._extract_sqlalchemy_col_type(item.value)
                            fields.append(
                                FieldIR(
                                    name=target.id,
                                    type_annotation=col_type,
                                    required=True,
                                )
                            )

        sym_kind = SymbolKind.ENUM if schema_kind == "enum" else SymbolKind.CLASS
        bases_str = f"({', '.join(bases)})" if bases else ""
        class_sym = SymbolIR(
            id=f"{rel_path}::{node.name}",
            name=node.name,
            qualified_name=node.name,
            kind=sym_kind,
            visibility=_visibility_from_name(node.name),
            signature=f"class {node.name}{bases_str}",
            decorators=decorators,
            bases=bases,
            docstring=doc,
            comments=_extract_leading_comments(lines, node.lineno),
            children=children,
            location=SourceLocation(
                file_path=rel_path,
                start_line=node.lineno,
                end_line=end_line,
            ),
        )

        schema: SchemaIR | None = None
        if schema_kind is not None or fields:
            schema = SchemaIR(
                name=node.name,
                module_path=rel_path,
                kind=schema_kind or "other",
                fields=fields,
                enum_values=enum_values,
                bases=bases,
                table_name=table_name,
                description=doc,
                location=class_sym.location,
            )

        return class_sym, schema

    def _extract_constant(
        self,
        node: ast.Assign | ast.AnnAssign,
        rel_path: str,
        lines: list[str],
    ) -> SymbolIR | None:
        """Extract module-level uppercase constants or typed globals."""
        target_name: str | None = None
        annotation: str | None = None
        if isinstance(node, ast.AnnAssign) and isinstance(node.target, ast.Name):
            target_name = node.target.id
            annotation = _safe_unparse(node.annotation)
        elif isinstance(node, ast.Assign) and len(node.targets) == 1 and isinstance(node.targets[0], ast.Name):
            candidate = node.targets[0].id
            if candidate.isupper():
                target_name = candidate

        if target_name is None or not target_name.isupper():
            return None

        end_line = getattr(node, "end_lineno", None) or node.lineno
        sig = f"{target_name}: {annotation}" if annotation else target_name
        return SymbolIR(
            id=f"{rel_path}::{target_name}",
            name=target_name,
            qualified_name=target_name,
            kind=SymbolKind.CONSTANT,
            visibility=_visibility_from_name(target_name),
            signature=sig,
            return_type=annotation,
            comments=_extract_leading_comments(lines, node.lineno),
            location=SourceLocation(
                file_path=rel_path,
                start_line=node.lineno,
                end_line=end_line,
            ),
        )

    @staticmethod
    def _detect_schema_kind(bases: list[str], decorators: list[str]) -> SchemaKind | None:
        """Classify class bases/decorators into a SchemaKind."""
        joined_bases = " ".join(bases)
        joined_decs = " ".join(decorators)
        if any(b in joined_bases for b in ("BaseModel", "SQLModel", "Schema")):
            return "pydantic"
        if "TypedDict" in joined_bases:
            return "typed_dict"
        if "Enum" in joined_bases or "StrEnum" in joined_bases or "IntEnum" in joined_bases:
            return "enum"
        if "dataclass" in joined_decs:
            return "dataclass"
        if any(b in joined_bases for b in ("Base", "DeclarativeBase", "Model")):
            return "sqlalchemy"
        return None

    @staticmethod
    def _is_field_required(value_node: ast.AST | None, type_annotation: str | None) -> bool:
        """Determine whether a model field is required."""
        if value_node is None:
            return not (type_annotation is not None and ("None" in type_annotation or "Optional" in type_annotation))
        if isinstance(value_node, ast.Call):
            call_name = _safe_unparse(value_node.func) or ""
            if call_name.endswith("Field"):
                if value_node.args and isinstance(value_node.args[0], ast.Constant) and value_node.args[0].value is Ellipsis:
                    return True
                return all(kw.arg not in {"default", "default_factory"} for kw in value_node.keywords)
        return False

    @staticmethod
    def _extract_nested_ref(type_annotation: str | None) -> str | None:
        """Extract a plausible referenced schema name from a type annotation."""
        if not type_annotation:
            return None
        primitives = {"str", "int", "float", "bool", "bytes", "Any", "None", "dict", "list", "set", "tuple"}
        tokens = re.findall(r"\b([A-Z][A-Za-z0-9_]*)\b", type_annotation)
        for token in tokens:
            token_str = str(token)
            if token_str not in primitives and token_str not in {
                "Optional",
                "List",
                "Dict",
                "Union",
                "Literal",
            }:
                return token_str
        return None

    @staticmethod
    def _is_sqlalchemy_column(value_node: ast.AST) -> bool:
        """Check if an assignment value is a SQLAlchemy Column/relationship call."""
        if not isinstance(value_node, ast.Call):
            return False
        fn = _safe_unparse(value_node.func) or ""
        return fn.endswith(("Column", "mapped_column", "relationship"))

    @staticmethod
    def _extract_sqlalchemy_col_type(value_node: ast.AST) -> str:
        """Extract simplified column type name from a SQLAlchemy Column(...) call."""
        if isinstance(value_node, ast.Call) and value_node.args:
            return _safe_unparse(value_node.args[0]) or "Any"
        return "Any"

    def _fallback_treesitter(
        self,
        source: str,
        file_info: ScannedFile,
        syntax_err: str,
    ) -> ModuleIR:
        """Best-effort symbol extraction via tree-sitter when Python AST fails."""
        source_bytes = source.encode("utf-8", errors="replace")
        tree = self._ts_parser.parse(source_bytes)
        symbols: list[SymbolIR] = []
        rel_path = file_info.relative_path

        for child in tree.root_node.children:
            if child.type == "function_definition":
                name_node = child.child_by_field_name("name")
                fname = node_text(name_node, source_bytes) or "unknown"
                symbols.append(
                    SymbolIR(
                        id=f"{rel_path}::{fname}",
                        name=fname,
                        qualified_name=fname,
                        kind=SymbolKind.FUNCTION,
                        visibility=_visibility_from_name(fname),
                        signature=f"def {fname}(...)",
                        location=SourceLocation(
                            file_path=rel_path,
                            start_line=child.start_point[0] + 1,
                            end_line=child.end_point[0] + 1,
                        ),
                    )
                )
            elif child.type == "class_definition":
                name_node = child.child_by_field_name("name")
                cname = node_text(name_node, source_bytes) or "UnknownClass"
                symbols.append(
                    SymbolIR(
                        id=f"{rel_path}::{cname}",
                        name=cname,
                        qualified_name=cname,
                        kind=SymbolKind.CLASS,
                        visibility=_visibility_from_name(cname),
                        signature=f"class {cname}",
                        location=SourceLocation(
                            file_path=rel_path,
                            start_line=child.start_point[0] + 1,
                            end_line=child.end_point[0] + 1,
                        ),
                    )
                )

        return ModuleIR(
            path=rel_path,
            name=module_name_from_path(rel_path),
            language=Language.PYTHON,
            sha256=file_info.sha256,
            layer=infer_layer(rel_path),
            symbols=symbols,
            parse_errors=[f"Python SyntaxError (tree-sitter fallback used): {syntax_err}"],
            lines_of_code=len(source.splitlines()),
        )
