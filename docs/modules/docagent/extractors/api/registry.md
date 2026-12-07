# docagent.extractors.api.registry

> **Chemin** : `docagent/extractors/api/registry.py` · **Langage** : `python` · **Couche** : `api` · **LOC** : 35

## Aperçu

Registry orchestrating all framework-specific HTTP API extractors.


**Concepts clés** : layer:api · language:python



## Dépendances

| Cible | Type | Symboles | Portée |
|---|---|---|---|
| `__future__` | `from_import` | annotations | external |
| `docagent.extractors.api.base` | `from_import` | BaseAPIExtractor | external |
| `docagent.extractors.api.express_extractor` | `from_import` | ExpressExtractor | external |
| `docagent.extractors.api.fastapi_extractor` | `from_import` | FastAPIExtractor | external |
| `docagent.extractors.api.flask_extractor` | `from_import` | FlaskExtractor | external |
| `docagent.extractors.api.nestjs_extractor` | `from_import` | NestJSExtractor | external |
| `docagent.extractors.api.spring_extractor` | `from_import` | SpringExtractor | external |
| `docagent.ir.models` | `from_import` | EndpointIR, ModuleIR | external |





## Symboles



### `APIExtractorRegistry` (`class`)

```python
class APIExtractorRegistry
```

- **Visibilité** : `public`

- **Source** : `docagent/extractors/api/registry.py#L14-L35`

Runs all registered API framework extractors against analyzed modules.


> Signature : `class APIExtractorRegistry`





#### `APIExtractorRegistry.__init__` (`method`)

```python
def __init__(extractors: list[BaseAPIExtractor] | None = None) -> None
```

- **Retour** : `None`
Initialize the registry with FastAPI, Flask, Express, NestJS, and Spring extractors.


| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `extractors` | `list[BaseAPIExtractor] | None` | ❌ | `None` | Paramètre `extractors`. |



#### `APIExtractorRegistry.extract_for_module` (`method`)

```python
def extract_for_module(module: ModuleIR, source: str) -> list[EndpointIR]
```

- **Retour** : `list[EndpointIR]`
Extract and deduplicate EndpointIRs for a single module.


| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `module` | `ModuleIR` | ✅ | `—` | Paramètre `module`. |
| `source` | `str` | ✅ | `—` | Paramètre `source`. |




---

