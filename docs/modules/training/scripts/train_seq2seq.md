# training.scripts.train_seq2seq

> **Chemin** : `training/scripts/train_seq2seq.py` · **Langage** : `python` · **Couche** : `unknown` · **LOC** : 372

## Aperçu

Train DocAgent's own custom Seq2Seq Transformer from scratch (zero pre-trained LLM).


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
| `pathlib` | `from_import` | Path | external |
| `pyarrow.parquet` | `import` | pq | external |
| `random` | `import` | random | external |
| `time` | `import` | time | external |
| `torch` | `from_import` | nn | external |
| `torch` | `import` | torch | external |
| `torch.optim` | `from_import` | AdamW | external |
| `torch.utils.data` | `from_import` | DataLoader, Dataset | external |
| `training.scripts.config_loader` | `from_import` | load_training_config | external |
| `training.scripts.seq2seq_model` | `from_import` | CodeDocSeq2SeqTransformer, count_parameters | external |
| `training.scripts.seq2seq_tokenizer` | `from_import` | PAD_ID, decode_tokens, encode_source, encode_target, train_custom_bpe_tokenizer | external |
| `typing` | `from_import` | Any | external |





## Symboles



### `DEFAULT_SEQ2SEQ_CONFIG` (`constant`)

```python
DEFAULT_SEQ2SEQ_CONFIG
```

- **Visibilité** : `public`

- **Source** : `training/scripts/train_seq2seq.py#L31-L31`

Symbole `DEFAULT_SEQ2SEQ_CONFIG` (constant).


> Signature : `DEFAULT_SEQ2SEQ_CONFIG`






---

### `CodeSummaryDataset` (`class`)

```python
class CodeSummaryDataset(Dataset[tuple[list[int], list[int]]])
```

- **Visibilité** : `public`

- **Source** : `training/scripts/train_seq2seq.py#L34-L44`

In-memory tokenized `(code_ids, summary_ids)` dataset.


> Signature : `class CodeSummaryDataset(Dataset[tuple[list[int], list[int]]])`





#### `CodeSummaryDataset.__init__` (`method`)

```python
def __init__(pairs: list[tuple[list[int], list[int]]]) -> None
```

- **Retour** : `None`
Membre `CodeSummaryDataset.__init__`.


| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `pairs` | `list[tuple[list[int], list[int]]]` | ✅ | `—` | Paramètre `pairs`. |



#### `CodeSummaryDataset.__len__` (`method`)

```python
def __len__() -> int
```

- **Retour** : `int`
Membre `CodeSummaryDataset.__len__`.



#### `CodeSummaryDataset.__getitem__` (`method`)

```python
def __getitem__(idx: int) -> tuple[list[int], list[int]]
```

- **Retour** : `tuple[list[int], list[int]]`
Membre `CodeSummaryDataset.__getitem__`.


| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `idx` | `int` | ✅ | `—` | Paramètre `idx`. |




---

### `_collate_fn` (`function`)

```python
def _collate_fn(batch: list[tuple[list[int], list[int]]]) -> tuple[torch.Tensor, torch.Tensor, torch.Tensor]
```

- **Visibilité** : `protected`
- **Retour** : `tuple[torch.Tensor, torch.Tensor, torch.Tensor]`
- **Source** : `training/scripts/train_seq2seq.py#L47-L66`

Symbole `_collate_fn` (function).


> Signature : `def _collate_fn(batch: list[tuple[list[int], list[int]]]) -> tuple[torch.Tensor, torch.Tensor, torch.Tensor]`



| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `batch` | `list[tuple[list[int], list[int]]]` | ✅ | `—` | Paramètre `batch` (list[tuple[list[int], list[int]]]). |





---

### `_write_json` (`function`)

```python
def _write_json(path: Path, payload: dict[str, Any]) -> None
```

- **Visibilité** : `protected`
- **Retour** : `None`
- **Source** : `training/scripts/train_seq2seq.py#L69-L71`

Symbole `_write_json` (function).


> Signature : `def _write_json(path: Path, payload: dict[str, Any]) -> None`



| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `path` | `Path` | ✅ | `—` | Paramètre `path` (Path). |
| `payload` | `dict[str, Any]` | ✅ | `—` | Paramètre `payload` (dict[str, Any]). |





---

### `_evaluate_loss` (`function`)

```python
def _evaluate_loss(model: CodeDocSeq2SeqTransformer, loader: DataLoader[tuple[list[int], list[int]]], criterion: nn.Module, device: torch.device) -> float
```

- **Visibilité** : `protected`
- **Retour** : `float`
- **Source** : `training/scripts/train_seq2seq.py#L75-L93`

Symbole `_evaluate_loss` (function).


> Signature : `def _evaluate_loss(model: CodeDocSeq2SeqTransformer, loader: DataLoader[tuple[list[int], list[int]]], criterion: nn.Module, device: torch.device) -> float`



| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `model` | `CodeDocSeq2SeqTransformer` | ✅ | `—` | Paramètre `model` (CodeDocSeq2SeqTransformer). |
| `loader` | `DataLoader[tuple[list[int], list[int]]]` | ✅ | `—` | Paramètre `loader` (DataLoader[tuple[list[int], list[int]]]). |
| `criterion` | `nn.Module` | ✅ | `—` | Paramètre `criterion` (nn.Module). |
| `device` | `torch.device` | ✅ | `—` | Paramètre `device` (torch.device). |





---

### `run_seq2seq_training` (`function`)

```python
def run_seq2seq_training(config_path: Path | None = None, max_train_samples: int | None = None, max_val_samples: int | None = None, epochs: int | None = None) -> dict[str, Any]
```

- **Visibilité** : `public`
- **Retour** : `dict[str, Any]`
- **Source** : `training/scripts/train_seq2seq.py#L96-L359`

Train custom BPE tokenizer + Transformer Seq2Seq purely from random initialization.


> Signature : `def run_seq2seq_training(config_path: Path | None = None, max_train_samples: int | None = None, max_val_samples: int | None = None, epochs: int | None = None) -> dict[str, Any]`



| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `config_path` | `Path | None` | ❌ | `None` | Paramètre `config_path` (Path | None). |
| `max_train_samples` | `int | None` | ❌ | `None` | Paramètre `max_train_samples` (int | None). |
| `max_val_samples` | `int | None` | ❌ | `None` | Paramètre `max_val_samples` (int | None). |
| `epochs` | `int | None` | ❌ | `None` | Paramètre `epochs` (int | None). |





---

