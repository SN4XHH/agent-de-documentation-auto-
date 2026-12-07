# docagent.extractors.api.spring_extractor

> **Chemin** : `docagent/extractors/api/spring_extractor.py` · **Langage** : `python` · **Couche** : `api` · **LOC** : 155

## Aperçu

Spring Web / Spring Boot REST controller endpoint extractor.


**Concepts clés** : layer:api · language:python



## Dépendances

| Cible | Type | Symboles | Portée |
|---|---|---|---|
| `__future__` | `from_import` | annotations | external |
| `docagent.extractors.api.base` | `from_import` | BaseAPIExtractor, extract_path_param_names, normalize_route_path | external |
| `docagent.ir.models` | `from_import` | EndpointIR, FrameworkKind, HttpMethod, Language, ModuleIR, ParameterIR, ParameterLocation, ResponseSpecIR, SymbolKind | external |
| `re` | `import` | re | external |




## Schémas & Modèles


### `SpringExtractor` (`sqlalchemy`)


Extract Spring MVC / Spring Boot `@RestController` endpoints.






## Symboles



### `_MAPPING_RE` (`constant`)

```python
_MAPPING_RE
```

- **Visibilité** : `protected`

- **Source** : `docagent/extractors/api/spring_extractor.py#L24-L27`

Symbole `_MAPPING_RE` (constant).


> Signature : `_MAPPING_RE`






---

### `_STRING_LIT_RE` (`constant`)

```python
_STRING_LIT_RE
```

- **Visibilité** : `protected`

- **Source** : `docagent/extractors/api/spring_extractor.py#L28-L28`

Symbole `_STRING_LIT_RE` (constant).


> Signature : `_STRING_LIT_RE`






---

### `SpringExtractor` (`class`)

```python
class SpringExtractor(BaseAPIExtractor)
```

- **Visibilité** : `public`

- **Source** : `docagent/extractors/api/spring_extractor.py#L31-L155`

Extract Spring MVC / Spring Boot `@RestController` endpoints.


> Signature : `class SpringExtractor(BaseAPIExtractor)`





#### `SpringExtractor.extract` (`method`)

```python
def extract(module: ModuleIR, source: str) -> list[EndpointIR]
```

- **Retour** : `list[EndpointIR]`
Extract Spring EndpointIRs from Java SymbolIR classes.


| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `module` | `ModuleIR` | ✅ | `—` | Paramètre `module`. |
| `source` | `str` | ✅ | `—` | Paramètre `source`. |




---

