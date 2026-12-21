# training.scripts.validate

> **Chemin** : `training/scripts/validate.py` · **Langage** : `python` · **Couche** : `unknown` · **LOC** : 74

## Aperçu

Validation and promotion gate ensuring only improved LoRA adapters reach production.


**Concepts clés** : layer:unknown · language:python



## Dépendances

| Cible | Type | Symboles | Portée |
|---|---|---|---|
| `__future__` | `from_import` | annotations | external |
| `datetime` | `from_import` | UTC, datetime | external |
| `json` | `import` | json | external |
| `pathlib` | `from_import` | Path | external |
| `shutil` | `import` | shutil | external |
| `typing` | `from_import` | Any | external |





## Symboles



### `validate_run` (`function`)

```python
def validate_run(summary: dict[str, Any], sample_generations: list[str], run_dir: Path, cfg: dict[str, Any], promote: bool = True) -> dict[str, Any]
```

- **Visibilité** : `public`
- **Retour** : `dict[str, Any]`
- **Source** : `training/scripts/validate.py#L12-L74`

Verify `finetuned_eval_loss < base_eval_loss` and non-empty outputs before promoting.


> Signature : `def validate_run(summary: dict[str, Any], sample_generations: list[str], run_dir: Path, cfg: dict[str, Any], promote: bool = True) -> dict[str, Any]`



| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `summary` | `dict[str, Any]` | ✅ | `—` | Paramètre `summary` (dict[str, Any]). |
| `sample_generations` | `list[str]` | ✅ | `—` | Paramètre `sample_generations` (list[str]). |
| `run_dir` | `Path` | ✅ | `—` | Paramètre `run_dir` (Path). |
| `cfg` | `dict[str, Any]` | ✅ | `—` | Paramètre `cfg` (dict[str, Any]). |
| `promote` | `bool` | ❌ | `True` | Paramètre `promote` (bool). |





---

