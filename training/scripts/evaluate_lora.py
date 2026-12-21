"""Controlled evaluation comparing Base vs LoRA Fine-Tuned model on unseen test functions."""

from __future__ import annotations

import argparse
import csv
import json
import math
import os
import random
import re
import time
from collections import Counter
from datetime import UTC, datetime
from pathlib import Path
from typing import Any

os.environ.setdefault("HF_HUB_DISABLE_XET", "1")

import pyarrow.parquet as pq
import torch
from peft import PeftModel
from transformers import AutoModelForCausalLM, AutoTokenizer

from backend.services.eval_service import compute_rouge_l
from training.scripts.config_loader import load_training_config
from training.scripts.summarizer import build_prompt, clean_generation


def _normalize_text(text: str) -> str:
    return re.sub(r"[^a-z0-9\s]", "", text.lower()).strip()


def compute_bleu4(candidate: str, reference: str) -> float:
    """Compute smoothed sentence-level BLEU-4 score."""
    cand_toks = _normalize_text(candidate).split()
    ref_toks = _normalize_text(reference).split()
    if not cand_toks or not ref_toks:
        return 0.0

    precisions: list[float] = []
    for n in range(1, 5):
        cand_ngrams = Counter(tuple(cand_toks[i : i + n]) for i in range(max(0, len(cand_toks) - n + 1)))
        ref_ngrams = Counter(tuple(ref_toks[i : i + n]) for i in range(max(0, len(ref_toks) - n + 1)))
        overlap = sum(min(count, ref_ngrams[ng]) for ng, count in cand_ngrams.items())
        total = sum(cand_ngrams.values())
        # Add-1 smoothing
        precisions.append((overlap + 1.0) / (total + 1.0))

    bp = 1.0 if len(cand_toks) >= len(ref_toks) else math.exp(1.0 - len(ref_toks) / max(1, len(cand_toks)))
    score = bp * math.exp(sum(math.log(p) for p in precisions) / 4.0)
    return round(score, 4)


def _generate_batch(
    model: Any,
    tokenizer: Any,
    rows: list[dict[str, Any]],
    cfg: dict[str, Any],
    device: torch.device,
) -> tuple[list[str], float]:
    pad_id = int(tokenizer.pad_token_id)
    max_new = int(cfg["evaluation"]["max_new_tokens"])
    preds: list[str] = []
    t0 = time.perf_counter()
    model.eval()
    for row in rows:
        prompt = build_prompt(tokenizer, row["code"], cfg)
        inputs = tokenizer(prompt, return_tensors="pt").to(device)
        with torch.no_grad():
            out = model.generate(**inputs, max_new_tokens=max_new, do_sample=False, pad_token_id=pad_id)
        gen_ids = out[0][inputs["input_ids"].shape[1] :]
        preds.append(clean_generation(tokenizer.decode(gen_ids, skip_special_tokens=True)))
    elapsed_ms = ((time.perf_counter() - t0) * 1000.0) / max(1, len(rows))
    return preds, round(elapsed_ms, 1)


def run_lora_evaluation(
    config_path: Path | None = None,
    max_test_samples: int | None = None,
) -> dict[str, Any]:
    """Compare Base Qwen2.5-Coder-0.5B vs Fine-Tuned LoRA adapter on unseen test split."""
    cfg = load_training_config(config_path)
    ds_cfg = cfg["dataset"]
    m_cfg = cfg["model"]
    e_cfg = cfg["evaluation"]

    test_path = Path(str(ds_cfg["processed_dir"])) / "test.parquet"
    adapter_dir = Path(str(m_cfg["finetuned_dir"]))
    if not test_path.is_file():
        raise FileNotFoundError(f"Processed test split not found: {test_path}")
    if not adapter_dir.is_dir():
        raise FileNotFoundError(f"Promoted LoRA adapter not found: {adapter_dir}. Run train_lora first.")

    rows = pq.read_table(test_path, columns=["repo", "func_name", "code", "summary"]).to_pylist()
    seed = int(ds_cfg["seed"])
    rng = random.Random(seed)
    n_test = max_test_samples if max_test_samples is not None else int(e_cfg["max_test_samples"])
    sample_rows = rng.sample(rows, k=min(n_test, len(rows)))

    device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
    dtype = torch.bfloat16 if (device.type == "cuda" and torch.cuda.is_bf16_supported()) else (
        torch.float16 if device.type == "cuda" else torch.float32
    )

    base_model_id = str(m_cfg["base_model_id"])
    tokenizer = AutoTokenizer.from_pretrained(base_model_id)
    if tokenizer.pad_token is None:
        tokenizer.pad_token = tokenizer.eos_token

    base_model: Any = AutoModelForCausalLM.from_pretrained(base_model_id, torch_dtype=dtype)
    base_model = base_model.to(device)
    base_preds, base_ms = _generate_batch(base_model, tokenizer, sample_rows, cfg, device)

    ft_model: Any = PeftModel.from_pretrained(base_model, str(adapter_dir))
    ft_model = ft_model.to(device)
    ft_preds, ft_ms = _generate_batch(ft_model, tokenizer, sample_rows, cfg, device)

    pred_rows: list[dict[str, Any]] = []
    base_rouges, ft_rouges = [], []
    base_bleus, ft_bleus = [], []
    base_exact, ft_exact = 0, 0

    for row, bp, fp in zip(sample_rows, base_preds, ft_preds, strict=True):
        ref = str(row["summary"])
        br = compute_rouge_l(bp, ref)
        fr = compute_rouge_l(fp, ref)
        bb = compute_bleu4(bp, ref)
        fb = compute_bleu4(fp, ref)
        base_rouges.append(br)
        ft_rouges.append(fr)
        base_bleus.append(bb)
        ft_bleus.append(fb)
        if _normalize_text(bp) == _normalize_text(ref):
            base_exact += 1
        if _normalize_text(fp) == _normalize_text(ref):
            ft_exact += 1
        pred_rows.append(
            {
                "repo": row["repo"],
                "func_name": row["func_name"],
                "reference": ref,
                "base_prediction": bp,
                "finetuned_prediction": fp,
                "base_rouge_l": br,
                "finetuned_rouge_l": fr,
                "base_bleu4": bb,
                "finetuned_bleu4": fb,
            }
        )

    n = max(1, len(sample_rows))
    model_card_path = adapter_dir / "model_card.json"
    model_card = json.loads(model_card_path.read_text(encoding="utf-8")) if model_card_path.is_file() else {}

    base_metrics: dict[str, float] = {
        "rouge_l": round(sum(base_rouges) / n, 4),
        "bleu4": round(sum(base_bleus) / n, 4),
        "exact_match": round(base_exact / n, 4),
        "avg_latency_ms": base_ms,
    }
    finetuned_metrics: dict[str, float] = {
        "rouge_l": round(sum(ft_rouges) / n, 4),
        "bleu4": round(sum(ft_bleus) / n, 4),
        "exact_match": round(ft_exact / n, 4),
        "avg_latency_ms": ft_ms,
    }
    report: dict[str, Any] = {
        "evaluated_at": datetime.now(UTC).isoformat(),
        "test_samples": len(sample_rows),
        "seed": seed,
        "device": str(device),
        "base_model_id": base_model_id,
        "adapter_run_id": model_card.get("run_id"),
        "base_eval_loss": model_card.get("base_eval_loss"),
        "finetuned_eval_loss": model_card.get("finetuned_eval_loss"),
        "base_metrics": base_metrics,
        "finetuned_metrics": finetuned_metrics,
        "samples_preview": pred_rows[:12],
    }

    report_path = Path(str(e_cfg["report_json"]))
    csv_path = Path(str(e_cfg["predictions_csv"]))
    report_path.parent.mkdir(parents=True, exist_ok=True)
    report_path.write_text(json.dumps(report, indent=2, ensure_ascii=False), encoding="utf-8")

    with csv_path.open("w", newline="", encoding="utf-8") as fh:
        writer = csv.DictWriter(
            fh,
            fieldnames=[
                "repo",
                "func_name",
                "reference",
                "base_prediction",
                "finetuned_prediction",
                "base_rouge_l",
                "finetuned_rouge_l",
                "base_bleu4",
                "finetuned_bleu4",
            ],
        )
        writer.writeheader()
        writer.writerows(pred_rows)

    print(
        f"Base ROUGE-L={base_metrics['rouge_l']} BLEU-4={base_metrics['bleu4']} | "
        f"Fine-tuned ROUGE-L={finetuned_metrics['rouge_l']} BLEU-4={finetuned_metrics['bleu4']}"
    )
    return report


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Evaluate Base vs Fine-Tuned LoRA model on test split.")
    parser.add_argument("--max-samples", type=int, default=None)
    args = parser.parse_args()
    run_lora_evaluation(max_test_samples=args.max_samples)
