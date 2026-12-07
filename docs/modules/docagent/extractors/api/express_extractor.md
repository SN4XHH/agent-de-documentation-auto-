# docagent.extractors.api.express_extractor

> **Chemin** : `docagent/extractors/api/express_extractor.py` · **Langage** : `python` · **Couche** : `api` · **LOC** : 164

## Aperçu

Express.js / TypeScript route extractor using tree-sitter and AST pattern matching.


**Concepts clés** : layer:api · language:python



## Dépendances

| Cible | Type | Symboles | Portée |
|---|---|---|---|
| `__future__` | `from_import` | annotations | external |
| `docagent.extractors.api.base` | `from_import` | BaseAPIExtractor, extract_path_param_names, normalize_route_path | external |
| `docagent.ir.models` | `from_import` | EndpointIR, FrameworkKind, HttpMethod, Language, ModuleIR, ParameterIR, ParameterLocation, ResponseSpecIR, SourceLocation | external |
| `re` | `import` | re | external |




## Schémas & Modèles


### `ExpressExtractor` (`sqlalchemy`)


Extract Express routes, middleware auth hints, parameters, and status codes.






## Symboles



### `_EXPRESS_ROUTE_RE` (`constant`)

```python
_EXPRESS_ROUTE_RE
```

- **Visibilité** : `protected`

- **Source** : `docagent/extractors/api/express_extractor.py#L24-L27`

Symbole `_EXPRESS_ROUTE_RE` (constant).


> Signature : `_EXPRESS_ROUTE_RE`






---

### `_STATUS_CODE_RE` (`constant`)

```python
_STATUS_CODE_RE
```

- **Visibilité** : `protected`

- **Source** : `docagent/extractors/api/express_extractor.py#L28-L28`

Symbole `_STATUS_CODE_RE` (constant).


> Signature : `_STATUS_CODE_RE`






---

### `_BODY_CAST_RE` (`constant`)

```python
_BODY_CAST_RE
```

- **Visibilité** : `protected`

- **Source** : `docagent/extractors/api/express_extractor.py#L29-L29`

Symbole `_BODY_CAST_RE` (constant).


> Signature : `_BODY_CAST_RE`






---

### `_QUERY_ACCESS_RE` (`constant`)

```python
_QUERY_ACCESS_RE
```

- **Visibilité** : `protected`

- **Source** : `docagent/extractors/api/express_extractor.py#L30-L30`

Symbole `_QUERY_ACCESS_RE` (constant).


> Signature : `_QUERY_ACCESS_RE`






---

### `ExpressExtractor` (`class`)

```python
class ExpressExtractor(BaseAPIExtractor)
```

- **Visibilité** : `public`

- **Source** : `docagent/extractors/api/express_extractor.py#L33-L164`

Extract Express routes, middleware auth hints, parameters, and status codes.


> Signature : `class ExpressExtractor(BaseAPIExtractor)`





#### `ExpressExtractor.extract` (`method`)

```python
def extract(module: ModuleIR, source: str) -> list[EndpointIR]
```

- **Retour** : `list[EndpointIR]`
Extract Express EndpointIRs from TypeScript or JavaScript source.


| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `module` | `ModuleIR` | ✅ | `—` | Paramètre `module`. |
| `source` | `str` | ✅ | `—` | Paramètre `source`. |



#### `ExpressExtractor._infer_handler_name` (`method`)

```python
def _infer_handler_name(rest: str, method: HttpMethod, path: str) -> str
```

- **Retour** : `str`
Infer a clean handler name from middleware/handler args or route.


| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `rest` | `str` | ✅ | `—` | Paramètre `rest`. |
| `method` | `HttpMethod` | ✅ | `—` | Paramètre `method`. |
| `path` | `str` | ✅ | `—` | Paramètre `path`. |



#### `ExpressExtractor._extract_preceding_comment` (`method`)

```python
def _extract_preceding_comment(lines: list[str], start_line: int) -> str | None
```

- **Retour** : `str | None`
Read a short `//` or `/** */` comment directly above the route registration.


| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `lines` | `list[str]` | ✅ | `—` | Paramètre `lines`. |
| `start_line` | `int` | ✅ | `—` | Paramètre `start_line`. |




---

