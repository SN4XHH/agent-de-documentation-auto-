# training.scripts.seq2seq_tokenizer

> **Chemin** : `training/scripts/seq2seq_tokenizer.py` · **Langage** : `python` · **Couche** : `unknown` · **LOC** : 80

## Aperçu

Custom BPE tokenizer trained strictly from scratch on DocAgent's training corpus.


**Concepts clés** : layer:unknown · language:python



## Dépendances

| Cible | Type | Symboles | Portée |
|---|---|---|---|
| `__future__` | `from_import` | annotations | external |
| `collections.abc` | `from_import` | Iterable | external |
| `pathlib` | `from_import` | Path | external |
| `tokenizers` | `from_import` | Tokenizer, decoders, models, pre_tokenizers, trainers | external |





## Symboles



### `SPECIAL_TOKENS` (`constant`)

```python
SPECIAL_TOKENS
```

- **Visibilité** : `public`

- **Source** : `training/scripts/seq2seq_tokenizer.py#L10-L10`

Symbole `SPECIAL_TOKENS` (constant).


> Signature : `SPECIAL_TOKENS`






---

### `PAD_TOKEN` (`constant`)

```python
PAD_TOKEN
```

- **Visibilité** : `public`

- **Source** : `training/scripts/seq2seq_tokenizer.py#L11-L11`

Symbole `PAD_TOKEN` (constant).


> Signature : `PAD_TOKEN`






---

### `UNK_TOKEN` (`constant`)

```python
UNK_TOKEN
```

- **Visibilité** : `public`

- **Source** : `training/scripts/seq2seq_tokenizer.py#L12-L12`

Symbole `UNK_TOKEN` (constant).


> Signature : `UNK_TOKEN`






---

### `BOS_TOKEN` (`constant`)

```python
BOS_TOKEN
```

- **Visibilité** : `public`

- **Source** : `training/scripts/seq2seq_tokenizer.py#L13-L13`

Symbole `BOS_TOKEN` (constant).


> Signature : `BOS_TOKEN`






---

### `EOS_TOKEN` (`constant`)

```python
EOS_TOKEN
```

- **Visibilité** : `public`

- **Source** : `training/scripts/seq2seq_tokenizer.py#L14-L14`

Symbole `EOS_TOKEN` (constant).


> Signature : `EOS_TOKEN`






---

### `PAD_ID` (`constant`)

```python
PAD_ID
```

- **Visibilité** : `public`

- **Source** : `training/scripts/seq2seq_tokenizer.py#L15-L15`

Symbole `PAD_ID` (constant).


> Signature : `PAD_ID`






---

### `UNK_ID` (`constant`)

```python
UNK_ID
```

- **Visibilité** : `public`

- **Source** : `training/scripts/seq2seq_tokenizer.py#L16-L16`

Symbole `UNK_ID` (constant).


> Signature : `UNK_ID`






---

### `BOS_ID` (`constant`)

```python
BOS_ID
```

- **Visibilité** : `public`

- **Source** : `training/scripts/seq2seq_tokenizer.py#L17-L17`

Symbole `BOS_ID` (constant).


> Signature : `BOS_ID`






---

### `EOS_ID` (`constant`)

```python
EOS_ID
```

- **Visibilité** : `public`

- **Source** : `training/scripts/seq2seq_tokenizer.py#L18-L18`

Symbole `EOS_ID` (constant).


> Signature : `EOS_ID`






---

### `train_custom_bpe_tokenizer` (`function`)

```python
def train_custom_bpe_tokenizer(texts: Iterable[str], output_path: Path, vocab_size: int = 8000, min_frequency: int = 2) -> Tokenizer
```

- **Visibilité** : `public`
- **Retour** : `Tokenizer`
- **Source** : `training/scripts/seq2seq_tokenizer.py#L21-L42`

Train a byte-level BPE tokenizer from scratch on `texts` and save to `output_path`.


> Signature : `def train_custom_bpe_tokenizer(texts: Iterable[str], output_path: Path, vocab_size: int = 8000, min_frequency: int = 2) -> Tokenizer`



| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `texts` | `Iterable[str]` | ✅ | `—` | Paramètre `texts` (Iterable[str]). |
| `output_path` | `Path` | ✅ | `—` | Paramètre `output_path` (Path). |
| `vocab_size` | `int` | ❌ | `8000` | Paramètre `vocab_size` (int). |
| `min_frequency` | `int` | ❌ | `2` | Paramètre `min_frequency` (int). |





---

### `load_custom_tokenizer` (`function`)

```python
def load_custom_tokenizer(tokenizer_path: Path) -> Tokenizer
```

- **Visibilité** : `public`
- **Retour** : `Tokenizer`
- **Source** : `training/scripts/seq2seq_tokenizer.py#L45-L49`

Load a previously trained custom BPE tokenizer JSON file.


> Signature : `def load_custom_tokenizer(tokenizer_path: Path) -> Tokenizer`



| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `tokenizer_path` | `Path` | ✅ | `—` | Paramètre `tokenizer_path` (Path). |





---

### `encode_source` (`function`)

```python
def encode_source(tokenizer: Tokenizer, code: str, max_len: int) -> list[int]
```

- **Visibilité** : `public`
- **Retour** : `list[int]`
- **Source** : `training/scripts/seq2seq_tokenizer.py#L52-L56`

Encode Python source code into token IDs truncated to `max_len` including EOS.


> Signature : `def encode_source(tokenizer: Tokenizer, code: str, max_len: int) -> list[int]`



| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `tokenizer` | `Tokenizer` | ✅ | `—` | Paramètre `tokenizer` (Tokenizer). |
| `code` | `str` | ✅ | `—` | Paramètre `code` (str). |
| `max_len` | `int` | ✅ | `—` | Paramètre `max_len` (int). |





---

### `encode_target` (`function`)

```python
def encode_target(tokenizer: Tokenizer, summary: str, max_len: int) -> list[int]
```

- **Visibilité** : `public`
- **Retour** : `list[int]`
- **Source** : `training/scripts/seq2seq_tokenizer.py#L59-L62`

Encode target summary sentence as `[BOS, ..., EOS]` truncated to `max_len`.


> Signature : `def encode_target(tokenizer: Tokenizer, summary: str, max_len: int) -> list[int]`



| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `tokenizer` | `Tokenizer` | ✅ | `—` | Paramètre `tokenizer` (Tokenizer). |
| `summary` | `str` | ✅ | `—` | Paramètre `summary` (str). |
| `max_len` | `int` | ✅ | `—` | Paramètre `max_len` (int). |





---

### `decode_tokens` (`function`)

```python
def decode_tokens(tokenizer: Tokenizer, token_ids: list[int]) -> str
```

- **Visibilité** : `public`
- **Retour** : `str`
- **Source** : `training/scripts/seq2seq_tokenizer.py#L65-L80`

Decode generated token IDs into a clean English sentence.


> Signature : `def decode_tokens(tokenizer: Tokenizer, token_ids: list[int]) -> str`



| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `tokenizer` | `Tokenizer` | ✅ | `—` | Paramètre `tokenizer` (Tokenizer). |
| `token_ids` | `list[int]` | ✅ | `—` | Paramètre `token_ids` (list[int]). |





---

