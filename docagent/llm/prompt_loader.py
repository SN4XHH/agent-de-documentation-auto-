"""Loader for versioned Markdown prompts stored in `docagent/llm/prompts/`."""

from __future__ import annotations

from pathlib import Path

_PROMPTS_DIR = Path(__file__).resolve().parent / "prompts"


def load_prompt(name: str, version: str = "v1") -> str:
    """Load a versioned prompt markdown file by base name and version."""
    path = _PROMPTS_DIR / f"{name}_{version}.md"
    if not path.is_file():
        raise FileNotFoundError(f"Prompt file not found: {path}")
    return path.read_text(encoding="utf-8")
