"""Singleton local HuggingFace + LoRA adapter inference helper for DocAgent."""

from __future__ import annotations

import threading
from pathlib import Path
from typing import Any

from training.scripts.config_loader import load_training_config
from training.scripts.preprocess import strip_docstring
from training.scripts.summarizer import build_prompt, clean_generation

_DEFAULT_ADAPTER_DIR = Path("models/finetuned")


class LocalFinetunedService:
    """Thread-safe lazy loader and inference runner for the promoted LoRA adapter."""

    def __init__(self, adapter_dir: Path = _DEFAULT_ADAPTER_DIR) -> None:
        self.adapter_dir = adapter_dir
        self._lock = threading.Lock()
        self._model: Any = None
        self._tokenizer: Any = None
        self._cfg: dict[str, Any] | None = None
        self._device: Any = None

    @staticmethod
    def is_available(adapter_dir: Path = _DEFAULT_ADAPTER_DIR) -> bool:
        """Return True when the promoted LoRA adapter and ML runtime libraries are present."""
        if not (adapter_dir / "adapter_config.json").is_file():
            return False
        try:
            import peft  # noqa: F401
            import torch  # noqa: F401
            import transformers  # noqa: F401
            return True
        except ImportError:
            return False

    def _ensure_loaded(self) -> None:
        if self._model is not None and self._tokenizer is not None and self._cfg is not None:
            return
        with self._lock:
            if self._model is not None:
                return
            if not (self.adapter_dir / "adapter_config.json").is_file():
                raise RuntimeError(
                    f"Promoted LoRA adapter not found in {self.adapter_dir}. "
                    "Run `python -m training.scripts.train_lora` first."
                )
            import torch
            from peft import PeftModel
            from transformers import AutoModelForCausalLM, AutoTokenizer

            cfg = load_training_config()
            base_model_id = str(cfg["model"]["base_model_id"])
            device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
            dtype = (
                torch.bfloat16
                if (device.type == "cuda" and torch.cuda.is_bf16_supported())
                else (torch.float16 if device.type == "cuda" else torch.float32)
            )

            tokenizer = AutoTokenizer.from_pretrained(base_model_id)
            if tokenizer.pad_token is None:
                tokenizer.pad_token = tokenizer.eos_token

            base_model: Any = AutoModelForCausalLM.from_pretrained(base_model_id, torch_dtype=dtype)
            base_model = base_model.to(device)
            model: Any = PeftModel.from_pretrained(base_model, str(self.adapter_dir))
            model = model.to(device)
            model.eval()

            self._cfg = cfg
            self._device = device
            self._tokenizer = tokenizer
            self._model = model

    def describe_code(self, code: str, kind: str = "function") -> str:
        """Generate a concise one-sentence description using the promoted LoRA model."""
        self._ensure_loaded()
        assert self._cfg is not None
        import torch

        cleaned, ok, _ = strip_docstring(code)
        snippet = cleaned if ok and cleaned.strip() else code

        instruction: str | None = None
        if kind == "class":
            instruction = "Describe in one sentence the responsibility of the following Python class."
        elif kind == "module":
            instruction = "Describe in one sentence what the following Python module does."

        prompt = build_prompt(self._tokenizer, snippet, self._cfg, instruction_override=instruction)
        inputs = self._tokenizer(prompt, return_tensors="pt").to(self._device)
        pad_id = int(self._tokenizer.pad_token_id)
        max_new = int(self._cfg["evaluation"]["max_new_tokens"])

        with torch.no_grad():
            out = self._model.generate(**inputs, max_new_tokens=max_new, do_sample=False, pad_token_id=pad_id)
        gen_ids = out[0][inputs["input_ids"].shape[1] :]
        return clean_generation(self._tokenizer.decode(gen_ids, skip_special_tokens=True))


local_hf_service = LocalFinetunedService()
