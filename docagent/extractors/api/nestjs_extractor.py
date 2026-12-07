"""NestJS controller endpoint extractor."""

from __future__ import annotations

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
    SymbolKind,
)

_NEST_METHOD_RE = re.compile(r"@(Get|Post|Put|Patch|Delete|Options|Head)\(\s*(?:['\"]([^'\"]*)['\"])?\s*\)")
_NEST_CTRL_RE = re.compile(r"@Controller\(\s*(?:['\"]([^'\"]*)['\"])?\s*\)")
_NEST_HTTPCODE_RE = re.compile(r"@HttpCode\(\s*(\d{3})\s*\)")


class NestJSExtractor(BaseAPIExtractor):
    """Extract NestJS `@Controller` and HTTP method decorator endpoints."""

    framework = FrameworkKind.NESTJS

    def extract(self, module: ModuleIR, source: str) -> list[EndpointIR]:
        """Extract NestJS EndpointIRs from TypeScript SymbolIR classes and decorators."""
        if module.language != Language.TYPESCRIPT:
            return []
        if "@Controller" not in source:
            return []

        endpoints: list[EndpointIR] = []
        for sym in module.symbols:
            if sym.kind != SymbolKind.CLASS:
                continue
            ctrl_prefix = ""
            for dec in sym.decorators:
                match = _NEST_CTRL_RE.search(dec)
                if match:
                    ctrl_prefix = match.group(1) or ""
                    break
            else:
                continue

            class_auth = any("UseGuards" in d or "Auth" in d for d in sym.decorators)

            for method_sym in sym.children:
                if method_sym.kind != SymbolKind.METHOD:
                    continue
                http_method: HttpMethod | None = None
                route_subpath = ""
                status_code: int | None = None
                method_auth = class_auth

                for dec in method_sym.decorators:
                    m_match = _NEST_METHOD_RE.search(dec)
                    if m_match:
                        http_method = HttpMethod(m_match.group(1).upper())
                        route_subpath = m_match.group(2) or ""
                    code_match = _NEST_HTTPCODE_RE.search(dec)
                    if code_match:
                        status_code = int(code_match.group(1))
                    if "UseGuards" in dec or "Auth" in dec:
                        method_auth = True

                if http_method is None:
                    continue

                full_path = normalize_route_path(ctrl_prefix, route_subpath)
                path_names = set(extract_path_param_names(full_path))
                params: list[ParameterIR] = []
                body_schema: str | None = None

                # Inspect method signature/source slice for @Body/@Param/@Query decorators
                method_lines = source.splitlines()[method_sym.location.start_line - 1 : method_sym.location.end_line]
                method_src = "\n".join(method_lines)

                for param in method_sym.parameters:
                    if re.search(rf"@Body\([^)]*\)\s*{re.escape(param.name)}\b", method_src):
                        body_schema = param.type_annotation
                    elif re.search(rf"@Query\([^)]*\)\s*{re.escape(param.name)}\b", method_src):
                        params.append(param.model_copy(update={"location": ParameterLocation.QUERY}))
                    elif param.name in path_names or re.search(rf"@Param\([^)]*\)\s*{re.escape(param.name)}\b", method_src):
                        params.append(param.model_copy(update={"location": ParameterLocation.PATH, "required": True}))

                for pname in path_names:
                    if not any(p.name == pname for p in params):
                        params.append(
                            ParameterIR(
                                name=pname,
                                type_annotation="string",
                                required=True,
                                location=ParameterLocation.PATH,
                            )
                        )

                resolved_status = status_code or (201 if http_method == HttpMethod.POST else 200)
                ret_schema = (
                    method_sym.return_type.replace("Promise<", "").rstrip(">").strip() if method_sym.return_type else None
                )
                if ret_schema in {"void", "any", "string", "number", "boolean", None}:
                    ret_schema = None

                endpoints.append(
                    EndpointIR(
                        id=f"{http_method.value} {full_path}",
                        framework=FrameworkKind.NESTJS,
                        method=http_method,
                        path=full_path,
                        handler_name=method_sym.qualified_name,
                        module_path=module.path,
                        summary=method_sym.docstring.splitlines()[0] if method_sym.docstring else None,
                        description=method_sym.docstring,
                        tags=[sym.name.replace("Controller", "") or sym.name],
                        parameters=params,
                        request_body_schema=body_schema,
                        responses=[
                            ResponseSpecIR(
                                status_code=resolved_status,
                                description="Successful response",
                                schema_ref=ret_schema,
                            )
                        ],
                        auth_required=method_auth,
                        location=method_sym.location,
                    )
                )

        endpoints.sort(key=lambda e: (e.path, e.method.value, e.handler_name))
        return endpoints
