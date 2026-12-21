# docagent.llm.local_hf

> **Chemin** : `docagent/llm/local_hf.py` · **Langage** : `python` · **Couche** : `unknown` · **LOC** : 105

## Aperçu

Singleton local HuggingFace + LoRA adapter inference helper for DocAgent.


**Concepts clés** : layer:unknown · language:python



## Dépendances

| Cible | Type | Symboles | Portée |
|---|---|---|---|
| `__future__` | `from_import` | annotations | external |
| `pathlib` | `from_import` | Path | external |
| `threading` | `import` | threading | external |
| `training.scripts.config_loader` | `from_import` | load_training_config | external |
| `training.scripts.preprocess` | `from_import` | strip_docstring | external |
| `training.scripts.summarizer` | `from_import` | build_prompt, clean_generation | external |
| `typing` | `from_import` | Any | external |





## Symboles



### `_DEFAULT_ADAPTER_DIR` (`constant`)

```python
_DEFAULT_ADAPTER_DIR
```

- **Visibilité** : `protected`

- **Source** : `docagent/llm/local_hf.py#L13-L13`

Symbole `_DEFAULT_ADAPTER_DIR` (constant).


> Signature : `_DEFAULT_ADAPTER_DIR`






---

### `LocalFinetunedService` (`class`)

```python
class LocalFinetunedService
```

- **Visibilité** : `public`

- **Source** : `docagent/llm/local_hf.py#L16-L102`

Thread-safe lazy loader and inference runner for the promoted LoRA adapter.


> Signature : `class LocalFinetunedService`





#### `LocalFinetunedService.__init__` (`method`)

```python
def __init__(adapter_dir: Path = _DEFAULT_ADAPTER_DIR) -> None
```

- **Retour** : `None`
Membre `LocalFinetunedService.__init__`.


| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `adapter_dir` | `Path` | ❌ | `_DEFAULT_ADAPTER_DIR` | Paramètre `adapter_dir`. |



#### `LocalFinetunedService.is_available` (`method`)

```python
def is_available(adapter_dir: Path = _DEFAULT_ADAPTER_DIR) -> bool
```

- **Retour** : `bool`
Return True when the promoted LoRA adapter and ML runtime libraries are present.


| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `adapter_dir` | `Path` | ❌ | `_DEFAULT_ADAPTER_DIR` | Paramètre `adapter_dir`. |



#### `LocalFinetunedService._ensure_loaded` (`method`)

```python
def _ensure_loaded() -> None
```

- **Retour** : `None`
Membre `LocalFinetunedService._ensure_loaded`.



#### `LocalFinetunedService.describe_code` (`method`)

```python
def describe_code(code: str, kind: str = 'function') -> str
```

- **Retour** : `str`
Generate a concise one-sentence description using the promoted LoRA model.


| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `code` | `str` | ✅ | `—` | Paramètre `code`. |
| `kind` | `str` | ❌ | `'function'` | Paramètre `kind`. |




---

