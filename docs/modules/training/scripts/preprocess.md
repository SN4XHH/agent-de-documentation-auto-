# training.scripts.preprocess

> **Chemin** : `training/scripts/preprocess.py` · **Langage** : `python` · **Couche** : `unknown` · **LOC** : 271

## Aperçu

Preprocess CodeSearchNet-Python with AST docstring stripping and leak-free deduplication.


**Concepts clés** : layer:unknown · language:python



## Dépendances

| Cible | Type | Symboles | Portée |
|---|---|---|---|
| `__future__` | `from_import` | annotations | external |
| `ast` | `import` | ast | external |
| `datetime` | `from_import` | UTC, datetime | external |
| `hashlib` | `import` | hashlib | external |
| `json` | `import` | json | external |
| `pathlib` | `from_import` | Path | external |
| `pyarrow` | `import` | pa | external |
| `pyarrow.parquet` | `import` | pq | external |
| `re` | `import` | re | external |
| `textwrap` | `import` | textwrap | external |
| `time` | `import` | time | external |
| `training.scripts.config_loader` | `from_import` | load_training_config | external |
| `typing` | `from_import` | Any | external |





## Symboles



### `_PY2_DOCSTRING_RE` (`constant`)

```python
_PY2_DOCSTRING_RE
```

- **Visibilité** : `protected`

- **Source** : `training/scripts/preprocess.py#L20-L23`

Symbole `_PY2_DOCSTRING_RE` (constant).


> Signature : `_PY2_DOCSTRING_RE`






---

### `_PUNCT_SPACE_RE` (`constant`)

```python
_PUNCT_SPACE_RE
```

- **Visibilité** : `protected`

- **Source** : `training/scripts/preprocess.py#L24-L24`

Symbole `_PUNCT_SPACE_RE` (constant).


> Signature : `_PUNCT_SPACE_RE`






---

### `_DASH_SPACE_RE` (`constant`)

```python
_DASH_SPACE_RE
```

- **Visibilité** : `protected`

- **Source** : `training/scripts/preprocess.py#L25-L25`

Symbole `_DASH_SPACE_RE` (constant).


> Signature : `_DASH_SPACE_RE`






---

### `_FIRST_SENTENCE_RE` (`constant`)

```python
_FIRST_SENTENCE_RE
```

- **Visibilité** : `protected`

- **Source** : `training/scripts/preprocess.py#L26-L26`

Symbole `_FIRST_SENTENCE_RE` (constant).


> Signature : `_FIRST_SENTENCE_RE`






---

### `strip_docstring` (`function`)

```python
def strip_docstring(code: str, expected_docstring: str = '') -> tuple[str, bool, str]
```

- **Visibilité** : `public`
- **Retour** : `tuple[str, bool, str]`
- **Source** : `training/scripts/preprocess.py#L29-L73`

Remove leading docstring from Python code using `ast`, falling back to regex for Python 2.


> Signature : `def strip_docstring(code: str, expected_docstring: str = '') -> tuple[str, bool, str]`



| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `code` | `str` | ✅ | `—` | Paramètre `code` (str). |
| `expected_docstring` | `str` | ❌ | `''` | Paramètre `expected_docstring` (str). |





---

### `clean_summary` (`function`)

```python
def clean_summary(summary: str, docstring: str = '') -> str
```

- **Visibilité** : `public`
- **Retour** : `str`
- **Source** : `training/scripts/preprocess.py#L76-L92`

Normalize summary punctuation and casing; fall back to first sentence of docstring.


> Signature : `def clean_summary(summary: str, docstring: str = '') -> str`



| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `summary` | `str` | ✅ | `—` | Paramètre `summary` (str). |
| `docstring` | `str` | ❌ | `''` | Paramètre `docstring` (str). |





---

### `_is_likely_english` (`function`)

```python
def _is_likely_english(text: str) -> bool
```

- **Visibilité** : `protected`
- **Retour** : `bool`
- **Source** : `training/scripts/preprocess.py#L95-L99`

Symbole `_is_likely_english` (function).


> Signature : `def _is_likely_english(text: str) -> bool`



| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `text` | `str` | ✅ | `—` | Paramètre `text` (str). |





---

### `_code_dedup_hash` (`function`)

```python
def _code_dedup_hash(code: str) -> str
```

- **Visibilité** : `protected`
- **Retour** : `str`
- **Source** : `training/scripts/preprocess.py#L102-L105`

Symbole `_code_dedup_hash` (function).


> Signature : `def _code_dedup_hash(code: str) -> str`



| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `code` | `str` | ✅ | `—` | Paramètre `code` (str). |





---

### `preprocess_rows` (`function`)

```python
def preprocess_rows(rows: list[dict[str, Any]], max_code_chars: int = 3000, max_code_lines: int = 120, min_summary_words: int = 3, max_summary_words: int = 48) -> tuple[dict[str, list[dict[str, Any]]], dict[str, Any]]
```

- **Visibilité** : `public`
- **Retour** : `tuple[dict[str, list[dict[str, Any]]], dict[str, Any]]`
- **Source** : `training/scripts/preprocess.py#L108-L199`

Filter, strip docstrings, deduplicate leak-free (test -> validation -> train), and split.


> Signature : `def preprocess_rows(rows: list[dict[str, Any]], max_code_chars: int = 3000, max_code_lines: int = 120, min_summary_words: int = 3, max_summary_words: int = 48) -> tuple[dict[str, list[dict[str, Any]]], dict[str, Any]]`



| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `rows` | `list[dict[str, Any]]` | ✅ | `—` | Paramètre `rows` (list[dict[str, Any]]). |
| `max_code_chars` | `int` | ❌ | `3000` | Paramètre `max_code_chars` (int). |
| `max_code_lines` | `int` | ❌ | `120` | Paramètre `max_code_lines` (int). |
| `min_summary_words` | `int` | ❌ | `3` | Paramètre `min_summary_words` (int). |
| `max_summary_words` | `int` | ❌ | `48` | Paramètre `max_summary_words` (int). |





---

### `run_preprocess` (`function`)

```python
def run_preprocess(config_path: Path | None = None, force: bool = False) -> dict[str, Any]
```

- **Visibilité** : `public`
- **Retour** : `dict[str, Any]`
- **Source** : `training/scripts/preprocess.py#L202-L267`

Read raw Parquet files from data/raw/, preprocess, and save zstd Parquet splits.


> Signature : `def run_preprocess(config_path: Path | None = None, force: bool = False) -> dict[str, Any]`



| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `config_path` | `Path | None` | ❌ | `None` | Paramètre `config_path` (Path | None). |
| `force` | `bool` | ❌ | `False` | Paramètre `force` (bool). |





---

