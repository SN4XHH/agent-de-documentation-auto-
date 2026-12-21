# training.scripts.config_loader

> **Chemin** : `training/scripts/config_loader.py` · **Langage** : `python` · **Couche** : `util` · **LOC** : 21

## Aperçu

YAML configuration loader for the DocAgent LoRA training pipeline.


**Concepts clés** : layer:util · language:python



## Dépendances

| Cible | Type | Symboles | Portée |
|---|---|---|---|
| `__future__` | `from_import` | annotations | external |
| `pathlib` | `from_import` | Path | external |
| `typing` | `from_import` | Any | external |
| `yaml` | `import` | yaml | external |





## Symboles



### `DEFAULT_TRAINING_CONFIG_PATH` (`constant`)

```python
DEFAULT_TRAINING_CONFIG_PATH
```

- **Visibilité** : `public`

- **Source** : `training/scripts/config_loader.py#L10-L10`

Symbole `DEFAULT_TRAINING_CONFIG_PATH` (constant).


> Signature : `DEFAULT_TRAINING_CONFIG_PATH`






---

### `load_training_config` (`function`)

```python
def load_training_config(config_path: Path | None = None) -> dict[str, Any]
```

- **Visibilité** : `public`
- **Retour** : `dict[str, Any]`
- **Source** : `training/scripts/config_loader.py#L13-L21`

Load `training/config.yaml` and return validated settings dictionary.


> Signature : `def load_training_config(config_path: Path | None = None) -> dict[str, Any]`



| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `config_path` | `Path | None` | ❌ | `None` | Paramètre `config_path` (Path | None). |





---

