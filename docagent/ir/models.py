"""Intermediate Representation (IR) Pydantic v2 models for DocAgent."""

from __future__ import annotations

from enum import StrEnum
from typing import Any, Literal

from pydantic import BaseModel, Field


class Language(StrEnum):
    """Supported source code languages."""

    PYTHON = "python"
    TYPESCRIPT = "typescript"
    JAVASCRIPT = "javascript"
    GO = "go"
    JAVA = "java"


class SymbolKind(StrEnum):
    """Kind of static code symbol extracted into the IR."""

    MODULE = "module"
    CLASS = "class"
    INTERFACE = "interface"
    STRUCT = "struct"
    ENUM = "enum"
    FUNCTION = "function"
    METHOD = "method"
    PROPERTY = "property"
    CONSTANT = "constant"
    TYPE_ALIAS = "type_alias"


class Visibility(StrEnum):
    """Visibility level of a symbol."""

    PUBLIC = "public"
    PROTECTED = "protected"
    PRIVATE = "private"
    INTERNAL = "internal"


class HttpMethod(StrEnum):
    """Supported HTTP methods for API endpoints."""

    GET = "GET"
    POST = "POST"
    PUT = "PUT"
    PATCH = "PATCH"
    DELETE = "DELETE"
    OPTIONS = "OPTIONS"
    HEAD = "HEAD"


class ParameterLocation(StrEnum):
    """Location of an HTTP API parameter."""

    PATH = "path"
    QUERY = "query"
    HEADER = "header"
    COOKIE = "cookie"
    BODY = "body"


class LayerKind(StrEnum):
    """Architectural layer classification for a module."""

    API = "api"
    SERVICE = "service"
    DATA = "data"
    DOMAIN = "domain"
    UTIL = "util"
    UNKNOWN = "unknown"


class FrameworkKind(StrEnum):
    """Supported web/API frameworks."""

    FASTAPI = "fastapi"
    FLASK = "flask"
    EXPRESS = "express"
    NESTJS = "nestjs"
    SPRING = "spring"


class SourceLocation(BaseModel):
    """Exact source file span for a symbol or endpoint."""

    file_path: str
    start_line: int = Field(ge=1)
    end_line: int = Field(ge=1)


class ParameterIR(BaseModel):
    """Function, method, or endpoint parameter metadata."""

    name: str
    type_annotation: str | None = None
    default_value: str | None = None
    required: bool = True
    description: str | None = None
    kind: Literal["positional", "keyword", "var_positional", "var_keyword"] = "positional"
    location: ParameterLocation | None = None


class FieldIR(BaseModel):
    """Field or property definition inside a data model, DTO, or interface."""

    name: str
    type_annotation: str | None = None
    required: bool = True
    default_value: str | None = None
    description: str | None = None
    nested_ref: str | None = None


SchemaKind = Literal[
    "pydantic",
    "dataclass",
    "typed_dict",
    "sqlalchemy",
    "ts_interface",
    "dto",
    "go_struct",
    "java_class",
    "enum",
    "other",
]


class SchemaIR(BaseModel):
    """Structured data schema (Pydantic model, DTO, TS interface, Go struct, ORM model)."""

    name: str
    module_path: str
    kind: SchemaKind = "other"
    fields: list[FieldIR] = Field(default_factory=list)
    enum_values: list[str] = Field(default_factory=list)
    bases: list[str] = Field(default_factory=list)
    table_name: str | None = None
    description: str | None = None
    location: SourceLocation | None = None


class SymbolIR(BaseModel):
    """Code symbol extracted deterministically from source code."""

    id: str
    name: str
    qualified_name: str
    kind: SymbolKind
    visibility: Visibility = Visibility.PUBLIC
    signature: str
    parameters: list[ParameterIR] = Field(default_factory=list)
    return_type: str | None = None
    decorators: list[str] = Field(default_factory=list)
    bases: list[str] = Field(default_factory=list)
    docstring: str | None = None
    comments: list[str] = Field(default_factory=list)
    is_async: bool = False
    children: list[SymbolIR] = Field(default_factory=list)
    location: SourceLocation


class ResponseSpecIR(BaseModel):
    """Expected HTTP response specification for an endpoint."""

    status_code: int = Field(ge=100, le=599)
    description: str = "Successful response"
    content_type: str = "application/json"
    schema_ref: str | None = None
    is_list: bool = False
    example: Any | None = None


class EndpointIR(BaseModel):
    """HTTP API endpoint extracted deterministically from route definitions."""

    id: str
    framework: FrameworkKind
    method: HttpMethod
    path: str
    handler_name: str
    module_path: str
    summary: str | None = None
    description: str | None = None
    tags: list[str] = Field(default_factory=list)
    parameters: list[ParameterIR] = Field(default_factory=list)
    request_body_schema: str | None = None
    responses: list[ResponseSpecIR] = Field(default_factory=list)
    error_codes: list[int] = Field(default_factory=list)
    auth_required: bool = False
    location: SourceLocation


DependencyKind = Literal[
    "import",
    "from_import",
    "require",
    "es_import",
    "java_import",
    "go_import",
]


class DependencyIR(BaseModel):
    """Directed import dependency from one module to another module or package."""

    source_module: str
    target_module: str
    imported_symbols: list[str] = Field(default_factory=list)
    is_external: bool = False
    kind: DependencyKind = "import"


class ModuleIR(BaseModel):
    """Complete deterministic representation of a single source module."""

    path: str
    name: str
    language: Language
    sha256: str
    docstring: str | None = None
    layer: LayerKind = LayerKind.UNKNOWN
    symbols: list[SymbolIR] = Field(default_factory=list)
    schemas: list[SchemaIR] = Field(default_factory=list)
    endpoints: list[EndpointIR] = Field(default_factory=list)
    dependencies: list[DependencyIR] = Field(default_factory=list)
    parse_errors: list[str] = Field(default_factory=list)
    lines_of_code: int = Field(default=0, ge=0)

    def sort_deterministic(self) -> None:
        """Sort all collections in this module deterministically."""
        self.symbols.sort(key=lambda s: (s.location.start_line, s.name, s.id))
        for sym in self.symbols:
            sym.children.sort(key=lambda c: (c.location.start_line, c.name, c.id))
        self.schemas.sort(key=lambda sc: (sc.name, sc.module_path))
        self.endpoints.sort(key=lambda ep: (ep.path, ep.method.value, ep.handler_name))
        self.dependencies.sort(key=lambda d: (d.target_module, d.kind))
        self.parse_errors.sort()


class ProjectIR(BaseModel):
    """Top-level deterministic IR for the entire analyzed repository."""

    project_name: str
    root_path: str
    commit_sha: str | None = None
    modules: list[ModuleIR] = Field(default_factory=list)
    schemas: dict[str, SchemaIR] = Field(default_factory=dict)
    endpoints: list[EndpointIR] = Field(default_factory=list)
    dependencies: list[DependencyIR] = Field(default_factory=list)
    layers: dict[LayerKind, list[str]] = Field(default_factory=dict)

    def sort_deterministic(self) -> None:
        """Sort modules, endpoints, dependencies, schemas, and layers stably."""
        self.modules.sort(key=lambda m: m.path)
        for mod in self.modules:
            mod.sort_deterministic()
        self.schemas = {k: self.schemas[k] for k in sorted(self.schemas)}
        self.endpoints.sort(key=lambda ep: (ep.path, ep.method.value, ep.module_path, ep.handler_name))
        self.dependencies.sort(key=lambda d: (d.source_module, d.target_module, d.kind))
        self.layers = {layer: sorted(paths) for layer, paths in sorted(self.layers.items(), key=lambda item: item[0].value)}
