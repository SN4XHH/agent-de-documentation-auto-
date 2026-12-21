# tests.test_seq2seq

> **Chemin** : `tests/test_seq2seq.py` · **Langage** : `python` · **Couche** : `unknown` · **LOC** : 118

## Aperçu

Unit and integration tests for DocAgent's from-scratch Seq2Seq Transformer.


**Concepts clés** : layer:unknown · language:python



## Dépendances

| Cible | Type | Symboles | Portée |
|---|---|---|---|
| `__future__` | `from_import` | annotations | external |
| `backend.main` | `from_import` | app | external |
| `docagent.llm.providers` | `from_import` | CustomSeq2SeqProvider, create_provider | external |
| `fastapi.testclient` | `from_import` | TestClient | external |
| `pathlib` | `from_import` | Path | external |
| `pytest` | `import` | pytest | external |
| `torch` | `import` | torch | external |
| `training.scripts.seq2seq_model` | `from_import` | CodeDocSeq2SeqTransformer, count_parameters | external |
| `training.scripts.seq2seq_tokenizer` | `from_import` | BOS_ID, EOS_ID, PAD_ID, decode_tokens, encode_source, encode_target, load_custom_tokenizer, train_custom_bpe_tokenizer | external |





## Symboles



### `test_custom_bpe_tokenizer_roundtrip` (`function`)

```python
def test_custom_bpe_tokenizer_roundtrip(tmp_path: Path) -> None
```

- **Visibilité** : `public`
- **Retour** : `None`
- **Source** : `tests/test_seq2seq.py#L26-L47`

Custom BPE tokenizer trains from scratch and round-trips code/summary tokens.


> Signature : `def test_custom_bpe_tokenizer_roundtrip(tmp_path: Path) -> None`



| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `tmp_path` | `Path` | ✅ | `—` | Paramètre `tmp_path` (Path). |





---

### `test_seq2seq_transformer_forward_and_greedy_decode` (`function`)

```python
def test_seq2seq_transformer_forward_and_greedy_decode() -> None
```

- **Visibilité** : `public`
- **Retour** : `None`
- **Source** : `tests/test_seq2seq.py#L50-L81`

From-scratch Transformer runs forward pass and greedy decoding without pre-trained weights.


> Signature : `def test_seq2seq_transformer_forward_and_greedy_decode() -> None`






---

### `test_create_provider_returns_custom_seq2seq` (`function`)

```python
def test_create_provider_returns_custom_seq2seq() -> None
```

- **Visibilité** : `public`
- **Retour** : `None`
- **Source** : `tests/test_seq2seq.py#L84-L89`

Provider factory exposes `seq2seq` mapped to CustomSeq2SeqProvider.


> Signature : `def test_create_provider_returns_custom_seq2seq() -> None`






---

### `test_backend_exposes_seq2seq_provider_and_training_fields` (`function`)

```python
def test_backend_exposes_seq2seq_provider_and_training_fields(monkeypatch: pytest.MonkeyPatch) -> None
```

- **Visibilité** : `public`
- **Retour** : `None`
- **Source** : `tests/test_seq2seq.py#L92-L107`

FastAPI `/providers` and `/training/overview` expose the from-scratch seq2seq status.


> Signature : `def test_backend_exposes_seq2seq_provider_and_training_fields(monkeypatch: pytest.MonkeyPatch) -> None`



| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `monkeypatch` | `pytest.MonkeyPatch` | ✅ | `—` | Paramètre `monkeypatch` (pytest.MonkeyPatch). |





---

### `test_normalize_route_path_handles_fastapi_path_converter` (`function`)

```python
def test_normalize_route_path_handles_fastapi_path_converter() -> None
```

- **Visibilité** : `public`
- **Retour** : `None`
- **Source** : `tests/test_seq2seq.py#L110-L118`

FastAPI `{doc_path:path}` must normalize cleanly to `{doc_path}` without nested braces.


> Signature : `def test_normalize_route_path_handles_fastapi_path_converter() -> None`






---

