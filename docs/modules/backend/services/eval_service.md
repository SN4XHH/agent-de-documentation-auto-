# backend.services.eval_service

> **Chemin** : `backend/services/eval_service.py` · **Langage** : `python` · **Couche** : `service` · **LOC** : 150

## Aperçu

Evaluation service computing endpoint precision/recall, drift accuracy, and ROUGE-L.


**Concepts clés** : layer:service · language:python



## Dépendances

| Cible | Type | Symboles | Portée |
|---|---|---|---|
| `__future__` | `from_import` | annotations | external |
| `docagent.config` | `from_import` | DocAgentConfig | external |
| `docagent.drift.detector` | `from_import` | DriftDetector | external |
| `docagent.generators.module_docs` | `from_import` | enrich_modules_with_llm | external |
| `docagent.llm.providers` | `from_import` | create_provider | external |
| `docagent.pipeline` | `from_import` | build_project_ir | external |
| `json` | `import` | json | external |
| `pathlib` | `from_import` | Path | external |
| `re` | `import` | re | external |
| `typing` | `from_import` | Any | external |





## Symboles



### `_tokenize` (`function`)

```python
def _tokenize(text: str) -> list[str]
```

- **Visibilité** : `protected`
- **Retour** : `list[str]`
- **Source** : `backend/services/eval_service.py#L17-L19`

Lowercase alphanumeric tokenization for ROUGE-L computation.


> Signature : `def _tokenize(text: str) -> list[str]`



| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `text` | `str` | ✅ | `—` | Paramètre `text` (str). |





---

### `compute_rouge_l` (`function`)

```python
def compute_rouge_l(candidate: str, reference: str) -> float
```

- **Visibilité** : `public`
- **Retour** : `float`
- **Source** : `backend/services/eval_service.py#L22-L46`

Compute ROUGE-L F1 score between candidate and reference text via LCS.


> Signature : `def compute_rouge_l(candidate: str, reference: str) -> float`



| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `candidate` | `str` | ✅ | `—` | Paramètre `candidate` (str). |
| `reference` | `str` | ✅ | `—` | Paramètre `reference` (str). |





---

### `run_benchmark_evaluation` (`function`)

```python
def run_benchmark_evaluation(datasets_dir: Path, provider_name: str = 'mock', model: str | None = None, lang: str = 'en') -> dict[str, Any]
```

- **Visibilité** : `public`
- **Retour** : `dict[str, Any]`
- **Source** : `backend/services/eval_service.py#L49-L150`

Evaluate DocAgent across all benchmark dataset projects in `datasets_dir`.


> Signature : `def run_benchmark_evaluation(datasets_dir: Path, provider_name: str = 'mock', model: str | None = None, lang: str = 'en') -> dict[str, Any]`



| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `datasets_dir` | `Path` | ✅ | `—` | Paramètre `datasets_dir` (Path). |
| `provider_name` | `str` | ❌ | `'mock'` | Paramètre `provider_name` (str). |
| `model` | `str | None` | ❌ | `None` | Paramètre `model` (str | None). |
| `lang` | `str` | ❌ | `'en'` | Paramètre `lang` (str). |





---

