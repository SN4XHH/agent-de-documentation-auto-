"""Validation and promotion gate ensuring only improved LoRA adapters reach production."""

from __future__ import annotations

import json
import shutil
from datetime import UTC, datetime
from pathlib import Path
from typing import Any


def validate_run(
    summary: dict[str, Any],
    sample_generations: list[str],
    run_dir: Path,
    cfg: dict[str, Any],
    promote: bool = True,
) -> dict[str, Any]:
    """Verify `finetuned_eval_loss < base_eval_loss` and non-empty outputs before promoting."""
    base_loss = summary.get("base_eval_loss")
    ft_loss = summary.get("finetuned_eval_loss")
    loss_ok = isinstance(base_loss, (int, float)) and isinstance(ft_loss, (int, float)) and float(ft_loss) < float(base_loss)
    gen_ok = bool(sample_generations) and all(bool(s.strip()) for s in sample_generations)
    valid = bool(loss_ok and gen_ok)

    verdict: dict[str, Any] = {
        "run_id": summary.get("run_id"),
        "valid": valid,
        "promoted": False,
        "checks": {
            "validation_loss": {
                "ok": loss_ok,
                "base_eval_loss": base_loss,
                "finetuned_eval_loss": ft_loss,
            },
            "generation": {
                "ok": gen_ok,
                "samples_count": len(sample_generations),
                "samples": sample_generations,
            },
        },
        "validated_at": datetime.now(UTC).isoformat(),
    }

    finetuned_dir = Path(str(cfg["model"]["finetuned_dir"]))
    previous_dir = Path(str(cfg["model"]["previous_dir"]))

    if valid and promote:
        adapter_src = run_dir / "adapter"
        if adapter_src.is_dir():
            if finetuned_dir.exists():
                if previous_dir.exists():
                    shutil.rmtree(previous_dir)
                shutil.copytree(finetuned_dir, previous_dir)
                shutil.rmtree(finetuned_dir)
            shutil.copytree(adapter_src, finetuned_dir)
            model_card = {
                "base_model_id": cfg["model"]["base_model_id"],
                "run_id": summary.get("run_id"),
                "checkpoint_dir": str(run_dir),
                "base_eval_loss": base_loss,
                "finetuned_eval_loss": ft_loss,
                "train_samples": summary.get("train_samples"),
                "trainable_params": summary.get("trainable_params"),
                "total_params": summary.get("total_params"),
                "promoted_at": datetime.now(UTC).isoformat(),
            }
            (finetuned_dir / "model_card.json").write_text(
                json.dumps(model_card, indent=2, ensure_ascii=False), encoding="utf-8"
            )
            verdict["promoted"] = True

    (run_dir / "validation.json").write_text(json.dumps(verdict, indent=2, ensure_ascii=False), encoding="utf-8")
    return verdict
