"""Flask endpoint extractor using Python AST."""

from __future__ import annotations

import ast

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

_METHOD_SHORTCUTS = {"get", "post", "put", "patch", "delete"}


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


class FlaskExtractor(BaseAPIExtractor):
    """Extract Flask `@app.route` and `@bp.route` endpoints."""

    framework = FrameworkKind.FLASK

    def extract(self, module: ModuleIR, source: str) -> list[EndpointIR]:
        """Extract Flask EndpointIRs from Python source."""
        if module.language != Language.PYTHON:
            return []
        if "flask" not in source.lower() and "Blueprint" not in source and ".route(" not in source:
            return []

        try:
            tree = ast.parse(source, filename=module.path)
        except SyntaxError:
            return []

        bp_prefixes = self._find_blueprint_prefixes(tree)
        endpoints: list[EndpointIR] = []

        for node in ast.walk(tree):
            if not isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
                continue
            for dec in node.decorator_list:
                endpoints.extend(self._parse_decorator(dec, node, module, bp_prefixes))

        endpoints.sort(key=lambda e: (e.path, e.method.value, e.handler_name))
        return endpoints

    def _find_blueprint_prefixes(self, tree: ast.Module) -> dict[str, str]:
        """Extract `url_prefix` from `Blueprint(...)` declarations."""
        prefixes: dict[str, str] = {}
        for node in tree.body:
            if (
                isinstance(node, ast.Assign)
                and len(node.targets) == 1
                and isinstance(node.targets[0], ast.Name)
                and isinstance(node.value, ast.Call)
            ):
                fn_name = _unparse(node.value.func) or ""
                if fn_name.endswith("Blueprint"):
                    for kw in node.value.keywords:
                        if kw.arg == "url_prefix":
                            val = _const_str(kw.value)
                            if val:
                                prefixes[node.targets[0].id] = val
        return prefixes

    def _parse_decorator(
        self,
        dec: ast.expr,
        fn: ast.FunctionDef | ast.AsyncFunctionDef,
        module: ModuleIR,
        bp_prefixes: dict[str, str],
    ) -> list[EndpointIR]:
        """Extract one or more EndpointIRs from a Flask route decorator."""
        if not isinstance(dec, ast.Call) or not isinstance(dec.func, ast.Attribute):
            return []

        attr = dec.func.attr.lower()
        target_name = _unparse(dec.func.value) or ""
        prefix = bp_prefixes.get(target_name, "")

        if attr not in _METHOD_SHORTCUTS and attr != "route":
            return []

        raw_path = _const_str(dec.args[0]) if dec.args else "/"
        if raw_path is None:
            return []
        full_path = normalize_route_path(prefix, raw_path)

        methods: list[HttpMethod] = []
        if attr in _METHOD_SHORTCUTS:
            methods = [HttpMethod(attr.upper())]
        else:
            for kw in dec.keywords:
                if kw.arg == "methods" and isinstance(kw.value, (ast.List, ast.Tuple)):
                    for elt in kw.value.elts:
                        val = _const_str(elt)
                        if val and val.upper() in {m.value for m in HttpMethod}:
                            methods.append(HttpMethod(val.upper()))
            if not methods:
                methods = [HttpMethod.GET]

        path_params = [
            ParameterIR(name=pname, type_annotation="str", required=True, location=ParameterLocation.PATH)
            for pname in extract_path_param_names(full_path)
        ]
        error_codes = self._extract_error_codes(fn)
        doc = ast.get_docstring(fn)
        summary = doc.splitlines()[0].strip() if doc else None
        end_line = getattr(fn, "end_lineno", None) or fn.lineno

        results: list[EndpointIR] = []
        for method in methods:
            responses = [ResponseSpecIR(status_code=200, description="Successful response")]
            for code in error_codes:
                responses.append(ResponseSpecIR(status_code=code, description=f"Error response ({code})"))
            results.append(
                EndpointIR(
                    id=f"{method.value} {full_path}",
                    framework=FrameworkKind.FLASK,
                    method=method,
                    path=full_path,
                    handler_name=fn.name,
                    module_path=module.path,
                    summary=summary,
                    description=doc,
                    parameters=path_params,
                    responses=responses,
                    error_codes=error_codes,
                    location=SourceLocation(
                        file_path=module.path,
                        start_line=fn.lineno,
                        end_line=end_line,
                    ),
                )
            )
        return results

    @staticmethod
    def _extract_error_codes(fn: ast.FunctionDef | ast.AsyncFunctionDef) -> list[int]:
        """Collect `abort(code)` error codes inside a Flask view."""
        codes: set[int] = set()
        for node in ast.walk(fn):
            if isinstance(node, ast.Call):
                fn_name = _unparse(node.func) or ""
                if fn_name.endswith("abort") and node.args:
                    arg0 = node.args[0]
                    if isinstance(arg0, ast.Constant) and isinstance(arg0.value, int) and 400 <= arg0.value <= 599:
                        codes.add(arg0.value)
        return sorted(codes)
