# training.scripts.seq2seq_model

> **Chemin** : `training/scripts/seq2seq_model.py` · **Langage** : `python` · **Couche** : `domain` · **LOC** : 204

## Aperçu

From-scratch Transformer Encoder-Decoder (Seq2Seq) for Python code summarization.


**Concepts clés** : layer:domain · language:python



## Dépendances

| Cible | Type | Symboles | Portée |
|---|---|---|---|
| `__future__` | `from_import` | annotations | external |
| `math` | `import` | math | external |
| `torch` | `from_import` | Tensor, nn | external |
| `torch` | `import` | torch | external |
| `training.scripts.seq2seq_tokenizer` | `from_import` | BOS_ID, EOS_ID, PAD_ID | external |




## Schémas & Modèles


### `PositionalEncoding` (`other`)


Standard sinusoidal positional encoding (no learnable pre-trained weights).



| Champ | Type | Requis | Défaut |
|---|---|---|---|
| `pe` | `Tensor` | ✅ | `—` |





## Symboles



### `PositionalEncoding` (`class`)

```python
class PositionalEncoding(nn.Module)
```

- **Visibilité** : `public`

- **Source** : `training/scripts/seq2seq_model.py#L13-L32`

Standard sinusoidal positional encoding (no learnable pre-trained weights).


> Signature : `class PositionalEncoding(nn.Module)`





#### `PositionalEncoding.pe` (`property`)

```python
pe: Tensor
```

- **Retour** : `Tensor`
Membre `PositionalEncoding.pe`.



#### `PositionalEncoding.__init__` (`method`)

```python
def __init__(d_model: int, dropout: float = 0.1, max_len: int = 512) -> None
```

- **Retour** : `None`
Membre `PositionalEncoding.__init__`.


| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `d_model` | `int` | ✅ | `—` | Paramètre `d_model`. |
| `dropout` | `float` | ❌ | `0.1` | Paramètre `dropout`. |
| `max_len` | `int` | ❌ | `512` | Paramètre `max_len`. |



#### `PositionalEncoding.forward` (`method`)

```python
def forward(x: Tensor) -> Tensor
```

- **Retour** : `Tensor`
Membre `PositionalEncoding.forward`.


| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `x` | `Tensor` | ✅ | `—` | Paramètre `x`. |




---

### `CodeDocSeq2SeqTransformer` (`class`)

```python
class CodeDocSeq2SeqTransformer(nn.Module)
```

- **Visibilité** : `public`

- **Source** : `training/scripts/seq2seq_model.py#L35-L199`

Compact Pre-LN Transformer Encoder-Decoder trained purely from random initialization.


> Signature : `class CodeDocSeq2SeqTransformer(nn.Module)`





#### `CodeDocSeq2SeqTransformer.__init__` (`method`)

```python
def __init__(vocab_size: int, d_model: int = 192, nhead: int = 6, num_encoder_layers: int = 3, num_decoder_layers: int = 3, dim_feedforward: int = 512, dropout: float = 0.1, max_len: int = 256, pad_id: int = PAD_ID) -> None
```

- **Retour** : `None`
Membre `CodeDocSeq2SeqTransformer.__init__`.


| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `vocab_size` | `int` | ✅ | `—` | Paramètre `vocab_size`. |
| `d_model` | `int` | ❌ | `192` | Paramètre `d_model`. |
| `nhead` | `int` | ❌ | `6` | Paramètre `nhead`. |
| `num_encoder_layers` | `int` | ❌ | `3` | Paramètre `num_encoder_layers`. |
| `num_decoder_layers` | `int` | ❌ | `3` | Paramètre `num_decoder_layers`. |
| `dim_feedforward` | `int` | ❌ | `512` | Paramètre `dim_feedforward`. |
| `dropout` | `float` | ❌ | `0.1` | Paramètre `dropout`. |
| `max_len` | `int` | ❌ | `256` | Paramètre `max_len`. |
| `pad_id` | `int` | ❌ | `PAD_ID` | Paramètre `pad_id`. |



#### `CodeDocSeq2SeqTransformer._init_weights` (`method`)

```python
def _init_weights() -> None
```

- **Retour** : `None`
Membre `CodeDocSeq2SeqTransformer._init_weights`.



#### `CodeDocSeq2SeqTransformer.encode` (`method`)

```python
def encode(src_ids: Tensor) -> tuple[Tensor, Tensor]
```

- **Retour** : `tuple[Tensor, Tensor]`
Membre `CodeDocSeq2SeqTransformer.encode`.


| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `src_ids` | `Tensor` | ✅ | `—` | Paramètre `src_ids`. |



#### `CodeDocSeq2SeqTransformer.decode` (`method`)

```python
def decode(tgt_ids: Tensor, memory: Tensor, src_pad_mask: Tensor) -> Tensor
```

- **Retour** : `Tensor`
Membre `CodeDocSeq2SeqTransformer.decode`.


| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `tgt_ids` | `Tensor` | ✅ | `—` | Paramètre `tgt_ids`. |
| `memory` | `Tensor` | ✅ | `—` | Paramètre `memory`. |
| `src_pad_mask` | `Tensor` | ✅ | `—` | Paramètre `src_pad_mask`. |



#### `CodeDocSeq2SeqTransformer.forward` (`method`)

```python
def forward(src_ids: Tensor, tgt_input_ids: Tensor) -> Tensor
```

- **Retour** : `Tensor`
Compute vocabulary logits `[batch, tgt_len, vocab_size]`.


| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `src_ids` | `Tensor` | ✅ | `—` | Paramètre `src_ids`. |
| `tgt_input_ids` | `Tensor` | ✅ | `—` | Paramètre `tgt_input_ids`. |



#### `CodeDocSeq2SeqTransformer.generate_greedy` (`method`)

```python
def generate_greedy(src_ids: Tensor, max_new_tokens: int = 30, bos_id: int = BOS_ID, eos_id: int = EOS_ID, repetition_penalty: float = 1.15, no_repeat_ngram_size: int = 2) -> Tensor
```

- **Retour** : `Tensor`
Generate target token sequences deterministically via greedy decoding.


| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `src_ids` | `Tensor` | ✅ | `—` | Paramètre `src_ids`. |
| `max_new_tokens` | `int` | ❌ | `30` | Paramètre `max_new_tokens`. |
| `bos_id` | `int` | ❌ | `BOS_ID` | Paramètre `bos_id`. |
| `eos_id` | `int` | ❌ | `EOS_ID` | Paramètre `eos_id`. |
| `repetition_penalty` | `float` | ❌ | `1.15` | Paramètre `repetition_penalty`. |
| `no_repeat_ngram_size` | `int` | ❌ | `2` | Paramètre `no_repeat_ngram_size`. |



#### `CodeDocSeq2SeqTransformer.get_architecture_config` (`method`)

```python
def get_architecture_config() -> dict[str, int | float]
```

- **Retour** : `dict[str, int | float]`
Return serializable hyperparameters needed to reload the model checkpoint.




---

### `count_parameters` (`function`)

```python
def count_parameters(model: nn.Module) -> int
```

- **Visibilité** : `public`
- **Retour** : `int`
- **Source** : `training/scripts/seq2seq_model.py#L202-L204`

Return total number of trainable parameters.


> Signature : `def count_parameters(model: nn.Module) -> int`



| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `model` | `nn.Module` | ✅ | `—` | Paramètre `model` (nn.Module). |





---

