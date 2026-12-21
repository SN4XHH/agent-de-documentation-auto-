# docagent.llm.local_seq2seq

> **Chemin** : `docagent/llm/local_seq2seq.py` · **Langage** : `python` · **Couche** : `unknown` · **LOC** : 89

## Aperçu

Singleton loader and inference helper for DocAgent's from-scratch Seq2Seq Transformer.


**Concepts clés** : layer:unknown · language:python



## Dépendances

| Cible | Type | Symboles | Portée |
|---|---|---|---|
| `__future__` | `from_import` | annotations | external |
| `pathlib` | `from_import` | Path | external |
| `threading` | `import` | threading | external |
| `training.scripts.preprocess` | `from_import` | strip_docstring | external |
| `typing` | `from_import` | Any | external |





## Symboles



### `_DEFAULT_MODEL_DIR` (`constant`)

```python
_DEFAULT_MODEL_DIR
```

- **Visibilité** : `protected`

- **Source** : `docagent/llm/local_seq2seq.py#L11-L11`

Symbole `_DEFAULT_MODEL_DIR` (constant).


> Signature : `_DEFAULT_MODEL_DIR`






---

### `LocalSeq2SeqService` (`class`)

```python
class LocalSeq2SeqService
```

- **Visibilité** : `public`

- **Source** : `docagent/llm/local_seq2seq.py#L14-L86`

Thread-safe lazy inference service for the custom from-scratch Seq2Seq model.


> Signature : `class LocalSeq2SeqService`





#### `LocalSeq2SeqService.__init__` (`method`)

```python
def __init__(model_dir: Path = _DEFAULT_MODEL_DIR) -> None
```

- **Retour** : `None`
Membre `LocalSeq2SeqService.__init__`.


| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `model_dir` | `Path` | ❌ | `_DEFAULT_MODEL_DIR` | Paramètre `model_dir`. |



#### `LocalSeq2SeqService.is_available` (`method`)

```python
def is_available(model_dir: Path = _DEFAULT_MODEL_DIR) -> bool
```

- **Retour** : `bool`
Return True when the custom Seq2Seq checkpoint, tokenizer, and runtime exist.


| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `model_dir` | `Path` | ❌ | `_DEFAULT_MODEL_DIR` | Paramètre `model_dir`. |



#### `LocalSeq2SeqService._ensure_loaded` (`method`)

```python
def _ensure_loaded() -> None
```

- **Retour** : `None`
Membre `LocalSeq2SeqService._ensure_loaded`.



#### `LocalSeq2SeqService.describe_code` (`method`)

```python
def describe_code(code: str, max_new_tokens: int = 30) -> str
```

- **Retour** : `str`
Generate a concise English summary sentence from raw Python source code.


| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `code` | `str` | ✅ | `—` | Paramètre `code`. |
| `max_new_tokens` | `int` | ❌ | `30` | Paramètre `max_new_tokens`. |




---

