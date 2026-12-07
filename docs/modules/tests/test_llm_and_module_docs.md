# tests.test_llm_and_module_docs

> **Chemin** : `tests/test_llm_and_module_docs.py` · **Langage** : `python` · **Couche** : `unknown` · **LOC** : 82

## Aperçu

Unit tests for LLMProvider, retry on invalid JSON, cost estimation, and module docs.


**Concepts clés** : layer:unknown · language:python



## Dépendances

| Cible | Type | Symboles | Portée |
|---|---|---|---|
| `__future__` | `from_import` | annotations | external |
| `docagent.analyzers.registry` | `from_import` | AnalyzerRegistry | external |
| `docagent.generators.module_docs` | `from_import` | enrich_modules_with_llm, generate_module_docs | external |
| `docagent.ir.models` | `from_import` | Language, ProjectIR | external |
| `docagent.llm.base` | `from_import` | StructuredOutputError, batch_modules_by_tokens, estimate_project_cost | external |
| `docagent.llm.providers` | `from_import` | MockLLMProvider | external |
| `docagent.llm.schemas` | `from_import` | ModuleDocDraft | external |
| `docagent.scanner.scanner` | `from_import` | ScannedFile, compute_sha256 | external |
| `pathlib` | `from_import` | Path | external |
| `pytest` | `import` | pytest | external |





## Symboles



### `_sample_module` (`function`)

```python
def _sample_module(tmp_path: Path, name: str = 'calc.py') -> object
```

- **Visibilité** : `protected`
- **Retour** : `object`
- **Source** : `tests/test_llm_and_module_docs.py#L18-L34`

Symbole `_sample_module` (function).


> Signature : `def _sample_module(tmp_path: Path, name: str = 'calc.py') -> object`



| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `tmp_path` | `Path` | ✅ | `—` | Paramètre `tmp_path` (Path). |
| `name` | `str` | ❌ | `'calc.py'` | Paramètre `name` (str). |





---

### `test_mock_llm_provider_retry_on_invalid_json` (`function`)

```python
def test_mock_llm_provider_retry_on_invalid_json() -> None
```

- **Visibilité** : `public`
- **Retour** : `None`
- **Source** : `tests/test_llm_and_module_docs.py#L37-L49`

LLMProvider.generate_structured retries invalid JSON and validates Pydantic output.


> Signature : `def test_mock_llm_provider_retry_on_invalid_json() -> None`






---

### `test_mock_llm_provider_exhausts_retries` (`function`)

```python
def test_mock_llm_provider_exhausts_retries() -> None
```

- **Visibilité** : `public`
- **Retour** : `None`
- **Source** : `tests/test_llm_and_module_docs.py#L52-L56`

LLMProvider raises StructuredOutputError when retries are exhausted.


> Signature : `def test_mock_llm_provider_exhausts_retries() -> None`






---

### `test_module_docs_generation_and_cost_estimate` (`function`)

```python
def test_module_docs_generation_and_cost_estimate(tmp_path: Path) -> None
```

- **Visibilité** : `public`
- **Retour** : `None`
- **Source** : `tests/test_llm_and_module_docs.py#L59-L82`

Module docs generation produces deterministic Markdown grounded in IR.


> Signature : `def test_module_docs_generation_and_cost_estimate(tmp_path: Path) -> None`



| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `tmp_path` | `Path` | ✅ | `—` | Paramètre `tmp_path` (Path). |





---

