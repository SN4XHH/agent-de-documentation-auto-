# docagent.extractors.api.nestjs_extractor

> **Chemin** : `docagent/extractors/api/nestjs_extractor.py` · **Langage** : `python` · **Couche** : `api` · **LOC** : 139

## Aperçu

NestJS controller endpoint extractor.


**Concepts clés** : layer:api · language:python



## Dépendances

| Cible | Type | Symboles | Portée |
|---|---|---|---|
| `__future__` | `from_import` | annotations | external |
| `docagent.extractors.api.base` | `from_import` | BaseAPIExtractor, extract_path_param_names, normalize_route_path | external |
| `docagent.ir.models` | `from_import` | EndpointIR, FrameworkKind, HttpMethod, Language, ModuleIR, ParameterIR, ParameterLocation, ResponseSpecIR, SymbolKind | external |
| `re` | `import` | re | external |




## Schémas & Modèles


### `NestJSExtractor` (`sqlalchemy`)


Extract NestJS `@Controller` and HTTP method decorator endpoints.






## Symboles



### `_NEST_METHOD_RE` (`constant`)

```python
_NEST_METHOD_RE
```

- **Visibilité** : `protected`

- **Source** : `docagent/extractors/api/nestjs_extractor.py#L24-L24`

Symbole `_NEST_METHOD_RE` (constant).


> Signature : `_NEST_METHOD_RE`






---

### `_NEST_CTRL_RE` (`constant`)

```python
_NEST_CTRL_RE
```

- **Visibilité** : `protected`

- **Source** : `docagent/extractors/api/nestjs_extractor.py#L25-L25`

Symbole `_NEST_CTRL_RE` (constant).


> Signature : `_NEST_CTRL_RE`






---

### `_NEST_HTTPCODE_RE` (`constant`)

```python
_NEST_HTTPCODE_RE
```

- **Visibilité** : `protected`

- **Source** : `docagent/extractors/api/nestjs_extractor.py#L26-L26`

Symbole `_NEST_HTTPCODE_RE` (constant).


> Signature : `_NEST_HTTPCODE_RE`






---

### `NestJSExtractor` (`class`)

```python
class NestJSExtractor(BaseAPIExtractor)
```

- **Visibilité** : `public`

- **Source** : `docagent/extractors/api/nestjs_extractor.py#L29-L139`

Extract NestJS `@Controller` and HTTP method decorator endpoints.


> Signature : `class NestJSExtractor(BaseAPIExtractor)`





#### `NestJSExtractor.extract` (`method`)

```python
def extract(module: ModuleIR, source: str) -> list[EndpointIR]
```

- **Retour** : `list[EndpointIR]`
Extract NestJS EndpointIRs from TypeScript SymbolIR classes and decorators.


| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `module` | `ModuleIR` | ✅ | `—` | Paramètre `module`. |
| `source` | `str` | ✅ | `—` | Paramètre `source`. |




---

