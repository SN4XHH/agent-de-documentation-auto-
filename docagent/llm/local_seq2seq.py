"""Singleton loader and inference helper for DocAgent's from-scratch Seq2Seq Transformer."""

from __future__ import annotations

import threading
from pathlib import Path
from typing import Any

from training.scripts.preprocess import strip_docstring

_DEFAULT_MODEL_DIR = Path("models/seq2seq")


class LocalSeq2SeqService:
    """Thread-safe lazy inference service for the custom from-scratch Seq2Seq model."""

    def __init__(self, model_dir: Path = _DEFAULT_MODEL_DIR) -> None:
        self.model_dir = model_dir
        self._lock = threading.Lock()
        self._model: Any = None
        self._tokenizer: Any = None
        self._max_src_len = 128
        self._device: Any = None

    @staticmethod
    def is_available(model_dir: Path = _DEFAULT_MODEL_DIR) -> bool:
        """Return True when the custom Seq2Seq checkpoint, tokenizer, and runtime exist."""
        ckpt = model_dir / "seq2seq_model.pt"
        tok = model_dir / "tokenizer.json"
        if not ckpt.is_file() or not tok.is_file():
            return False
        try:
            import tokenizers  # noqa: F401
            import torch  # noqa: F401

            return True
        except ImportError:
            return False

    def _ensure_loaded(self) -> None:
        if self._model is not None and self._tokenizer is not None:
            return
        with self._lock:
            if self._model is not None:
                return
            ckpt_path = self.model_dir / "seq2seq_model.pt"
            tok_path = self.model_dir / "tokenizer.json"
            if not ckpt_path.is_file() or not tok_path.is_file():
                raise RuntimeError(
                    f"Custom Seq2Seq model not found in {self.model_dir}. "
                    "Run `python -m training.scripts.train_seq2seq` first."
                )
            import torch

            from training.scripts.seq2seq_model import CodeDocSeq2SeqTransformer
            from training.scripts.seq2seq_tokenizer import load_custom_tokenizer

            device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
            ckpt = torch.load(ckpt_path, map_location=device, weights_only=True)
            model = CodeDocSeq2SeqTransformer(**ckpt["model_config"]).to(device)
            model.load_state_dict(ckpt["state_dict"])
            model.eval()

            self._tokenizer = load_custom_tokenizer(tok_path)
            self._max_src_len = int(ckpt.get("max_src_len", 128))
            self._device = device
            self._model = model

    def describe_code(self, code: str, max_new_tokens: int = 30) -> str:
        """Generate a concise English summary sentence from raw Python source code."""
        self._ensure_loaded()
        import torch

        from training.scripts.seq2seq_tokenizer import decode_tokens, encode_source

        cleaned, ok, _ = strip_docstring(code)
        snippet = cleaned if ok and cleaned.strip() else code
        src_ids = encode_source(self._tokenizer, snippet, self._max_src_len)
        src_tensor = torch.tensor([src_ids], dtype=torch.long, device=self._device)
        gen_ids: list[int] = self._model.generate_greedy(
            src_tensor,
            max_new_tokens=max_new_tokens,
            repetition_penalty=1.15,
            no_repeat_ngram_size=2,
        )[0].tolist()
        return decode_tokens(self._tokenizer, gen_ids)


local_seq2seq_service = LocalSeq2SeqService()
