"""OpenAPI 3.1 specification and human-readable API documentation generator."""

from __future__ import annotations

import json
import re
from pathlib import Path
from typing import Any

import yaml
from jinja2 import Environment, FileSystemLoader
from openapi_spec_validator import validate

from docagent.ir.models import (
    FieldIR,
    HttpMethod,
    ParameterLocation,
    ProjectIR,
    SchemaIR,
)

_TEMPLATE_DIR = Path(__file__).resolve().parent.parent / "templates"


def type_to_json_schema(
    type_str: str | None,
    known_schemas: set[str],
) -> dict[str, Any]:
    """Deterministically convert a Python/TS/Go/Java type annotation to JSON Schema 3.1."""
    if not type_str:
        return {"type": "string"}
    cleaned = type_str.strip()

    # Optional[T] or T | None or T | null
    opt_match = re.match(r"^(?:Optional|Option)\[(.+)\]$", cleaned)
    if opt_match:
        inner = type_to_json_schema(opt_match.group(1), known_schemas)
        return {"anyOf": [inner, {"type": "null"}]}
    if "|" in cleaned:
        parts = [p.strip() for p in cleaned.split("|")]
        non_null = [p for p in parts if p not in {"None", "null", "undefined"}]
        if len(non_null) == 1 and len(non_null) < len(parts):
            inner = type_to_json_schema(non_null[0], known_schemas)
            return {"anyOf": [inner, {"type": "null"}]}

    # List / Array
    list_match = re.match(r"^(?:list|List|Array|Sequence)\[(.+)\]$", cleaned)
    if list_match:
        return {"type": "array", "items": type_to_json_schema(list_match.group(1), known_schemas)}
    if cleaned.endswith("[]"):
        return {"type": "array", "items": type_to_json_schema(cleaned[:-2], known_schemas)}
    if cleaned.startswith("[]"):
        return {"type": "array", "items": type_to_json_schema(cleaned[2:], known_schemas)}

    # Dict / Record
    if re.match(r"^(?:dict|Dict|Record|Map)\b", cleaned):
        return {"type": "object", "additionalProperties": True}

    lower = cleaned.lower()
    if lower in {"str", "string", "char"}:
        return {"type": "string"}
    if lower in {"int", "int32", "int64", "integer", "long"}:
        return {"type": "integer"}
    if lower in {"float", "float32", "float64", "double", "number", "decimal"}:
        return {"type": "number"}
    if lower in {"bool", "boolean"}:
        return {"type": "boolean"}
    if lower in {"uuid", "uuid4"}:
        return {"type": "string", "format": "uuid"}
    if lower in {"datetime", "date-time", "instant", "offsetdatetime"}:
        return {"type": "string", "format": "date-time"}
    if lower in {"date", "localdate"}:
        return {"type": "string", "format": "date"}
    if lower in {"any", "object", "unknown", "interface{}"}:
        return {"type": "object"}

    base_name = cleaned.split(".")[-1]
    if base_name in known_schemas:
        return {"$ref": f"#/components/schemas/{base_name}"}
    return {"type": "string"}


def _example_value_for_field(field: FieldIR, schemas: dict[str, SchemaIR], depth: int = 0) -> Any:
    """Build a deterministic JSON example value for a SchemaIR field."""
    if depth > 2:
        return {}
    t = (field.type_annotation or "string").lower()
    if "bool" in t:
        return True
    if any(k in t for k in ("int", "long")):
        return 1
    if any(k in t for k in ("float", "number", "double", "decimal")):
        return 19.99
    if t.startswith(("list[", "array[")) or t.endswith("[]"):
        return []
    if "email" in field.name.lower():
        return "user@example.com"
    if "uuid" in t:
        return "550e8400-e29b-41d4-a716-446655440000"
    if "date" in t:
        return "2026-01-15T10:00:00Z"
    clean_ref = field.nested_ref or (field.type_annotation or "")
    if clean_ref in schemas:
        return build_schema_example(schemas[clean_ref], schemas, depth=depth + 1)
    return f"sample_{field.name}"


def build_schema_example(schema: SchemaIR, schemas: dict[str, SchemaIR], depth: int = 0) -> dict[str, Any]:
    """Generate a deterministic JSON object example for a SchemaIR."""
    if schema.enum_values:
        return {"value": schema.enum_values[0].split("=")[0].strip()}
    return {f.name: _example_value_for_field(f, schemas, depth=depth) for f in schema.fields}


def build_openapi_spec(
    project: ProjectIR,
    version: str = "0.1.0",
    endpoint_descriptions: dict[str, str] | None = None,
) -> dict[str, Any]:
    """Build and validate an OpenAPI 3.1.0 dictionary from a ProjectIR."""
    descriptions = endpoint_descriptions or {}
    known_schemas = set(project.schemas.keys())

    components_schemas: dict[str, Any] = {}
    for schema_name in sorted(project.schemas):
        schema = project.schemas[schema_name]
        if schema.kind == "enum" and schema.enum_values:
            components_schemas[schema_name] = {
                "type": "string",
                "enum": [v.split("=")[0].strip() for v in schema.enum_values],
                "description": schema.description or f"Enum {schema_name}",
            }
            continue

        properties: dict[str, Any] = {}
        required_fields: list[str] = []
        for field in schema.fields:
            prop_schema = type_to_json_schema(field.type_annotation, known_schemas)
            if field.description:
                prop_schema["description"] = field.description
            properties[field.name] = prop_schema
            if field.required:
                required_fields.append(field.name)

        schema_obj: dict[str, Any] = {
            "type": "object",
            "properties": properties,
        }
        if schema.description:
            schema_obj["description"] = schema.description
        if required_fields:
            schema_obj["required"] = required_fields
        components_schemas[schema_name] = schema_obj

    paths: dict[str, dict[str, Any]] = {}
    has_security = any(ep.auth_required for ep in project.endpoints)

    for ep in sorted(project.endpoints, key=lambda e: (e.path, e.method.value)):
        path_item = paths.setdefault(ep.path, {})
        method_key = ep.method.value.lower()

        oa_params: list[dict[str, Any]] = []
        for param in ep.parameters:
            if param.location == ParameterLocation.BODY:
                continue
            loc = param.location.value if param.location else "query"
            oa_params.append(
                {
                    "name": param.name,
                    "in": loc,
                    "required": True if loc == "path" else param.required,
                    "schema": type_to_json_schema(param.type_annotation, known_schemas),
                    "description": param.description or f"Parameter {param.name}",
                }
            )

        responses: dict[str, Any] = {}
        for resp in ep.responses:
            resp_obj: dict[str, Any] = {"description": resp.description}
            if resp.schema_ref and resp.schema_ref in known_schemas:
                ref_schema: dict[str, Any] = {"$ref": f"#/components/schemas/{resp.schema_ref}"}
                if resp.is_list:
                    ref_schema = {"type": "array", "items": ref_schema}
                resp_obj["content"] = {resp.content_type: {"schema": ref_schema}}
            responses[str(resp.status_code)] = resp_obj

        if not responses:
            responses["200"] = {"description": "Successful response"}

        operation: dict[str, Any] = {
            "operationId": f"{ep.handler_name}_{method_key}_{re.sub(r'[^a-zA-Z0-9]+', '_', ep.path).strip('_') or 'root'}",
            "summary": ep.summary or f"{ep.method.value} {ep.path}",
            "description": descriptions.get(ep.id) or ep.description or ep.summary or "",
            "responses": responses,
        }
        if ep.tags:
            operation["tags"] = ep.tags
        if oa_params:
            operation["parameters"] = oa_params
        if ep.request_body_schema and ep.method in {HttpMethod.POST, HttpMethod.PUT, HttpMethod.PATCH}:
            body_schema = (
                {"$ref": f"#/components/schemas/{ep.request_body_schema}"}
                if ep.request_body_schema in known_schemas
                else {"type": "object"}
            )
            operation["requestBody"] = {
                "required": True,
                "content": {"application/json": {"schema": body_schema}},
            }
        if ep.auth_required:
            operation["security"] = [{"bearerAuth": []}]

        path_item[method_key] = operation

    spec: dict[str, Any] = {
        "openapi": "3.1.0",
        "info": {
            "title": f"{project.project_name} API",
            "version": version,
            "description": f"OpenAPI 3.1 specification generated by DocAgent for {project.project_name}.",
        },
        "paths": paths,
    }

    components: dict[str, Any] = {}
    if components_schemas:
        components["schemas"] = components_schemas
    if has_security:
        components["securitySchemes"] = {
            "bearerAuth": {
                "type": "http",
                "scheme": "bearer",
                "bearerFormat": "JWT",
            }
        }
    if components:
        spec["components"] = components

    validate(spec)
    return spec


def render_openapi_yaml(spec: dict[str, Any]) -> str:
    """Serialize an OpenAPI specification dict into deterministic YAML."""
    return yaml.safe_dump(spec, sort_keys=False, allow_unicode=True)


def render_api_readme(
    project: ProjectIR,
    lang: str = "fr",
    endpoint_descriptions: dict[str, str] | None = None,
) -> str:
    """Render docs/api/README.md with request and response examples for each endpoint."""
    env = Environment(loader=FileSystemLoader(str(_TEMPLATE_DIR)), autoescape=False)
    template = env.get_template("api_readme.md.j2")
    descriptions = endpoint_descriptions or {}

    rendered_endpoints: list[dict[str, Any]] = []
    for ep in sorted(project.endpoints, key=lambda e: (e.path, e.method.value)):
        req_example: str | None = None
        if ep.request_body_schema and ep.request_body_schema in project.schemas:
            req_example = json.dumps(
                build_schema_example(project.schemas[ep.request_body_schema], project.schemas),
                indent=2,
                ensure_ascii=False,
            )

        sample_path = re.sub(r"\{([^}]+)\}", "1", ep.path)
        curl_parts = [f"curl -X {ep.method.value} http://localhost:8000{sample_path}"]
        if ep.auth_required:
            curl_parts.append('-H "Authorization: Bearer <token>"')
        if req_example:
            curl_parts.append('-H "Content-Type: application/json"')
            curl_parts.append(f"-d '{json.dumps(json.loads(req_example))}'")

        resp_example_obj: Any = {"status": "ok"}
        for resp in ep.responses:
            if resp.status_code < 400 and resp.schema_ref and resp.schema_ref in project.schemas:
                built = build_schema_example(project.schemas[resp.schema_ref], project.schemas)
                resp_example_obj = [built] if resp.is_list else built
                break

        rendered_endpoints.append(
            {
                "method": ep.method.value,
                "path": ep.path,
                "handler_name": ep.handler_name,
                "module_path": ep.module_path,
                "framework": ep.framework.value,
                "tags": ep.tags,
                "auth_required": ep.auth_required,
                "summary": ep.summary,
                "description": descriptions.get(ep.id) or ep.description,
                "parameters": [
                    {
                        "name": p.name,
                        "location": p.location.value if p.location else "query",
                        "type_annotation": p.type_annotation,
                        "required": p.required,
                        "description": p.description,
                    }
                    for p in ep.parameters
                ],
                "responses": ep.responses,
                "request_example": req_example,
                "curl_example": " \\\n  ".join(curl_parts),
                "response_example": json.dumps(resp_example_obj, indent=2, ensure_ascii=False),
            }
        )

    is_fr = lang == "fr"
    return template.render(
        title=f"Documentation API — {project.project_name}" if is_fr else f"API Documentation — {project.project_name}",
        intro=(
            "Spécification générée automatiquement à partir du code source."
            if is_fr
            else "Specification automatically generated from source code."
        ),
        summary_heading="Vue d'ensemble des endpoints" if is_fr else "Endpoints Overview",
        col_method="Méthode" if is_fr else "Method",
        col_path="Chemin" if is_fr else "Path",
        col_handler="Handler",
        col_auth="Auth",
        col_summary="Résumé" if is_fr else "Summary",
        details_heading="Détails des endpoints" if is_fr else "Endpoint Details",
        params_heading="Paramètres" if is_fr else "Parameters",
        req_example_heading="Exemple de requête" if is_fr else "Request Example",
        resp_example_heading="Réponses & exemple" if is_fr else "Responses & Example",
        endpoints=rendered_endpoints,
    )


def generate_api_docs(
    project: ProjectIR,
    output_dir: Path,
    lang: str = "fr",
    endpoint_descriptions: dict[str, str] | None = None,
    dry_run: bool = False,
) -> dict[Path, str]:
    """Generate `openapi.yaml` and `README.md` under `output_dir`."""
    spec = build_openapi_spec(project, endpoint_descriptions=endpoint_descriptions)
    openapi_yaml = render_openapi_yaml(spec)
    api_readme = render_api_readme(project, lang=lang, endpoint_descriptions=endpoint_descriptions)

    files: dict[Path, str] = {
        output_dir / "openapi.yaml": openapi_yaml,
        output_dir / "README.md": api_readme,
    }
    if not dry_run:
        output_dir.mkdir(parents=True, exist_ok=True)
        for path, content in files.items():
            path.write_text(content, encoding="utf-8")
    return files
