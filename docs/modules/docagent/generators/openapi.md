# docagent.generators.openapi

> **Chemin** : `docagent/generators/openapi.py` · **Langage** : `python` · **Couche** : `unknown` · **LOC** : 353

## Aperçu

OpenAPI 3.1 specification and human-readable API documentation generator.


**Concepts clés** : layer:unknown · language:python



## Dépendances

| Cible | Type | Symboles | Portée |
|---|---|---|---|
| `__future__` | `from_import` | annotations | external |
| `docagent.ir.models` | `from_import` | FieldIR, HttpMethod, ParameterLocation, ProjectIR, SchemaIR | external |
| `jinja2` | `from_import` | Environment, FileSystemLoader | external |
| `json` | `import` | json | external |
| `openapi_spec_validator` | `from_import` | validate | external |
| `pathlib` | `from_import` | Path | external |
| `re` | `import` | re | external |
| `typing` | `from_import` | Any | external |
| `yaml` | `import` | yaml | external |





## Symboles



### `_TEMPLATE_DIR` (`constant`)

```python
_TEMPLATE_DIR
```

- **Visibilité** : `protected`

- **Source** : `docagent/generators/openapi.py#L22-L22`

Symbole `_TEMPLATE_DIR` (constant).


> Signature : `_TEMPLATE_DIR`






---

### `type_to_json_schema` (`function`)

```python
def type_to_json_schema(type_str: str | None, known_schemas: set[str]) -> dict[str, Any]
```

- **Visibilité** : `public`
- **Retour** : `dict[str, Any]`
- **Source** : `docagent/generators/openapi.py#L25-L80`

Deterministically convert a Python/TS/Go/Java type annotation to JSON Schema 3.1.


> Signature : `def type_to_json_schema(type_str: str | None, known_schemas: set[str]) -> dict[str, Any]`



| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `type_str` | `str | None` | ✅ | `—` | Paramètre `type_str` (str | None). |
| `known_schemas` | `set[str]` | ✅ | `—` | Paramètre `known_schemas` (set[str]). |





---

### `_example_value_for_field` (`function`)

```python
def _example_value_for_field(field: FieldIR, schemas: dict[str, SchemaIR], depth: int = 0) -> Any
```

- **Visibilité** : `protected`
- **Retour** : `Any`
- **Source** : `docagent/generators/openapi.py#L83-L105`

Build a deterministic JSON example value for a SchemaIR field.


> Signature : `def _example_value_for_field(field: FieldIR, schemas: dict[str, SchemaIR], depth: int = 0) -> Any`



| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `field` | `FieldIR` | ✅ | `—` | Paramètre `field` (FieldIR). |
| `schemas` | `dict[str, SchemaIR]` | ✅ | `—` | Paramètre `schemas` (dict[str, SchemaIR]). |
| `depth` | `int` | ❌ | `0` | Paramètre `depth` (int). |





---

### `build_schema_example` (`function`)

```python
def build_schema_example(schema: SchemaIR, schemas: dict[str, SchemaIR], depth: int = 0) -> dict[str, Any]
```

- **Visibilité** : `public`
- **Retour** : `dict[str, Any]`
- **Source** : `docagent/generators/openapi.py#L108-L112`

Generate a deterministic JSON object example for a SchemaIR.


> Signature : `def build_schema_example(schema: SchemaIR, schemas: dict[str, SchemaIR], depth: int = 0) -> dict[str, Any]`



| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `schema` | `SchemaIR` | ✅ | `—` | Paramètre `schema` (SchemaIR). |
| `schemas` | `dict[str, SchemaIR]` | ✅ | `—` | Paramètre `schemas` (dict[str, SchemaIR]). |
| `depth` | `int` | ❌ | `0` | Paramètre `depth` (int). |





---

### `build_openapi_spec` (`function`)

```python
def build_openapi_spec(project: ProjectIR, version: str = '0.1.0', endpoint_descriptions: dict[str, str] | None = None) -> dict[str, Any]
```

- **Visibilité** : `public`
- **Retour** : `dict[str, Any]`
- **Source** : `docagent/generators/openapi.py#L115-L240`

Build and validate an OpenAPI 3.1.0 dictionary from a ProjectIR.


> Signature : `def build_openapi_spec(project: ProjectIR, version: str = '0.1.0', endpoint_descriptions: dict[str, str] | None = None) -> dict[str, Any]`



| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `project` | `ProjectIR` | ✅ | `—` | Paramètre `project` (ProjectIR). |
| `version` | `str` | ❌ | `'0.1.0'` | Paramètre `version` (str). |
| `endpoint_descriptions` | `dict[str, str] | None` | ❌ | `None` | Paramètre `endpoint_descriptions` (dict[str, str] | None). |





---

### `render_openapi_yaml` (`function`)

```python
def render_openapi_yaml(spec: dict[str, Any]) -> str
```

- **Visibilité** : `public`
- **Retour** : `str`
- **Source** : `docagent/generators/openapi.py#L243-L245`

Serialize an OpenAPI specification dict into deterministic YAML.


> Signature : `def render_openapi_yaml(spec: dict[str, Any]) -> str`



| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `spec` | `dict[str, Any]` | ✅ | `—` | Paramètre `spec` (dict[str, Any]). |





---

### `render_api_readme` (`function`)

```python
def render_api_readme(project: ProjectIR, lang: str = 'fr', endpoint_descriptions: dict[str, str] | None = None) -> str
```

- **Visibilité** : `public`
- **Retour** : `str`
- **Source** : `docagent/generators/openapi.py#L248-L330`

Render docs/api/README.md with request and response examples for each endpoint.


> Signature : `def render_api_readme(project: ProjectIR, lang: str = 'fr', endpoint_descriptions: dict[str, str] | None = None) -> str`



| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `project` | `ProjectIR` | ✅ | `—` | Paramètre `project` (ProjectIR). |
| `lang` | `str` | ❌ | `'fr'` | Paramètre `lang` (str). |
| `endpoint_descriptions` | `dict[str, str] | None` | ❌ | `None` | Paramètre `endpoint_descriptions` (dict[str, str] | None). |





---

### `generate_api_docs` (`function`)

```python
def generate_api_docs(project: ProjectIR, output_dir: Path, lang: str = 'fr', endpoint_descriptions: dict[str, str] | None = None, dry_run: bool = False) -> dict[Path, str]
```

- **Visibilité** : `public`
- **Retour** : `dict[Path, str]`
- **Source** : `docagent/generators/openapi.py#L333-L353`

Generate `openapi.yaml` and `README.md` under `output_dir`.


> Signature : `def generate_api_docs(project: ProjectIR, output_dir: Path, lang: str = 'fr', endpoint_descriptions: dict[str, str] | None = None, dry_run: bool = False) -> dict[Path, str]`



| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `project` | `ProjectIR` | ✅ | `—` | Paramètre `project` (ProjectIR). |
| `output_dir` | `Path` | ✅ | `—` | Paramètre `output_dir` (Path). |
| `lang` | `str` | ❌ | `'fr'` | Paramètre `lang` (str). |
| `endpoint_descriptions` | `dict[str, str] | None` | ❌ | `None` | Paramètre `endpoint_descriptions` (dict[str, str] | None). |
| `dry_run` | `bool` | ❌ | `False` | Paramètre `dry_run` (bool). |





---

