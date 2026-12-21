"""Shared prompt formatting, `-100` label masking, and output cleaning for LoRA training/eval."""

from __future__ import annotations

import re
from typing import Any

_CODE_FENCE_RE = re.compile(r"```[a-zA-Z]*\s*([\s\S]*?)```")


def format_chat_messages(
    code: str,
    cfg: dict[str, Any],
    instruction_override: str | None = None,
) -> list[dict[str, str]]:
    """Build chat messages matching `training/config.yaml`."""
    prompt_cfg = cfg["prompt"]
    instruction = instruction_override or str(prompt_cfg["instruction"])
    user_text = f"{instruction}\n\n```python\n{code.strip()}\n```"
    return [
        {"role": "system", "content": str(prompt_cfg["system"])},
        {"role": "user", "content": user_text},
    ]


def truncate_code_by_tokens(tokenizer: Any, code: str, max_code_tokens: int) -> str:
    """Deterministically truncate source code to `max_code_tokens` tokens."""
    ids: list[int] = tokenizer.encode(code, add_special_tokens=False)
    if len(ids) <= max_code_tokens:
        return code
    truncated_ids = ids[:max_code_tokens]
    return str(tokenizer.decode(truncated_ids, skip_special_tokens=True))


def build_prompt(
    tokenizer: Any,
    code: str,
    cfg: dict[str, Any],
    instruction_override: str | None = None,
) -> str:
    """Format a truncated code snippet with the model's chat template."""
    max_code_tokens = int(cfg["model"]["max_code_tokens"])
    truncated = truncate_code_by_tokens(tokenizer, code, max_code_tokens)
    messages = format_chat_messages(truncated, cfg, instruction_override=instruction_override)
    if hasattr(tokenizer, "apply_chat_template"):
        return str(
            tokenizer.apply_chat_template(
                messages,
                tokenize=False,
                add_generation_prompt=True,
            )
        )
    return f"[system] {messages[0]['content']}\n[user] {messages[1]['content']}\n[assistant] "


def encode_example(
    tokenizer: Any,
    code: str,
    target: str,
    cfg: dict[str, Any],
) -> dict[str, list[int]]:
    """Encode prompt + target with `-100` masking on all prompt tokens."""
    max_target_tokens = int(cfg["model"]["max_target_tokens"])
    prompt_str = build_prompt(tokenizer, code, cfg)
    prompt_ids: list[int] = list(tokenizer(prompt_str, add_special_tokens=False)["input_ids"])
    target_ids: list[int] = list(tokenizer(target, add_special_tokens=False)["input_ids"])[:max_target_tokens]
    eos_id = getattr(tokenizer, "eos_token_id", None)
    if eos_id is not None:
        target_ids = [*target_ids, int(eos_id)]

    input_ids = prompt_ids + target_ids
    labels = [-100] * len(prompt_ids) + target_ids
    attention_mask = [1] * len(input_ids)
    return {
        "input_ids": input_ids,
        "attention_mask": attention_mask,
        "labels": labels,
    }


def clean_generation(raw_text: str) -> str:
    """Clean raw model output into a single concise sentence."""
    text = raw_text.strip()
    fence = _CODE_FENCE_RE.search(text)
    if fence:
        text = fence.group(1).strip()
    text = re.sub(r"\s+", " ", text).strip()
    if not text:
        return ""
    match = re.match(r"^(.+?[.!?])(?:\s|$)", text)
    sentence = match.group(1).strip() if match else text
    return sentence
