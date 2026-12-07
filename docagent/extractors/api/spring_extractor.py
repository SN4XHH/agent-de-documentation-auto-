"""Spring Web / Spring Boot REST controller endpoint extractor."""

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

_MAPPING_RE = re.compile(
    r"@(GetMapping|PostMapping|PutMapping|PatchMapping|DeleteMapping|RequestMapping)\(([^)]*)\)|"
    r"@(GetMapping|PostMapping|PutMapping|PatchMapping|DeleteMapping)\b"
)
_STRING_LIT_RE = re.compile(r'"([^"]*)"')


class SpringExtractor(BaseAPIExtractor):
    """Extract Spring MVC / Spring Boot `@RestController` endpoints."""

    framework = FrameworkKind.SPRING

    def extract(self, module: ModuleIR, source: str) -> list[EndpointIR]:
        """Extract Spring EndpointIRs from Java SymbolIR classes."""
        if module.language != Language.JAVA:
            return []
        if "@RestController" not in source and "@Controller" not in source:
            return []

        endpoints: list[EndpointIR] = []
        lines = source.splitlines()

        for sym in module.symbols:
            if sym.kind != SymbolKind.CLASS:
                continue
            if not any("@RestController" in d or "@Controller" in d for d in sym.decorators):
                continue

            class_prefix = ""
            for dec in sym.decorators:
                if "@RequestMapping" in dec:
                    m = _STRING_LIT_RE.search(dec)
                    if m:
                        class_prefix = m.group(1)

            class_auth = any("PreAuthorize" in d or "Secured" in d for d in sym.decorators)

            for method_sym in sym.children:
                if method_sym.kind != SymbolKind.METHOD:
                    continue
                http_method: HttpMethod | None = None
                sub_path = ""
                method_auth = class_auth

                for dec in method_sym.decorators:
                    if "PreAuthorize" in dec or "Secured" in dec:
                        method_auth = True
                    m = _MAPPING_RE.search(dec)
                    if not m:
                        continue
                    ann_name = m.group(1) or m.group(3) or ""
                    args_str = m.group(2) or ""
                    str_match = _STRING_LIT_RE.search(args_str)
                    if str_match:
                        sub_path = str_match.group(1)
                    if ann_name == "GetMapping":
                        http_method = HttpMethod.GET
                    elif ann_name == "PostMapping":
                        http_method = HttpMethod.POST
                    elif ann_name == "PutMapping":
                        http_method = HttpMethod.PUT
                    elif ann_name == "PatchMapping":
                        http_method = HttpMethod.PATCH
                    elif ann_name == "DeleteMapping":
                        http_method = HttpMethod.DELETE
                    elif ann_name == "RequestMapping":
                        rm_match = re.search(r"RequestMethod\.(GET|POST|PUT|PATCH|DELETE)", args_str)
                        http_method = HttpMethod(rm_match.group(1)) if rm_match else HttpMethod.GET

                if http_method is None:
                    continue

                full_path = normalize_route_path(class_prefix, sub_path)
                path_names = set(extract_path_param_names(full_path))
                method_src = "\n".join(lines[method_sym.location.start_line - 1 : method_sym.location.end_line])
                params: list[ParameterIR] = []
                body_schema: str | None = None

                for p in method_sym.parameters:
                    if re.search(rf"@RequestBody\b[^,)]*\b{re.escape(p.name)}\b", method_src):
                        body_schema = p.type_annotation
                    elif re.search(rf"@RequestParam\b[^,)]*\b{re.escape(p.name)}\b", method_src):
                        params.append(p.model_copy(update={"location": ParameterLocation.QUERY}))
                    elif p.name in path_names or re.search(rf"@PathVariable\b[^,)]*\b{re.escape(p.name)}\b", method_src):
                        params.append(p.model_copy(update={"location": ParameterLocation.PATH, "required": True}))

                for pname in path_names:
                    if not any(p.name == pname for p in params):
                        params.append(
                            ParameterIR(
                                name=pname,
                                type_annotation="String",
                                required=True,
                                location=ParameterLocation.PATH,
                            )
                        )

                ret_schema: str | None = None
                if method_sym.return_type:
                    ent_match = re.match(r"ResponseEntity<([A-Za-z0-9_]+)>", method_sym.return_type)
                    if ent_match:
                        ret_schema = ent_match.group(1)
                    elif method_sym.return_type not in {"void", "String", "Object", "ResponseEntity"}:
                        ret_schema = method_sym.return_type

                endpoints.append(
                    EndpointIR(
                        id=f"{http_method.value} {full_path}",
                        framework=FrameworkKind.SPRING,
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
                                status_code=201 if http_method == HttpMethod.POST else 200,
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
