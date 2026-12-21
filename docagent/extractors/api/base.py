"""Base API extractor interface and shared path/parameter utilities."""

from __future__ import annotations

import re
from abc import ABC, abstractmethod

from docagent.ir.models import EndpointIR, FrameworkKind, ModuleIR

_FLASK_PARAM_RE = re.compile(r"<(?:[a-zA-Z_]+:)?([a-zA-Z_][a-zA-Z0-9_]*)>")
_FASTAPI_TYPED_PARAM_RE = re.compile(r"\{([a-zA-Z_][a-zA-Z0-9_]*):[a-zA-Z_][a-zA-Z0-9_]*\}")
_EXPRESS_PARAM_RE = re.compile(r"(?<=/):([a-zA-Z_][a-zA-Z0-9_]*)")
_OPENAPI_PARAM_RE = re.compile(r"\{([a-zA-Z_][a-zA-Z0-9_]*)\}")


def normalize_route_path(prefix: str, route: str) -> str:
    """Combine prefix and route path into a clean OpenAPI-style path with `{param}` placeholders."""
    clean_prefix = prefix.strip().strip("/")
    clean_route = route.strip().strip("/")

    if clean_prefix and clean_route:
        combined = f"/{clean_prefix}/{clean_route}"
    elif clean_prefix:
        combined = f"/{clean_prefix}"
    elif clean_route:
        combined = f"/{clean_route}"
    else:
        combined = "/"

    # Convert FastAPI/Starlette {doc_path:path} -> {doc_path}, Flask <int:id> -> {id}, and Express /:id -> /{id}
    combined = _FASTAPI_TYPED_PARAM_RE.sub(r"{\1}", combined)
    combined = _FLASK_PARAM_RE.sub(r"{\1}", combined)
    combined = _EXPRESS_PARAM_RE.sub(r"{\1}", combined)
    return re.sub(r"/{2,}", "/", combined)


def extract_path_param_names(openapi_path: str) -> list[str]:
    """Extract ordered path parameter names from an OpenAPI path string."""
    return _OPENAPI_PARAM_RE.findall(openapi_path)


class BaseAPIExtractor(ABC):
    """Abstract base class for framework-specific HTTP endpoint extractors."""

    framework: FrameworkKind

    @abstractmethod
    def extract(self, module: ModuleIR, source: str) -> list[EndpointIR]:
        """Extract EndpointIR definitions from a module and its raw source."""
