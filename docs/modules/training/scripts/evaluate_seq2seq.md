# training.scripts.evaluate_seq2seq

> **Chemin** : `training/scripts/evaluate_seq2seq.py` · **Langage** : `python` · **Couche** : `unknown` · **LOC** : 180

## Aperçu

Evaluate DocAgent's from-scratch Seq2Seq Transformer on unseen test functions.


**Concepts clés** : layer:unknown · language:python



## Dépendances

| Cible | Type | Symboles | Portée |
|---|---|---|---|
| `__future__` | `from_import` | annotations | external |
| `argparse` | `import` | argparse | external |
| `backend.services.eval_service` | `from_import` | compute_rouge_l | external |
| `csv` | `import` | csv | external |
| `datetime` | `from_import` | UTC, datetime | external |
| `json` | `import` | json | external |
| `pathlib` | `from_import` | Path | external |
| `pyarrow.parquet` | `import` | pq | external |
| `random` | `import` | random | external |
| `re` | `import` | re | external |
| `time` | `import` | time | external |
| `torch` | `import` | torch | external |
| `training.scripts.config_loader` | `from_import` | load_training_config | external |
| `training.scripts.evaluate_lora` | `from_import` | compute_bleu4 | external |
| `training.scripts.seq2seq_model` | `from_import` | CodeDocSeq2SeqTransformer | external |
| `training.scripts.seq2seq_tokenizer` | `from_import` | decode_tokens, encode_source, load_custom_tokenizer | external |
| `typing` | `from_import` | Any | external |





## Symboles



### `DEFAULT_SEQ2SEQ_CONFIG` (`constant`)

```python
DEFAULT_SEQ2SEQ_CONFIG
```

- **Visibilité** : `public`

- **Source** : `training/scripts/evaluate_seq2seq.py#L24-L24`

Symbole `DEFAULT_SEQ2SEQ_CONFIG` (constant).


> Signature : `DEFAULT_SEQ2SEQ_CONFIG`






---

### `_normalize` (`function`)

```python
def _normalize(text: str) -> str
```

- **Visibilité** : `protected`
- **Retour** : `str`
- **Source** : `training/scripts/evaluate_seq2seq.py#L27-L28`

Symbole `_normalize` (function).


> Signature : `def _normalize(text: str) -> str`



| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `text` | `str` | ✅ | `—` | Paramètre `text` (str). |





---

### `run_seq2seq_evaluation` (`function`)

```python
def run_seq2seq_evaluation(config_path: Path | None = None, max_test_samples: int | None = None) -> dict[str, Any]
```

- **Visibilité** : `public`
- **Retour** : `dict[str, Any]`
- **Source** : `training/scripts/evaluate_seq2seq.py#L31-L173`

Evaluate trained from-scratch Seq2Seq model vs random-init baseline on `test.parquet`.


> Signature : `def run_seq2seq_evaluation(config_path: Path | None = None, max_test_samples: int | None = None) -> dict[str, Any]`



| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `config_path` | `Path | None` | ❌ | `None` | Paramètre `config_path` (Path | None). |
| `max_test_samples` | `int | None` | ❌ | `None` | Paramètre `max_test_samples` (int | None). |





---

