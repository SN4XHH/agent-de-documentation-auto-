"""Evaluate DocAgent's from-scratch Seq2Seq Transformer on unseen test functions."""

from __future__ import annotations

import argparse
import csv
import json
import random
import re
import time
from datetime import UTC, datetime
from pathlib import Path
from typing import Any

import pyarrow.parquet as pq
import torch

from backend.services.eval_service import compute_rouge_l
from training.scripts.config_loader import load_training_config
from training.scripts.evaluate_lora import compute_bleu4
from training.scripts.seq2seq_model import CodeDocSeq2SeqTransformer
from training.scripts.seq2seq_tokenizer import decode_tokens, encode_source, load_custom_tokenizer

DEFAULT_SEQ2SEQ_CONFIG = Path("training/seq2seq_config.yaml")


def _normalize(text: str) -> str:
    return re.sub(r"[^a-z0-9\s]", "", text.lower()).strip()


def run_seq2seq_evaluation(
    config_path: Path | None = None,
    max_test_samples: int | None = None,
) -> dict[str, Any]:
    """Evaluate trained from-scratch Seq2Seq model vs random-init baseline on `test.parquet`."""
    cfg = load_training_config(config_path or DEFAULT_SEQ2SEQ_CONFIG)
    ds_cfg = cfg["dataset"]
    m_cfg = cfg["model"]
    e_cfg = cfg["evaluation"]

    test_path = Path(str(ds_cfg["processed_dir"])) / "test.parquet"
    checkpoint_file = Path(str(m_cfg["checkpoint_file"]))
    tokenizer_file = Path(str(m_cfg["tokenizer_file"]))
    model_card_file = Path(str(m_cfg["model_card_file"]))

    if not test_path.is_file():
        raise FileNotFoundError(f"Processed test split not found: {test_path}")
    if not checkpoint_file.is_file() or not tokenizer_file.is_file():
        raise FileNotFoundError("Seq2Seq checkpoint/tokenizer not found. Run train_seq2seq first.")

    tokenizer = load_custom_tokenizer(tokenizer_file)
    device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
    ckpt = torch.load(checkpoint_file, map_location=device, weights_only=True)

    model = CodeDocSeq2SeqTransformer(**ckpt["model_config"]).to(device)
    model.load_state_dict(ckpt["state_dict"])
    model.eval()

    max_src_len = int(ckpt.get("max_src_len", cfg["tokenizer"]["max_src_len"]))
    max_new = int(e_cfg["max_new_tokens"])
    rep_pen = float(e_cfg["repetition_penalty"])
    no_repeat_ngram = int(e_cfg.get("no_repeat_ngram_size", 2))

    rows = pq.read_table(test_path, columns=["repo", "func_name", "code", "summary"]).to_pylist()
    seed = int(ds_cfg["seed"])
    n_test = max_test_samples if max_test_samples is not None else int(ds_cfg["max_test_samples"])
    sample_rows = random.Random(seed).sample(rows, k=min(n_test, len(rows)))

    # Quick random-init baseline on same test samples for scientific comparison
    untrained = CodeDocSeq2SeqTransformer(**ckpt["model_config"]).to(device)
    untrained.eval()

    base_rouges: list[float] = []
    base_bleus: list[float] = []
    trained_rouges: list[float] = []
    trained_bleus: list[float] = []
    exact_matches = 0
    pred_rows: list[dict[str, Any]] = []

    t0 = time.perf_counter()
    for row in sample_rows:
        src_ids = encode_source(tokenizer, str(row["code"]), max_src_len)
        src_tensor = torch.tensor([src_ids], dtype=torch.long, device=device)

        gen_ids = model.generate_greedy(
            src_tensor,
            max_new_tokens=max_new,
            repetition_penalty=rep_pen,
            no_repeat_ngram_size=no_repeat_ngram,
        )[0].tolist()
        pred = decode_tokens(tokenizer, gen_ids)

        ref = str(row["summary"])
        rl = compute_rouge_l(pred, ref)
        bl = compute_bleu4(pred, ref)
        trained_rouges.append(rl)
        trained_bleus.append(bl)
        if _normalize(pred) == _normalize(ref):
            exact_matches += 1

        pred_rows.append(
            {
                "repo": row["repo"],
                "func_name": row["func_name"],
                "reference": ref,
                "prediction": pred,
                "rouge_l": rl,
                "bleu4": bl,
            }
        )
    avg_latency_ms = round(((time.perf_counter() - t0) * 1000.0) / max(1, len(sample_rows)), 1)

    for row in sample_rows[:20]:
        src_ids = encode_source(tokenizer, str(row["code"]), max_src_len)
        src_tensor = torch.tensor([src_ids], dtype=torch.long, device=device)
        rand_ids = untrained.generate_greedy(
            src_tensor,
            max_new_tokens=max_new,
            repetition_penalty=rep_pen,
            no_repeat_ngram_size=no_repeat_ngram,
        )[0].tolist()
        rand_pred = decode_tokens(tokenizer, rand_ids)
        base_rouges.append(compute_rouge_l(rand_pred, str(row["summary"])))
        base_bleus.append(compute_bleu4(rand_pred, str(row["summary"])))

    model_card = json.loads(model_card_file.read_text(encoding="utf-8")) if model_card_file.is_file() else {}
    n = max(1, len(sample_rows))
    nb = max(1, len(base_rouges))

    random_baseline_metrics: dict[str, float] = {
        "rouge_l": round(sum(base_rouges) / nb, 4),
        "bleu4": round(sum(base_bleus) / nb, 4),
    }
    trained_metrics: dict[str, float] = {
        "rouge_l": round(sum(trained_rouges) / n, 4),
        "bleu4": round(sum(trained_bleus) / n, 4),
        "exact_match": round(exact_matches / n, 4),
        "avg_latency_ms": avg_latency_ms,
    }
    report: dict[str, Any] = {
        "evaluated_at": datetime.now(UTC).isoformat(),
        "run_id": model_card.get("run_id"),
        "uses_pretrained_llm": False,
        "architecture": model_card.get("architecture"),
        "total_params": model_card.get("total_params"),
        "vocab_size": model_card.get("vocab_size"),
        "init_val_loss": model_card.get("init_val_loss"),
        "best_val_loss": model_card.get("best_val_loss"),
        "no_repeat_ngram_size": no_repeat_ngram,
        "test_samples": len(sample_rows),
        "seed": seed,
        "device": str(device),
        "random_baseline_metrics": random_baseline_metrics,
        "metrics": trained_metrics,
        "samples_preview": sorted(pred_rows, key=lambda x: float(x["rouge_l"]), reverse=True)[:10],
    }

    report_path = Path(str(e_cfg["report_json"]))
    csv_path = Path(str(e_cfg["predictions_csv"]))
    report_path.parent.mkdir(parents=True, exist_ok=True)
    report_path.write_text(json.dumps(report, indent=2, ensure_ascii=False), encoding="utf-8")

    with csv_path.open("w", newline="", encoding="utf-8") as fh:
        writer = csv.DictWriter(fh, fieldnames=["repo", "func_name", "reference", "prediction", "rouge_l", "bleu4"])
        writer.writeheader()
        writer.writerows(pred_rows)

    print(
        f"Seq2Seq from-scratch ({len(sample_rows)} test samples) | "
        f"ROUGE-L={trained_metrics['rouge_l']} (random={random_baseline_metrics['rouge_l']}) | "
        f"BLEU-4={trained_metrics['bleu4']} | latency={avg_latency_ms}ms"
    )
    return report


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Evaluate custom from-scratch Seq2Seq Transformer.")
    parser.add_argument("--max-samples", type=int, default=None)
    args = parser.parse_args()
    run_seq2seq_evaluation(max_test_samples=args.max_samples)
