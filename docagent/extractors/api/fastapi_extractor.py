"""FastAPI endpoint extractor using Python AST."""

from __future__ import annotations

import ast
import re

from docagent.extractors.api.base import (
    BaseAPIExtractor,
    extract_path_param_names,
    normalize_route_path,
)
from docagent.ir.models import (
    EndpointIR,
    FrameworkKind,
    HttpMethod,
    Language,
    ModuleIR,
    ParameterIR,
    ParameterLocation,
    ResponseSpecIR,
    SourceLocation,
)

_HTTP_METHODS = {"get", "post", "put", "patch", "delete", "options", "head"}
_PRIMITIVE_TYPES = {"str", "int", "float", "bool", "bytes", "Any", "dict", "list", "None"}


def _unparse(node: ast.AST | None) -> str | None:
    if node is None:
        return None
    try:
        return ast.unparse(node)
    except Exception:
        return None


def _const_str(node: ast.AST | None) -> str | None:
    if isinstance(node, ast.Constant) and isinstance(node.value, str):
        return node.value
    return None


def _const_int(node: ast.AST | None) -> int | None:
    if isinstance(node, ast.Constant) and isinstance(node.value, int):
        return node.value
    return None


class FastAPIExtractor(BaseAPIExtractor):
    """Extract routes, parameters, schemas, and error codes from FastAPI modules."""

    framework = FrameworkKind.FASTAPI

    def extract(self, module: ModuleIR, source: str) -> list[EndpointIR]:
        """Extract FastAPI EndpointIRs from Python source."""
        if module.language != Language.PYTHON:
            return []
        if "fastapi" not in source.lower() and "APIRouter" not in source:
            return []

        try:
            tree = ast.parse(source, filename=module.path)
        except SyntaxError:
            return []

        router_prefixes = self._find_router_prefixes(tree)
        endpoints: list[EndpointIR] = []

        for node in ast.walk(tree):
            if not isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
                continue
            for dec in node.decorator_list:
                ep = self._parse_route_decorator(dec, node, module, router_prefixes)
                if ep is not None:
                    endpoints.append(ep)

        endpoints.sort(key=lambda e: (e.path, e.method.value, e.handler_name))
        return endpoints

    def _find_router_prefixes(self, tree: ast.Module) -> dict[str, str]:
        """Map APIRouter variable names to their configured `prefix` string."""
        prefixes: dict[str, str] = {}
        for node in tree.body:
            if isinstance(node, ast.Assign) and len(node.targets) == 1 and isinstance(node.targets[0], ast.Name):
                var_name = node.targets[0].id
                if isinstance(node.value, ast.Call):
                    fn_name = _unparse(node.value.func) or ""
                    if fn_name.endswith("APIRouter"):
                        for kw in node.value.keywords:
                            if kw.arg == "prefix":
                                val = _const_str(kw.value)
                                if val:
                                    prefixes[var_name] = val
        return prefixes

    def _parse_route_decorator(
        self,
        dec: ast.expr,
        fn: ast.FunctionDef | ast.AsyncFunctionDef,
        module: ModuleIR,
        router_prefixes: dict[str, str],
    ) -> EndpointIR | None:
        """Inspect a decorator call like `@router.post('/items')`."""
        if not isinstance(dec, ast.Call) or not isinstance(dec.func, ast.Attribute):
            return None

        method_attr = dec.func.attr.lower()
        if method_attr not in _HTTP_METHODS:
            return None

        target_obj = _unparse(dec.func.value) or ""
        prefix = router_prefixes.get(target_obj, "")

        raw_path = _const_str(dec.args[0]) if dec.args else "/"
        if raw_path is None:
            for kw in dec.keywords:
                if kw.arg == "path":
                    raw_path = _const_str(kw.value)
                    break
        if raw_path is None:
            raw_path = "/"

        full_path = normalize_route_path(prefix, raw_path)
        http_method = HttpMethod(method_attr.upper())

        status_code = 201 if http_method == HttpMethod.POST else 200
        response_model: str | None = None
        summary: str | None = None
        tags: list[str] = []

        for kw in dec.keywords:
            if kw.arg == "status_code":
                parsed_code = _const_int(kw.value)
                if parsed_code:
                    status_code = parsed_code
            elif kw.arg == "response_model":
                response_model = _unparse(kw.value)
            elif kw.arg == "summary":
                summary = _const_str(kw.value)
            elif kw.arg == "tags" and isinstance(kw.value, (ast.List, ast.Tuple)):
                tags = [s for s in (_const_str(el) for el in kw.value.elts) if s]

        path_param_names = set(extract_path_param_names(full_path))
        params, body_schema, auth_required = self._extract_handler_params(
            fn, path_param_names, {sc.name for sc in module.schemas}
        )

        # Infer response model from return annotation if not specified in decorator
        is_list = False
        if response_model is None and fn.returns is not None:
            ret_str = _unparse(fn.returns)
            if ret_str:
                list_match = re.match(r"^(?:list|List)\[([A-Za-z0-9_]+)\]$", ret_str)
                if list_match:
                    response_model = list_match.group(1)
                    is_list = True
                elif ret_str not in _PRIMITIVE_TYPES:
                    response_model = ret_str

        if response_model:
            list_match = re.match(r"^(?:list|List)\[([A-Za-z0-9_]+)\]$", response_model)
            if list_match:
                response_model = list_match.group(1)
                is_list = True

        error_codes = self._extract_error_codes(fn)
        doc = ast.get_docstring(fn)
        if summary is None and doc:
            summary = doc.splitlines()[0].strip()

        responses = [
            ResponseSpecIR(
                status_code=status_code,
                description="Successful response",
                schema_ref=response_model if response_model not in _PRIMITIVE_TYPES else None,
                is_list=is_list,
            )
        ]
        for err_code in error_codes:
            responses.append(
                ResponseSpecIR(
                    status_code=err_code,
                    description=f"Error response ({err_code})",
                )
            )

        end_line = getattr(fn, "end_lineno", None) or fn.lineno
        return EndpointIR(
            id=f"{http_method.value} {full_path}",
            framework=FrameworkKind.FASTAPI,
            method=http_method,
            path=full_path,
            handler_name=fn.name,
            module_path=module.path,
            summary=summary,
            description=doc,
            tags=tags,
            parameters=params,
            request_body_schema=body_schema,
            responses=responses,
            error_codes=error_codes,
            auth_required=auth_required,
            location=SourceLocation(
                file_path=module.path,
                start_line=fn.lineno,
                end_line=end_line,
            ),
        )

    def _extract_handler_params(
        self,
        fn: ast.FunctionDef | ast.AsyncFunctionDef,
        path_param_names: set[str],
        local_schemas: set[str],
    ) -> tuple[list[ParameterIR], str | None, bool]:
        """Classify FastAPI handler parameters into path/query/header/cookie/body."""
        params: list[ParameterIR] = []
        body_schema: str | None = None
        auth_required = False

        all_args = list(fn.args.posonlyargs) + list(fn.args.args)
        defaults_offset = len(all_args) - len(fn.args.defaults)

        for idx, arg in enumerate(all_args):
            if arg.arg in {"self", "cls"}:
                continue
            default_idx = idx - defaults_offset
            default_node = fn.args.defaults[default_idx] if default_idx >= 0 else None
            default_str = _unparse(default_node)
            ann_str = _unparse(arg.annotation)

            # Skip FastAPI Depends(...) dependency injections, but check for auth hints
            if default_str and "Depends(" in default_str:
                if any(
                    tok in default_str.lower() or tok in (ann_str or "").lower()
                    for tok in ("auth", "user", "token", "oauth", "security")
                ):
                    auth_required = True
                continue
            if ann_str and (
                "Request" in ann_str or "Response" in ann_str or "BackgroundTasks" in ann_str or "Session" in ann_str
            ):
                continue

            location = ParameterLocation.QUERY
            if arg.arg in path_param_names:
                location = ParameterLocation.PATH
            elif default_str and "Header(" in default_str:
                location = ParameterLocation.HEADER
            elif default_str and "Cookie(" in default_str:
                location = ParameterLocation.COOKIE
            elif default_str and "Body(" in default_str:
                location = ParameterLocation.BODY
            elif ann_str and (
                ann_str in local_schemas
                or (
                    ann_str[:1].isupper()
                    and ann_str not in {"Optional", "List", "Dict", "UUID", "Decimal"}
                    and not ann_str.startswith("Optional[")
                )
            ):
                location = ParameterLocation.BODY
                body_schema = ann_str
                continue

            required = default_node is None or (default_str is not None and "(..." in default_str)
            params.append(
                ParameterIR(
                    name=arg.arg,
                    type_annotation=ann_str,
                    default_value=None if (default_str and "(..." in default_str) else default_str,
                    required=required or location == ParameterLocation.PATH,
                    location=location,
                )
            )

        return params, body_schema, auth_required

    @staticmethod
    def _extract_error_codes(fn: ast.FunctionDef | ast.AsyncFunctionDef) -> list[int]:
        """Collect HTTPException status codes raised inside a FastAPI handler."""
        codes: set[int] = set()
        for node in ast.walk(fn):
            if isinstance(node, ast.Call):
                fn_name = _unparse(node.func) or ""
                if fn_name.endswith("HTTPException"):
                    if node.args:
                        code = _const_int(node.args[0])
                        if code and 400 <= code <= 599:
                            codes.add(code)
                    for kw in node.keywords:
                        if kw.arg == "status_code":
                            code = _const_int(kw.value)
                            if code and 400 <= code <= 599:
                                codes.add(code)
        return sorted(codes)
