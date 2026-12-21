# tests.test_training_lora

> **Chemin** : `tests/test_training_lora.py` · **Langage** : `python` · **Couche** : `unknown` · **LOC** : 153

## Aperçu

Unit tests for LoRA dataset preprocessing, `-100` masking, promotion gate, and provider.


**Concepts clés** : layer:unknown · language:python



## Dépendances

| Cible | Type | Symboles | Portée |
|---|---|---|---|
| `__future__` | `from_import` | annotations | external |
| `backend.db.models` | `from_import` | Base | external |
| `backend.db.session` | `from_import` | configure_database | external |
| `backend.main` | `from_import` | app | external |
| `docagent.llm.providers` | `from_import` | FinetunedHFProvider, create_provider | external |
| `fastapi.testclient` | `from_import` | TestClient | external |
| `pathlib` | `from_import` | Path | external |
| `training.scripts.config_loader` | `from_import` | load_training_config | external |
| `training.scripts.preprocess` | `from_import` | clean_summary, preprocess_rows, strip_docstring | external |
| `training.scripts.summarizer` | `from_import` | clean_generation, encode_example | external |
| `training.scripts.validate` | `from_import` | validate_run | external |
| `typing` | `from_import` | Any | external |





## Symboles



### `_FakeTokenizer` (`class`)

```python
class _FakeTokenizer
```

- **Visibilité** : `protected`

- **Source** : `tests/test_training_lora.py#L20-L32`

Symbole `_FakeTokenizer` (class).


> Signature : `class _FakeTokenizer`





#### `_FakeTokenizer.encode` (`method`)

```python
def encode(text: str, add_special_tokens: bool = False) -> list[int]
```

- **Retour** : `list[int]`
Membre `_FakeTokenizer.encode`.


| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `text` | `str` | ✅ | `—` | Paramètre `text`. |
| `add_special_tokens` | `bool` | ❌ | `False` | Paramètre `add_special_tokens`. |



#### `_FakeTokenizer.decode` (`method`)

```python
def decode(ids: list[int], skip_special_tokens: bool = True) -> str
```

- **Retour** : `str`
Membre `_FakeTokenizer.decode`.


| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `ids` | `list[int]` | ✅ | `—` | Paramètre `ids`. |
| `skip_special_tokens` | `bool` | ❌ | `True` | Paramètre `skip_special_tokens`. |



#### `_FakeTokenizer.__call__` (`method`)

```python
def __call__(text: str, add_special_tokens: bool = False) -> dict[str, list[int]]
```

- **Retour** : `dict[str, list[int]]`
Membre `_FakeTokenizer.__call__`.


| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `text` | `str` | ✅ | `—` | Paramètre `text`. |
| `add_special_tokens` | `bool` | ❌ | `False` | Paramètre `add_special_tokens`. |




---

### `test_strip_docstring_ast_and_python2_fallback` (`function`)

```python
def test_strip_docstring_ast_and_python2_fallback() -> None
```

- **Visibilité** : `public`
- **Retour** : `None`
- **Source** : `tests/test_training_lora.py#L35-L49`

strip_docstring removes AST docstrings and handles Python 2 syntax without AST crash.


> Signature : `def test_strip_docstring_ast_and_python2_fallback() -> None`






---

### `test_preprocess_rows_deduplicates_leak_free` (`function`)

```python
def test_preprocess_rows_deduplicates_leak_free() -> None
```

- **Visibilité** : `public`
- **Retour** : `None`
- **Source** : `tests/test_training_lora.py#L52-L92`

Duplicate functions appearing in test and train are kept in test only (no leakage).


> Signature : `def test_preprocess_rows_deduplicates_leak_free() -> None`






---

### `test_encode_example_masks_prompt_with_minus_100` (`function`)

```python
def test_encode_example_masks_prompt_with_minus_100() -> None
```

- **Visibilité** : `public`
- **Retour** : `None`
- **Source** : `tests/test_training_lora.py#L95-L102`

Prompt tokens are masked with -100 while target tokens + EOS remain active.


> Signature : `def test_encode_example_masks_prompt_with_minus_100() -> None`






---

### `test_validation_gate_promotes_only_when_loss_improves` (`function`)

```python
def test_validation_gate_promotes_only_when_loss_improves(tmp_path: Path) -> None
```

- **Visibilité** : `public`
- **Retour** : `None`
- **Source** : `tests/test_training_lora.py#L105-L137`

validate_run rejects promotion if eval loss does not improve and promotes when it does.


> Signature : `def test_validation_gate_promotes_only_when_loss_improves(tmp_path: Path) -> None`



| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `tmp_path` | `Path` | ✅ | `—` | Paramètre `tmp_path` (Path). |





---

### `test_finetuned_provider_factory_and_training_overview_route` (`function`)

```python
def test_finetuned_provider_factory_and_training_overview_route(tmp_path: Path) -> None
```

- **Visibilité** : `public`
- **Retour** : `None`
- **Source** : `tests/test_training_lora.py#L140-L153`

create_provider('finetuned') instantiates FinetunedHFProvider and /training/overview works.


> Signature : `def test_finetuned_provider_factory_and_training_overview_route(tmp_path: Path) -> None`



| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `tmp_path` | `Path` | ✅ | `—` | Paramètre `tmp_path` (Path). |





---

