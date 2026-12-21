# docagent.extractors.api.base

> **Chemin** : `docagent/extractors/api/base.py` · **Langage** : `python` · **Couche** : `api` · **LOC** : 49

## Aperçu

Base API extractor interface and shared path/parameter utilities.


**Concepts clés** : layer:api · language:python



## Dépendances

| Cible | Type | Symboles | Portée |
|---|---|---|---|
| `__future__` | `from_import` | annotations | external |
| `abc` | `from_import` | ABC, abstractmethod | external |
| `docagent.ir.models` | `from_import` | EndpointIR, FrameworkKind, ModuleIR | external |
| `re` | `import` | re | external |




## Schémas & Modèles


### `BaseAPIExtractor` (`other`)


Abstract base class for framework-specific HTTP endpoint extractors.



| Champ | Type | Requis | Défaut |
|---|---|---|---|
| `framework` | `FrameworkKind` | ✅ | `—` |





## Symboles



### `_FLASK_PARAM_RE` (`constant`)

```python
_FLASK_PARAM_RE
```

- **Visibilité** : `protected`

- **Source** : `docagent/extractors/api/base.py#L10-L10`

Symbole `_FLASK_PARAM_RE` (constant).


> Signature : `_FLASK_PARAM_RE`






---

### `_FASTAPI_TYPED_PARAM_RE` (`constant`)

```python
_FASTAPI_TYPED_PARAM_RE
```

- **Visibilité** : `protected`

- **Source** : `docagent/extractors/api/base.py#L11-L11`

Symbole `_FASTAPI_TYPED_PARAM_RE` (constant).


> Signature : `_FASTAPI_TYPED_PARAM_RE`






---

### `_EXPRESS_PARAM_RE` (`constant`)

```python
_EXPRESS_PARAM_RE
```

- **Visibilité** : `protected`

- **Source** : `docagent/extractors/api/base.py#L12-L12`

Symbole `_EXPRESS_PARAM_RE` (constant).


> Signature : `_EXPRESS_PARAM_RE`






---

### `_OPENAPI_PARAM_RE` (`constant`)

```python
_OPENAPI_PARAM_RE
```

- **Visibilité** : `protected`

- **Source** : `docagent/extractors/api/base.py#L13-L13`

Symbole `_OPENAPI_PARAM_RE` (constant).


> Signature : `_OPENAPI_PARAM_RE`






---

### `normalize_route_path` (`function`)

```python
def normalize_route_path(prefix: str, route: str) -> str
```

- **Visibilité** : `public`
- **Retour** : `str`
- **Source** : `docagent/extractors/api/base.py#L16-L34`

Combine prefix and route path into a clean OpenAPI-style path with `{param}` placeholders.


> Signature : `def normalize_route_path(prefix: str, route: str) -> str`



| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `prefix` | `str` | ✅ | `—` | Paramètre `prefix` (str). |
| `route` | `str` | ✅ | `—` | Paramètre `route` (str). |





---

### `extract_path_param_names` (`function`)

```python
def extract_path_param_names(openapi_path: str) -> list[str]
```

- **Visibilité** : `public`
- **Retour** : `list[str]`
- **Source** : `docagent/extractors/api/base.py#L37-L39`

Extract ordered path parameter names from an OpenAPI path string.


> Signature : `def extract_path_param_names(openapi_path: str) -> list[str]`



| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `openapi_path` | `str` | ✅ | `—` | Paramètre `openapi_path` (str). |





---

### `BaseAPIExtractor` (`class`)

```python
class BaseAPIExtractor(ABC)
```

- **Visibilité** : `public`

- **Source** : `docagent/extractors/api/base.py#L42-L49`

Abstract base class for framework-specific HTTP endpoint extractors.


> Signature : `class BaseAPIExtractor(ABC)`





#### `BaseAPIExtractor.framework` (`property`)

```python
framework: FrameworkKind
```

- **Retour** : `FrameworkKind`
Membre `BaseAPIExtractor.framework`.



#### `BaseAPIExtractor.extract` (`method`)

```python
def extract(module: ModuleIR, source: str) -> list[EndpointIR]
```

- **Retour** : `list[EndpointIR]`
Extract EndpointIR definitions from a module and its raw source.


| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `module` | `ModuleIR` | ✅ | `—` | Paramètre `module`. |
| `source` | `str` | ✅ | `—` | Paramètre `source`. |




---

