# tests.test_extractors_openapi

> **Chemin** : `tests/test_extractors_openapi.py` · **Langage** : `python` · **Couche** : `unknown` · **LOC** : 202

## Aperçu

Unit tests for all 5 API framework extractors and OpenAPI 3.1 generation.


**Concepts clés** : layer:unknown · language:python



## Dépendances

| Cible | Type | Symboles | Portée |
|---|---|---|---|
| `__future__` | `from_import` | annotations | external |
| `docagent.analyzers.registry` | `from_import` | AnalyzerRegistry | external |
| `docagent.extractors.api.registry` | `from_import` | APIExtractorRegistry | external |
| `docagent.generators.openapi` | `from_import` | build_openapi_spec, generate_api_docs | external |
| `docagent.ir.models` | `from_import` | FrameworkKind, HttpMethod, Language, ProjectIR | external |
| `docagent.scanner.scanner` | `from_import` | ScannedFile, compute_sha256 | external |
| `pathlib` | `from_import` | Path | external |





## Symboles



### `_analyze_with_api` (`function`)

```python
def _analyze_with_api(tmp_path: Path, rel_path: str, code: str, lang: Language) -> tuple[ProjectIR, object]
```

- **Visibilité** : `protected`
- **Retour** : `tuple[ProjectIR, object]`
- **Source** : `tests/test_extractors_openapi.py#L14-L34`

Symbole `_analyze_with_api` (function).


> Signature : `def _analyze_with_api(tmp_path: Path, rel_path: str, code: str, lang: Language) -> tuple[ProjectIR, object]`



| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `tmp_path` | `Path` | ✅ | `—` | Paramètre `tmp_path` (Path). |
| `rel_path` | `str` | ✅ | `—` | Paramètre `rel_path` (str). |
| `code` | `str` | ✅ | `—` | Paramètre `code` (str). |
| `lang` | `Language` | ✅ | `—` | Paramètre `lang` (Language). |





---

### `test_fastapi_extractor_and_openapi_validation` (`function`)

```python
def test_fastapi_extractor_and_openapi_validation(tmp_path: Path) -> None
```

- **Visibilité** : `public`
- **Retour** : `None`
- **Source** : `tests/test_extractors_openapi.py#L37-L91`

FastAPIExtractor + build_openapi_spec produce a valid OpenAPI 3.1 spec.


> Signature : `def test_fastapi_extractor_and_openapi_validation(tmp_path: Path) -> None`



| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `tmp_path` | `Path` | ✅ | `—` | Paramètre `tmp_path` (Path). |





---

### `test_flask_extractor` (`function`)

```python
def test_flask_extractor(tmp_path: Path) -> None
```

- **Visibilité** : `public`
- **Retour** : `None`
- **Source** : `tests/test_extractors_openapi.py#L94-L111`

FlaskExtractor parses Blueprint prefixes, methods, path params, and abort codes.


> Signature : `def test_flask_extractor(tmp_path: Path) -> None`



| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `tmp_path` | `Path` | ✅ | `—` | Paramètre `tmp_path` (Path). |





---

### `test_express_extractor` (`function`)

```python
def test_express_extractor(tmp_path: Path) -> None
```

- **Visibilité** : `public`
- **Retour** : `None`
- **Source** : `tests/test_extractors_openapi.py#L114-L145`

ExpressExtractor detects Express routes, TS body schemas, query params, and errors.


> Signature : `def test_express_extractor(tmp_path: Path) -> None`



| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `tmp_path` | `Path` | ✅ | `—` | Paramètre `tmp_path` (Path). |





---

### `test_nestjs_extractor` (`function`)

```python
def test_nestjs_extractor(tmp_path: Path) -> None
```

- **Visibilité** : `public`
- **Retour** : `None`
- **Source** : `tests/test_extractors_openapi.py#L148-L170`

NestJSExtractor detects @Controller and @Get/@Post decorators.


> Signature : `def test_nestjs_extractor(tmp_path: Path) -> None`



| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `tmp_path` | `Path` | ✅ | `—` | Paramètre `tmp_path` (Path). |





---

### `test_spring_extractor` (`function`)

```python
def test_spring_extractor(tmp_path: Path) -> None
```

- **Visibilité** : `public`
- **Retour** : `None`
- **Source** : `tests/test_extractors_openapi.py#L173-L202`

SpringExtractor detects @RestController, @RequestMapping, and @GetMapping/@PostMapping.


> Signature : `def test_spring_extractor(tmp_path: Path) -> None`



| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `tmp_path` | `Path` | ✅ | `—` | Paramètre `tmp_path` (Path). |





---

