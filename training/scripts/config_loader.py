"""YAML configuration loader for the DocAgent LoRA training pipeline."""

from __future__ import annotations

from pathlib import Path
from typing import Any

import yaml

DEFAULT_TRAINING_CONFIG_PATH = Path("training/config.yaml")


def load_training_config(config_path: Path | None = None) -> dict[str, Any]:
    """Load `training/config.yaml` and return validated settings dictionary."""
    target = config_path or DEFAULT_TRAINING_CONFIG_PATH
    if not target.is_file():
        raise FileNotFoundError(f"Training config not found: {target}")
    raw = yaml.safe_load(target.read_text(encoding="utf-8"))
    if not isinstance(raw, dict):
        raise ValueError(f"Invalid YAML object in {target}")
    return {str(k): v for k, v in raw.items()}
