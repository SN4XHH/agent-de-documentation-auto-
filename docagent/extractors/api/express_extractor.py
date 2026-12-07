"""Express.js / TypeScript route extractor using tree-sitter and AST pattern matching."""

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
    SourceLocation,
)

_EXPRESS_ROUTE_RE = re.compile(
    r"""(?P<target>\b[a-zA-Z_$][\w$]*)\.(?P<method>get|post|put|patch|delete|options|head)\(\s*['"`](?P<path>[^'"`]+)['"`]\s*,(?P<rest>[^)]*)\)""",
    re.MULTILINE,
)
_STATUS_CODE_RE = re.compile(r"\.status\(\s*([45]\d{2})\s*\)")
_BODY_CAST_RE = re.compile(r"req\.body\s+as\s+([A-Z][A-Za-z0-9_]*)")
_QUERY_ACCESS_RE = re.compile(r"req\.query\.([a-zA-Z_][a-zA-Z0-9_]*)")


class ExpressExtractor(BaseAPIExtractor):
    """Extract Express routes, middleware auth hints, parameters, and status codes."""

    framework = FrameworkKind.EXPRESS

    def extract(self, module: ModuleIR, source: str) -> list[EndpointIR]:
        """Extract Express EndpointIRs from TypeScript or JavaScript source."""
        if module.language not in {Language.TYPESCRIPT, Language.JAVASCRIPT}:
            return []
        if "express" not in source and "Router(" not in source and ".get(" not in source and ".post(" not in source:
            return []
        if "@Controller(" in source:
            return []

        lines = source.splitlines()
        endpoints: list[EndpointIR] = []
        schema_names = {sc.name for sc in module.schemas}

        for match in _EXPRESS_ROUTE_RE.finditer(source):
            method = HttpMethod(match.group("method").upper())
            raw_path = match.group("path")
            full_path = normalize_route_path("", raw_path)
            rest = match.group("rest")

            start_line = source[: match.start()].count("\n") + 1
            # Approximate handler block up to the next top-level route or +25 lines
            block_end = min(len(lines), start_line + 30)
            block_text = "\n".join(lines[start_line - 1 : block_end])

            handler_name = self._infer_handler_name(rest, method, full_path)
            auth_required = any(tok in rest.lower() for tok in ("auth", "jwt", "protect", "verifytoken", "guard"))

            params: list[ParameterIR] = [
                ParameterIR(
                    name=pname,
                    type_annotation="string",
                    required=True,
                    location=ParameterLocation.PATH,
                )
                for pname in extract_path_param_names(full_path)
            ]

            seen_query: set[str] = set()
            for qmatch in _QUERY_ACCESS_RE.finditer(block_text):
                qname = qmatch.group(1)
                if qname not in seen_query:
                    seen_query.add(qname)
                    params.append(
                        ParameterIR(
                            name=qname,
                            type_annotation="string",
                            required=False,
                            location=ParameterLocation.QUERY,
                        )
                    )

            body_schema: str | None = None
            body_match = _BODY_CAST_RE.search(block_text)
            if body_match and body_match.group(1) in schema_names:
                body_schema = body_match.group(1)
            elif method in {HttpMethod.POST, HttpMethod.PUT, HttpMethod.PATCH}:
                # Also match typed destructuring `const body: CreateUserDto = req.body`
                typed_body = re.search(r":\s*([A-Z][A-Za-z0-9_]*)\s*=\s*req\.body", block_text)
                if typed_body:
                    body_schema = typed_body.group(1)

            error_codes = sorted({int(c) for c in _STATUS_CODE_RE.findall(block_text)})
            success_code = 201 if method == HttpMethod.POST and "201" in block_text else 200
            summary = self._extract_preceding_comment(lines, start_line)

            responses = [ResponseSpecIR(status_code=success_code, description="Successful response")]
            for code in error_codes:
                responses.append(ResponseSpecIR(status_code=code, description=f"Error response ({code})"))

            endpoints.append(
                EndpointIR(
                    id=f"{method.value} {full_path}",
                    framework=FrameworkKind.EXPRESS,
                    method=method,
                    path=full_path,
                    handler_name=handler_name,
                    module_path=module.path,
                    summary=summary,
                    parameters=params,
                    request_body_schema=body_schema,
                    responses=responses,
                    error_codes=error_codes,
                    auth_required=auth_required,
                    location=SourceLocation(
                        file_path=module.path,
                        start_line=start_line,
                        end_line=min(len(lines), start_line + 5),
                    ),
                )
            )

        endpoints.sort(key=lambda e: (e.path, e.method.value, e.handler_name))
        return endpoints

    @staticmethod
    def _infer_handler_name(rest: str, method: HttpMethod, path: str) -> str:
        """Infer a clean handler name from middleware/handler args or route."""
        parts = [p.strip() for p in rest.split(",") if p.strip()]
        if parts:
            last = parts[-1]
            if re.match(r"^[a-zA-Z_$][\w$.]*$", last):
                return last
        slug = re.sub(r"[^a-zA-Z0-9]+", "_", path).strip("_") or "root"
        return f"{method.value.lower()}_{slug}"

    @staticmethod
    def _extract_preceding_comment(lines: list[str], start_line: int) -> str | None:
        """Read a short `//` or `/** */` comment directly above the route registration."""
        idx = start_line - 2
        if idx < 0:
            return None
        line = lines[idx].strip()
        if line.startswith("//"):
            return line.lstrip("/").strip()
        if line.endswith("*/"):
            collected: list[str] = []
            while idx >= 0:
                curr = lines[idx].strip()
                cleaned = curr.strip("/* ").strip()
                if cleaned:
                    collected.append(cleaned)
                if "/*" in curr:
                    break
                idx -= 1
            collected.reverse()
            return " ".join(collected) or None
        return None
