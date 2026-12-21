# training.scripts.summarizer

> **Chemin** : `training/scripts/summarizer.py` · **Langage** : `python` · **Couche** : `unknown` · **LOC** : 92

## Aperçu

Shared prompt formatting, `-100` label masking, and output cleaning for LoRA training/eval.


**Concepts clés** : layer:unknown · language:python



## Dépendances

| Cible | Type | Symboles | Portée |
|---|---|---|---|
| `__future__` | `from_import` | annotations | external |
| `re` | `import` | re | external |
| `typing` | `from_import` | Any | external |





## Symboles



### `_CODE_FENCE_RE` (`constant`)

```python
_CODE_FENCE_RE
```

- **Visibilité** : `protected`

- **Source** : `training/scripts/summarizer.py#L8-L8`

Symbole `_CODE_FENCE_RE` (constant).


> Signature : `_CODE_FENCE_RE`






---

### `format_chat_messages` (`function`)

```python
def format_chat_messages(code: str, cfg: dict[str, Any], instruction_override: str | None = None) -> list[dict[str, str]]
```

- **Visibilité** : `public`
- **Retour** : `list[dict[str, str]]`
- **Source** : `training/scripts/summarizer.py#L11-L23`

Build chat messages matching `training/config.yaml`.


> Signature : `def format_chat_messages(code: str, cfg: dict[str, Any], instruction_override: str | None = None) -> list[dict[str, str]]`



| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `code` | `str` | ✅ | `—` | Paramètre `code` (str). |
| `cfg` | `dict[str, Any]` | ✅ | `—` | Paramètre `cfg` (dict[str, Any]). |
| `instruction_override` | `str | None` | ❌ | `None` | Paramètre `instruction_override` (str | None). |





---

### `truncate_code_by_tokens` (`function`)

```python
def truncate_code_by_tokens(tokenizer: Any, code: str, max_code_tokens: int) -> str
```

- **Visibilité** : `public`
- **Retour** : `str`
- **Source** : `training/scripts/summarizer.py#L26-L32`

Deterministically truncate source code to `max_code_tokens` tokens.


> Signature : `def truncate_code_by_tokens(tokenizer: Any, code: str, max_code_tokens: int) -> str`



| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `tokenizer` | `Any` | ✅ | `—` | Paramètre `tokenizer` (Any). |
| `code` | `str` | ✅ | `—` | Paramètre `code` (str). |
| `max_code_tokens` | `int` | ✅ | `—` | Paramètre `max_code_tokens` (int). |





---

### `build_prompt` (`function`)

```python
def build_prompt(tokenizer: Any, code: str, cfg: dict[str, Any], instruction_override: str | None = None) -> str
```

- **Visibilité** : `public`
- **Retour** : `str`
- **Source** : `training/scripts/summarizer.py#L35-L53`

Format a truncated code snippet with the model's chat template.


> Signature : `def build_prompt(tokenizer: Any, code: str, cfg: dict[str, Any], instruction_override: str | None = None) -> str`



| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `tokenizer` | `Any` | ✅ | `—` | Paramètre `tokenizer` (Any). |
| `code` | `str` | ✅ | `—` | Paramètre `code` (str). |
| `cfg` | `dict[str, Any]` | ✅ | `—` | Paramètre `cfg` (dict[str, Any]). |
| `instruction_override` | `str | None` | ❌ | `None` | Paramètre `instruction_override` (str | None). |





---

### `encode_example` (`function`)

```python
def encode_example(tokenizer: Any, code: str, target: str, cfg: dict[str, Any]) -> dict[str, list[int]]
```

- **Visibilité** : `public`
- **Retour** : `dict[str, list[int]]`
- **Source** : `training/scripts/summarizer.py#L56-L78`

Encode prompt + target with `-100` masking on all prompt tokens.


> Signature : `def encode_example(tokenizer: Any, code: str, target: str, cfg: dict[str, Any]) -> dict[str, list[int]]`



| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `tokenizer` | `Any` | ✅ | `—` | Paramètre `tokenizer` (Any). |
| `code` | `str` | ✅ | `—` | Paramètre `code` (str). |
| `target` | `str` | ✅ | `—` | Paramètre `target` (str). |
| `cfg` | `dict[str, Any]` | ✅ | `—` | Paramètre `cfg` (dict[str, Any]). |





---

### `clean_generation` (`function`)

```python
def clean_generation(raw_text: str) -> str
```

- **Visibilité** : `public`
- **Retour** : `str`
- **Source** : `training/scripts/summarizer.py#L81-L92`

Clean raw model output into a single concise sentence.


> Signature : `def clean_generation(raw_text: str) -> str`



| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `raw_text` | `str` | ✅ | `—` | Paramètre `raw_text` (str). |





---

