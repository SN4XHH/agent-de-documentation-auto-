# training.scripts.train_lora

> **Chemin** : `training/scripts/train_lora.py` · **Langage** : `python` · **Couche** : `unknown` · **LOC** : 320

## Aperçu

Real LoRA fine-tuning script for Qwen2.5-Coder-0.5B-Instruct on CodeSearchNet-Python.


**Concepts clés** : layer:unknown · language:python



## Dépendances

| Cible | Type | Symboles | Portée |
|---|---|---|---|
| `__future__` | `from_import` | annotations | external |
| `argparse` | `import` | argparse | external |
| `csv` | `import` | csv | external |
| `datetime` | `from_import` | UTC, datetime | external |
| `json` | `import` | json | external |
| `math` | `import` | math | external |
| `os` | `import` | os | external |
| `pathlib` | `from_import` | Path | external |
| `peft` | `from_import` | LoraConfig, TaskType, get_peft_model | external |
| `pyarrow.parquet` | `import` | pq | external |
| `random` | `import` | random | external |
| `time` | `import` | time | external |
| `torch` | `import` | torch | external |
| `torch.optim` | `from_import` | AdamW | external |
| `training.scripts.config_loader` | `from_import` | load_training_config | external |
| `training.scripts.summarizer` | `from_import` | build_prompt, clean_generation, encode_example | external |
| `training.scripts.validate` | `from_import` | validate_run | external |
| `transformers` | `from_import` | AutoModelForCausalLM, AutoTokenizer, get_linear_schedule_with_warmup | external |
| `typing` | `from_import` | Any | external |





## Symboles



### `_write_status` (`function`)

```python
def _write_status(status_path: Path, payload: dict[str, Any]) -> None
```

- **Visibilité** : `protected`
- **Retour** : `None`
- **Source** : `training/scripts/train_lora.py#L29-L31`

Symbole `_write_status` (function).


> Signature : `def _write_status(status_path: Path, payload: dict[str, Any]) -> None`



| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `status_path` | `Path` | ✅ | `—` | Paramètre `status_path` (Path). |
| `payload` | `dict[str, Any]` | ✅ | `—` | Paramètre `payload` (dict[str, Any]). |





---

### `_compute_eval_loss` (`function`)

```python
def _compute_eval_loss(model: Any, encoded_val: list[dict[str, list[int]]], device: torch.device) -> float
```

- **Visibilité** : `protected`
- **Retour** : `float`
- **Source** : `training/scripts/train_lora.py#L34-L51`

Symbole `_compute_eval_loss` (function).


> Signature : `def _compute_eval_loss(model: Any, encoded_val: list[dict[str, list[int]]], device: torch.device) -> float`



| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `model` | `Any` | ✅ | `—` | Paramètre `model` (Any). |
| `encoded_val` | `list[dict[str, list[int]]]` | ✅ | `—` | Paramètre `encoded_val` (list[dict[str, list[int]]]). |
| `device` | `torch.device` | ✅ | `—` | Paramètre `device` (torch.device). |





---

### `run_training` (`function`)

```python
def run_training(config_path: Path | None = None, max_train_samples: int | None = None, max_eval_samples: int | None = None, epochs: int | None = None, promote: bool = True) -> dict[str, Any]
```

- **Visibilité** : `public`
- **Retour** : `dict[str, Any]`
- **Source** : `training/scripts/train_lora.py#L54-L305`

Train a LoRA adapter on processed CodeSearchNet-Python data and promote if improved.


> Signature : `def run_training(config_path: Path | None = None, max_train_samples: int | None = None, max_eval_samples: int | None = None, epochs: int | None = None, promote: bool = True) -> dict[str, Any]`



| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `config_path` | `Path | None` | ❌ | `None` | Paramètre `config_path` (Path | None). |
| `max_train_samples` | `int | None` | ❌ | `None` | Paramètre `max_train_samples` (int | None). |
| `max_eval_samples` | `int | None` | ❌ | `None` | Paramètre `max_eval_samples` (int | None). |
| `epochs` | `int | None` | ❌ | `None` | Paramètre `epochs` (int | None). |
| `promote` | `bool` | ❌ | `True` | Paramètre `promote` (bool). |





---

