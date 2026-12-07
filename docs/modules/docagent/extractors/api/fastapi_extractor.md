# docagent.extractors.api.fastapi_extractor

> **Chemin** : `docagent/extractors/api/fastapi_extractor.py` · **Langage** : `python` · **Couche** : `api` · **LOC** : 297

## Aperçu

FastAPI endpoint extractor using Python AST.


**Concepts clés** : layer:api · language:python



## Dépendances

| Cible | Type | Symboles | Portée |
|---|---|---|---|
| `__future__` | `from_import` | annotations | external |
| `ast` | `import` | ast | external |
| `docagent.extractors.api.base` | `from_import` | BaseAPIExtractor, extract_path_param_names, normalize_route_path | external |
| `docagent.ir.models` | `from_import` | EndpointIR, FrameworkKind, HttpMethod, Language, ModuleIR, ParameterIR, ParameterLocation, ResponseSpecIR, SourceLocation | external |
| `re` | `import` | re | external |




## Schémas & Modèles


### `FastAPIExtractor` (`sqlalchemy`)


Extract routes, parameters, schemas, and error codes from FastAPI modules.






## Symboles



### `_HTTP_METHODS` (`constant`)

```python
_HTTP_METHODS
```

- **Visibilité** : `protected`

- **Source** : `docagent/extractors/api/fastapi_extractor.py#L25-L25`

Symbole `_HTTP_METHODS` (constant).


> Signature : `_HTTP_METHODS`






---

### `_PRIMITIVE_TYPES` (`constant`)

```python
_PRIMITIVE_TYPES
```

- **Visibilité** : `protected`

- **Source** : `docagent/extractors/api/fastapi_extractor.py#L26-L26`

Symbole `_PRIMITIVE_TYPES` (constant).


> Signature : `_PRIMITIVE_TYPES`






---

### `_unparse` (`function`)

```python
def _unparse(node: ast.AST | None) -> str | None
```

- **Visibilité** : `protected`
- **Retour** : `str | None`
- **Source** : `docagent/extractors/api/fastapi_extractor.py#L29-L35`

Symbole `_unparse` (function).


> Signature : `def _unparse(node: ast.AST | None) -> str | None`



| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `node` | `ast.AST | None` | ✅ | `—` | Paramètre `node` (ast.AST | None). |





---

### `_const_str` (`function`)

```python
def _const_str(node: ast.AST | None) -> str | None
```

- **Visibilité** : `protected`
- **Retour** : `str | None`
- **Source** : `docagent/extractors/api/fastapi_extractor.py#L38-L41`

Symbole `_const_str` (function).


> Signature : `def _const_str(node: ast.AST | None) -> str | None`



| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `node` | `ast.AST | None` | ✅ | `—` | Paramètre `node` (ast.AST | None). |





---

### `_const_int` (`function`)

```python
def _const_int(node: ast.AST | None) -> int | None
```

- **Visibilité** : `protected`
- **Retour** : `int | None`
- **Source** : `docagent/extractors/api/fastapi_extractor.py#L44-L47`

Symbole `_const_int` (function).


> Signature : `def _const_int(node: ast.AST | None) -> int | None`



| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `node` | `ast.AST | None` | ✅ | `—` | Paramètre `node` (ast.AST | None). |





---

### `FastAPIExtractor` (`class`)

```python
class FastAPIExtractor(BaseAPIExtractor)
```

- **Visibilité** : `public`

- **Source** : `docagent/extractors/api/fastapi_extractor.py#L50-L297`

Extract routes, parameters, schemas, and error codes from FastAPI modules.


> Signature : `class FastAPIExtractor(BaseAPIExtractor)`





#### `FastAPIExtractor.extract` (`method`)

```python
def extract(module: ModuleIR, source: str) -> list[EndpointIR]
```

- **Retour** : `list[EndpointIR]`
Extract FastAPI EndpointIRs from Python source.


| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `module` | `ModuleIR` | ✅ | `—` | Paramètre `module`. |
| `source` | `str` | ✅ | `—` | Paramètre `source`. |



#### `FastAPIExtractor._find_router_prefixes` (`method`)

```python
def _find_router_prefixes(tree: ast.Module) -> dict[str, str]
```

- **Retour** : `dict[str, str]`
Map APIRouter variable names to their configured `prefix` string.


| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `tree` | `ast.Module` | ✅ | `—` | Paramètre `tree`. |



#### `FastAPIExtractor._parse_route_decorator` (`method`)

```python
def _parse_route_decorator(dec: ast.expr, fn: ast.FunctionDef | ast.AsyncFunctionDef, module: ModuleIR, router_prefixes: dict[str, str]) -> EndpointIR | None
```

- **Retour** : `EndpointIR | None`
Inspect a decorator call like `@router.post('/items')`.


| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `dec` | `ast.expr` | ✅ | `—` | Paramètre `dec`. |
| `fn` | `ast.FunctionDef | ast.AsyncFunctionDef` | ✅ | `—` | Paramètre `fn`. |
| `module` | `ModuleIR` | ✅ | `—` | Paramètre `module`. |
| `router_prefixes` | `dict[str, str]` | ✅ | `—` | Paramètre `router_prefixes`. |



#### `FastAPIExtractor._extract_handler_params` (`method`)

```python
def _extract_handler_params(fn: ast.FunctionDef | ast.AsyncFunctionDef, path_param_names: set[str], local_schemas: set[str]) -> tuple[list[ParameterIR], str | None, bool]
```

- **Retour** : `tuple[list[ParameterIR], str | None, bool]`
Classify FastAPI handler parameters into path/query/header/cookie/body.


| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `fn` | `ast.FunctionDef | ast.AsyncFunctionDef` | ✅ | `—` | Paramètre `fn`. |
| `path_param_names` | `set[str]` | ✅ | `—` | Paramètre `path_param_names`. |
| `local_schemas` | `set[str]` | ✅ | `—` | Paramètre `local_schemas`. |



#### `FastAPIExtractor._extract_error_codes` (`method`)

```python
def _extract_error_codes(fn: ast.FunctionDef | ast.AsyncFunctionDef) -> list[int]
```

- **Retour** : `list[int]`
Collect HTTPException status codes raised inside a FastAPI handler.


| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `fn` | `ast.FunctionDef | ast.AsyncFunctionDef` | ✅ | `—` | Paramètre `fn`. |




---

