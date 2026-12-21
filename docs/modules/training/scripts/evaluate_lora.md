# training.scripts.evaluate_lora

> **Chemin** : `training/scripts/evaluate_lora.py` · **Langage** : `python` · **Couche** : `unknown` · **LOC** : 216

## Aperçu

Controlled evaluation comparing Base vs LoRA Fine-Tuned model on unseen test functions.


**Concepts clés** : layer:unknown · language:python



## Dépendances

| Cible | Type | Symboles | Portée |
|---|---|---|---|
| `__future__` | `from_import` | annotations | external |
| `argparse` | `import` | argparse | external |
| `backend.services.eval_service` | `from_import` | compute_rouge_l | external |
| `collections` | `from_import` | Counter | external |
| `csv` | `import` | csv | external |
| `datetime` | `from_import` | UTC, datetime | external |
| `json` | `import` | json | external |
| `math` | `import` | math | external |
| `os` | `import` | os | external |
| `pathlib` | `from_import` | Path | external |
| `peft` | `from_import` | PeftModel | external |
| `pyarrow.parquet` | `import` | pq | external |
| `random` | `import` | random | external |
| `re` | `import` | re | external |
| `time` | `import` | time | external |
| `torch` | `import` | torch | external |
| `training.scripts.config_loader` | `from_import` | load_training_config | external |
| `training.scripts.summarizer` | `from_import` | build_prompt, clean_generation | external |
| `transformers` | `from_import` | AutoModelForCausalLM, AutoTokenizer | external |
| `typing` | `from_import` | Any | external |





## Symboles



### `_normalize_text` (`function`)

```python
def _normalize_text(text: str) -> str
```

- **Visibilité** : `protected`
- **Retour** : `str`
- **Source** : `training/scripts/evaluate_lora.py#L30-L31`

Symbole `_normalize_text` (function).


> Signature : `def _normalize_text(text: str) -> str`



| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `text` | `str` | ✅ | `—` | Paramètre `text` (str). |





---

### `compute_bleu4` (`function`)

```python
def compute_bleu4(candidate: str, reference: str) -> float
```

- **Visibilité** : `public`
- **Retour** : `float`
- **Source** : `training/scripts/evaluate_lora.py#L34-L52`

Compute smoothed sentence-level BLEU-4 score.


> Signature : `def compute_bleu4(candidate: str, reference: str) -> float`



| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `candidate` | `str` | ✅ | `—` | Paramètre `candidate` (str). |
| `reference` | `str` | ✅ | `—` | Paramètre `reference` (str). |





---

### `_generate_batch` (`function`)

```python
def _generate_batch(model: Any, tokenizer: Any, rows: list[dict[str, Any]], cfg: dict[str, Any], device: torch.device) -> tuple[list[str], float]
```

- **Visibilité** : `protected`
- **Retour** : `tuple[list[str], float]`
- **Source** : `training/scripts/evaluate_lora.py#L55-L75`

Symbole `_generate_batch` (function).


> Signature : `def _generate_batch(model: Any, tokenizer: Any, rows: list[dict[str, Any]], cfg: dict[str, Any], device: torch.device) -> tuple[list[str], float]`



| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `model` | `Any` | ✅ | `—` | Paramètre `model` (Any). |
| `tokenizer` | `Any` | ✅ | `—` | Paramètre `tokenizer` (Any). |
| `rows` | `list[dict[str, Any]]` | ✅ | `—` | Paramètre `rows` (list[dict[str, Any]]). |
| `cfg` | `dict[str, Any]` | ✅ | `—` | Paramètre `cfg` (dict[str, Any]). |
| `device` | `torch.device` | ✅ | `—` | Paramètre `device` (torch.device). |





---

### `run_lora_evaluation` (`function`)

```python
def run_lora_evaluation(config_path: Path | None = None, max_test_samples: int | None = None) -> dict[str, Any]
```

- **Visibilité** : `public`
- **Retour** : `dict[str, Any]`
- **Source** : `training/scripts/evaluate_lora.py#L78-L209`

Compare Base Qwen2.5-Coder-0.5B vs Fine-Tuned LoRA adapter on unseen test split.


> Signature : `def run_lora_evaluation(config_path: Path | None = None, max_test_samples: int | None = None) -> dict[str, Any]`



| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `config_path` | `Path | None` | ❌ | `None` | Paramètre `config_path` (Path | None). |
| `max_test_samples` | `int | None` | ❌ | `None` | Paramètre `max_test_samples` (int | None). |





---

