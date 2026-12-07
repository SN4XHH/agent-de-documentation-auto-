# docagent.extractors.api.flask_extractor

> **Chemin** : `docagent/extractors/api/flask_extractor.py` · **Langage** : `python` · **Couche** : `api` · **LOC** : 173

## Aperçu

Flask endpoint extractor using Python AST.


**Concepts clés** : layer:api · language:python



## Dépendances

| Cible | Type | Symboles | Portée |
|---|---|---|---|
| `__future__` | `from_import` | annotations | external |
| `ast` | `import` | ast | external |
| `docagent.extractors.api.base` | `from_import` | BaseAPIExtractor, extract_path_param_names, normalize_route_path | external |
| `docagent.ir.models` | `from_import` | EndpointIR, FrameworkKind, HttpMethod, Language, ModuleIR, ParameterIR, ParameterLocation, ResponseSpecIR, SourceLocation | external |




## Schémas & Modèles


### `FlaskExtractor` (`sqlalchemy`)


Extract Flask `@app.route` and `@bp.route` endpoints.






## Symboles



### `_METHOD_SHORTCUTS` (`constant`)

```python
_METHOD_SHORTCUTS
```

- **Visibilité** : `protected`

- **Source** : `docagent/extractors/api/flask_extractor.py#L24-L24`

Symbole `_METHOD_SHORTCUTS` (constant).


> Signature : `_METHOD_SHORTCUTS`






---

### `_unparse` (`function`)

```python
def _unparse(node: ast.AST | None) -> str | None
```

- **Visibilité** : `protected`
- **Retour** : `str | None`
- **Source** : `docagent/extractors/api/flask_extractor.py#L27-L33`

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
- **Source** : `docagent/extractors/api/flask_extractor.py#L36-L39`

Symbole `_const_str` (function).


> Signature : `def _const_str(node: ast.AST | None) -> str | None`



| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `node` | `ast.AST | None` | ✅ | `—` | Paramètre `node` (ast.AST | None). |





---

### `FlaskExtractor` (`class`)

```python
class FlaskExtractor(BaseAPIExtractor)
```

- **Visibilité** : `public`

- **Source** : `docagent/extractors/api/flask_extractor.py#L42-L173`

Extract Flask `@app.route` and `@bp.route` endpoints.


> Signature : `class FlaskExtractor(BaseAPIExtractor)`





#### `FlaskExtractor.extract` (`method`)

```python
def extract(module: ModuleIR, source: str) -> list[EndpointIR]
```

- **Retour** : `list[EndpointIR]`
Extract Flask EndpointIRs from Python source.


| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `module` | `ModuleIR` | ✅ | `—` | Paramètre `module`. |
| `source` | `str` | ✅ | `—` | Paramètre `source`. |



#### `FlaskExtractor._find_blueprint_prefixes` (`method`)

```python
def _find_blueprint_prefixes(tree: ast.Module) -> dict[str, str]
```

- **Retour** : `dict[str, str]`
Extract `url_prefix` from `Blueprint(...)` declarations.


| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `tree` | `ast.Module` | ✅ | `—` | Paramètre `tree`. |



#### `FlaskExtractor._parse_decorator` (`method`)

```python
def _parse_decorator(dec: ast.expr, fn: ast.FunctionDef | ast.AsyncFunctionDef, module: ModuleIR, bp_prefixes: dict[str, str]) -> list[EndpointIR]
```

- **Retour** : `list[EndpointIR]`
Extract one or more EndpointIRs from a Flask route decorator.


| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `dec` | `ast.expr` | ✅ | `—` | Paramètre `dec`. |
| `fn` | `ast.FunctionDef | ast.AsyncFunctionDef` | ✅ | `—` | Paramètre `fn`. |
| `module` | `ModuleIR` | ✅ | `—` | Paramètre `module`. |
| `bp_prefixes` | `dict[str, str]` | ✅ | `—` | Paramètre `bp_prefixes`. |



#### `FlaskExtractor._extract_error_codes` (`method`)

```python
def _extract_error_codes(fn: ast.FunctionDef | ast.AsyncFunctionDef) -> list[int]
```

- **Retour** : `list[int]`
Collect `abort(code)` error codes inside a Flask view.


| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `fn` | `ast.FunctionDef | ast.AsyncFunctionDef` | ✅ | `—` | Paramètre `fn`. |




---

