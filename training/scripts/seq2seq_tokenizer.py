"""Custom BPE tokenizer trained strictly from scratch on DocAgent's training corpus."""

from __future__ import annotations

from collections.abc import Iterable
from pathlib import Path

from tokenizers import Tokenizer, decoders, models, pre_tokenizers, trainers

SPECIAL_TOKENS = ["[PAD]", "[UNK]", "[BOS]", "[EOS]"]
PAD_TOKEN = "[PAD]"
UNK_TOKEN = "[UNK]"
BOS_TOKEN = "[BOS]"
EOS_TOKEN = "[EOS]"
PAD_ID = 0
UNK_ID = 1
BOS_ID = 2
EOS_ID = 3


def train_custom_bpe_tokenizer(
    texts: Iterable[str],
    output_path: Path,
    vocab_size: int = 8000,
    min_frequency: int = 2,
) -> Tokenizer:
    """Train a byte-level BPE tokenizer from scratch on `texts` and save to `output_path`."""
    tokenizer = Tokenizer(models.BPE(unk_token=UNK_TOKEN))
    tokenizer.pre_tokenizer = pre_tokenizers.ByteLevel(add_prefix_space=False)
    tokenizer.decoder = decoders.ByteLevel()

    trainer = trainers.BpeTrainer(
        vocab_size=vocab_size,
        min_frequency=min_frequency,
        special_tokens=SPECIAL_TOKENS,
        show_progress=False,
    )
    tokenizer.train_from_iterator(texts, trainer=trainer)

    output_path.parent.mkdir(parents=True, exist_ok=True)
    tokenizer.save(str(output_path))
    return tokenizer


def load_custom_tokenizer(tokenizer_path: Path) -> Tokenizer:
    """Load a previously trained custom BPE tokenizer JSON file."""
    if not tokenizer_path.is_file():
        raise FileNotFoundError(f"Custom tokenizer not found: {tokenizer_path}")
    return Tokenizer.from_file(str(tokenizer_path))


def encode_source(tokenizer: Tokenizer, code: str, max_len: int) -> list[int]:
    """Encode Python source code into token IDs truncated to `max_len` including EOS."""
    ids = list(tokenizer.encode(code).ids)[: max_len - 1]
    ids.append(EOS_ID)
    return ids


def encode_target(tokenizer: Tokenizer, summary: str, max_len: int) -> list[int]:
    """Encode target summary sentence as `[BOS, ..., EOS]` truncated to `max_len`."""
    ids = list(tokenizer.encode(summary).ids)[: max_len - 2]
    return [BOS_ID, *ids, EOS_ID]


def decode_tokens(tokenizer: Tokenizer, token_ids: list[int]) -> str:
    """Decode generated token IDs into a clean English sentence."""
    cleaned: list[int] = []
    for tid in token_ids:
        if tid in (PAD_ID, BOS_ID):
            continue
        if tid == EOS_ID:
            break
        cleaned.append(tid)
    text = str(tokenizer.decode(cleaned, skip_special_tokens=True)).strip()
    text = " ".join(text.split())
    if text and text[-1] not in ".!?":
        text += "."
    if text:
        text = text[0].upper() + text[1:]
    return text
