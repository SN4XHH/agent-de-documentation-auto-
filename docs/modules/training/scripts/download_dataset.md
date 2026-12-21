# training.scripts.download_dataset

> **Chemin** : `training/scripts/download_dataset.py` · **Langage** : `python` · **Couche** : `unknown` · **LOC** : 111

## Aperçu

Download and verify CodeSearchNet-Python Parquet files into data/raw/ with caching.


**Concepts clés** : layer:unknown · language:python



## Dépendances

| Cible | Type | Symboles | Portée |
|---|---|---|---|
| `__future__` | `from_import` | annotations | external |
| `datetime` | `from_import` | UTC, datetime | external |
| `huggingface_hub` | `from_import` | snapshot_download | external |
| `json` | `import` | json | external |
| `os` | `import` | os | external |
| `pathlib` | `from_import` | Path | external |
| `pyarrow.parquet` | `import` | pq | external |
| `time` | `import` | time | external |
| `training.scripts.config_loader` | `from_import` | load_training_config | external |
| `typing` | `from_import` | Any | external |





## Symboles



### `REQUIRED_COLUMNS` (`constant`)

```python
REQUIRED_COLUMNS
```

- **Visibilité** : `public`

- **Source** : `training/scripts/download_dataset.py#L19-L19`

Symbole `REQUIRED_COLUMNS` (constant).


> Signature : `REQUIRED_COLUMNS`






---

### `_manifest_is_valid` (`function`)

```python
def _manifest_is_valid(manifest_path: Path, raw_dir: Path) -> bool
```

- **Visibilité** : `protected`
- **Retour** : `bool`
- **Source** : `training/scripts/download_dataset.py#L22-L36`

Symbole `_manifest_is_valid` (function).


> Signature : `def _manifest_is_valid(manifest_path: Path, raw_dir: Path) -> bool`



| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `manifest_path` | `Path` | ✅ | `—` | Paramètre `manifest_path` (Path). |
| `raw_dir` | `Path` | ✅ | `—` | Paramètre `raw_dir` (Path). |





---

### `download_dataset` (`function`)

```python
def download_dataset(config_path: Path | None = None, force: bool = False) -> dict[str, Any]
```

- **Visibilité** : `public`
- **Retour** : `dict[str, Any]`
- **Source** : `training/scripts/download_dataset.py#L39-L107`

Download Parquet files once and verify schema/row counts.


> Signature : `def download_dataset(config_path: Path | None = None, force: bool = False) -> dict[str, Any]`



| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `config_path` | `Path | None` | ❌ | `None` | Paramètre `config_path` (Path | None). |
| `force` | `bool` | ❌ | `False` | Paramètre `force` (bool). |





---

