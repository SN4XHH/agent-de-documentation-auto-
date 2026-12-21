"""Real LoRA fine-tuning script for Qwen2.5-Coder-0.5B-Instruct on CodeSearchNet-Python."""

from __future__ import annotations

import argparse
import csv
import json
import math
import os
import random
import time
from datetime import UTC, datetime
from pathlib import Path
from typing import Any

os.environ.setdefault("HF_HUB_DISABLE_XET", "1")

import pyarrow.parquet as pq
import torch
from peft import LoraConfig, TaskType, get_peft_model
from torch.optim import AdamW
from transformers import AutoModelForCausalLM, AutoTokenizer, get_linear_schedule_with_warmup

from training.scripts.config_loader import load_training_config
from training.scripts.summarizer import build_prompt, clean_generation, encode_example
from training.scripts.validate import validate_run


def _write_status(status_path: Path, payload: dict[str, Any]) -> None:
    status_path.parent.mkdir(parents=True, exist_ok=True)
    status_path.write_text(json.dumps(payload, indent=2, ensure_ascii=False), encoding="utf-8")


def _compute_eval_loss(
    model: Any,
    encoded_val: list[dict[str, list[int]]],
    device: torch.device,
) -> float:
    model.eval()
    total_loss = 0.0
    total_tokens = 0
    with torch.no_grad():
        for ex in encoded_val:
            input_ids = torch.tensor([ex["input_ids"]], dtype=torch.long, device=device)
            attention_mask = torch.tensor([ex["attention_mask"]], dtype=torch.long, device=device)
            labels = torch.tensor([ex["labels"]], dtype=torch.long, device=device)
            out = model(input_ids=input_ids, attention_mask=attention_mask, labels=labels)
            valid_toks = int((labels != -100).sum().item())
            total_loss += float(out.loss.item()) * max(1, valid_toks)
            total_tokens += max(1, valid_toks)
    return round(total_loss / max(1, total_tokens), 4)


def run_training(
    config_path: Path | None = None,
    max_train_samples: int | None = None,
    max_eval_samples: int | None = None,
    epochs: int | None = None,
    promote: bool = True,
) -> dict[str, Any]:
    """Train a LoRA adapter on processed CodeSearchNet-Python data and promote if improved."""
    cfg = load_training_config(config_path)
    ds_cfg = cfg["dataset"]
    m_cfg = cfg["model"]
    l_cfg = cfg["lora"]
    t_cfg = cfg["training"]

    seed = int(ds_cfg["seed"])
    random.seed(seed)
    torch.manual_seed(seed)

    processed_dir = Path(str(ds_cfg["processed_dir"]))
    train_path = processed_dir / "train.parquet"
    valid_path = processed_dir / "validation.parquet"
    if not train_path.is_file() or not valid_path.is_file():
        raise FileNotFoundError(f"Processed splits not found in {processed_dir}. Run preprocess first.")

    train_rows = pq.read_table(train_path, columns=["code", "summary"]).to_pylist()
    valid_rows = pq.read_table(valid_path, columns=["code", "summary"]).to_pylist()
    random.Random(seed).shuffle(train_rows)

    n_train = max_train_samples if max_train_samples is not None else int(t_cfg["max_train_samples"])
    n_eval = max_eval_samples if max_eval_samples is not None else int(t_cfg["max_eval_samples"])
    n_epochs = epochs if epochs is not None else int(t_cfg["num_train_epochs"])
    train_subset = train_rows[:n_train]
    valid_subset = valid_rows[:n_eval]

    run_id = f"run_{datetime.now(UTC).strftime('%Y%m%dT%H%M%S')}"
    run_dir = Path(str(m_cfg["checkpoints_dir"])) / run_id
    run_dir.mkdir(parents=True, exist_ok=True)
    status_path = Path(str(t_cfg["status_file"]))

    device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
    dtype = (
        (torch.bfloat16 if torch.cuda.is_bf16_supported() else torch.float16)
        if device.type == "cuda"
        else torch.float32
    )

    _write_status(
        status_path,
        {
            "run_id": run_id,
            "status": "loading_model",
            "device": str(device),
            "progress": 5,
            "train_samples": len(train_subset),
            "eval_samples": len(valid_subset),
        },
    )

    base_model_id = str(m_cfg["base_model_id"])
    tokenizer = AutoTokenizer.from_pretrained(base_model_id)
    if tokenizer.pad_token is None:
        tokenizer.pad_token = tokenizer.eos_token

    base_model: Any = AutoModelForCausalLM.from_pretrained(base_model_id, torch_dtype=dtype)
    base_model = base_model.to(device)

    encoded_train = [encode_example(tokenizer, r["code"], r["summary"], cfg) for r in train_subset]
    encoded_val = [encode_example(tokenizer, r["code"], r["summary"], cfg) for r in valid_subset]

    base_eval_loss = _compute_eval_loss(base_model, encoded_val, device)
    print(f"[{run_id}] Base eval loss ({len(encoded_val)} samples on {device}): {base_eval_loss}")

    lora_config = LoraConfig(
        task_type=TaskType.CAUSAL_LM,
        r=int(l_cfg["r"]),
        lora_alpha=int(l_cfg["lora_alpha"]),
        lora_dropout=float(l_cfg["lora_dropout"]),
        target_modules=[str(m) for m in l_cfg["target_modules"]],
    )
    model = get_peft_model(base_model, lora_config)
    trainable_params = sum(p.numel() for p in model.parameters() if p.requires_grad)
    total_params = sum(p.numel() for p in model.parameters())
    pct_trainable = 100 * trainable_params / total_params
    print(f"[{run_id}] LoRA trainable params: {trainable_params:,} / {total_params:,} ({pct_trainable:.2f}%)")

    batch_size = int(t_cfg["per_device_train_batch_size"])
    grad_accum = int(t_cfg["gradient_accumulation_steps"])
    steps_per_epoch = max(1, math.ceil(len(encoded_train) / (batch_size * grad_accum)))
    total_opt_steps = max(1, steps_per_epoch * n_epochs)
    warmup_steps = max(1, int(total_opt_steps * float(t_cfg["warmup_ratio"])))
    eval_every = max(1, int(t_cfg["eval_every_steps"]))

    optimizer = AdamW(model.parameters(), lr=float(t_cfg["learning_rate"]), weight_decay=0.01)
    scheduler = get_linear_schedule_with_warmup(  # type: ignore[no-untyped-call]
        optimizer, num_warmup_steps=warmup_steps, num_training_steps=total_opt_steps
    )

    loss_history: list[dict[str, Any]] = [
        {"step": 0, "train_loss": None, "eval_loss": base_eval_loss}
    ]
    t0 = time.perf_counter()
    opt_step = 0
    pad_id = int(tokenizer.pad_token_id)

    for epoch in range(1, n_epochs + 1):
        model.train()
        rng = random.Random(seed + epoch)
        shuffled = list(encoded_train)
        rng.shuffle(shuffled)

        optimizer.zero_grad()
        accum_loss = 0.0
        micro_count = 0

        for idx in range(0, len(shuffled), batch_size):
            batch = shuffled[idx : idx + batch_size]
            max_len = max(len(x["input_ids"]) for x in batch)
            in_ids, masks, lbls = [], [], []
            for x in batch:
                pad_len = max_len - len(x["input_ids"])
                in_ids.append(x["input_ids"] + [pad_id] * pad_len)
                masks.append(x["attention_mask"] + [0] * pad_len)
                lbls.append(x["labels"] + [-100] * pad_len)

            input_tensor = torch.tensor(in_ids, dtype=torch.long, device=device)
            mask_tensor = torch.tensor(masks, dtype=torch.long, device=device)
            label_tensor = torch.tensor(lbls, dtype=torch.long, device=device)

            out = model(input_ids=input_tensor, attention_mask=mask_tensor, labels=label_tensor)
            loss = out.loss / grad_accum
            loss.backward()
            accum_loss += float(out.loss.item())
            micro_count += 1

            is_last_batch = (idx + batch_size) >= len(shuffled)
            if micro_count % grad_accum == 0 or is_last_batch:
                torch.nn.utils.clip_grad_norm_(model.parameters(), max_norm=1.0)
                optimizer.step()
                scheduler.step()
                optimizer.zero_grad()
                opt_step += 1

                step_train_loss = round(accum_loss / max(1, micro_count), 4)
                accum_loss = 0.0
                micro_count = 0

                eval_loss_val: float | None = None
                if opt_step % eval_every == 0 or (epoch == n_epochs and is_last_batch):
                    eval_loss_val = _compute_eval_loss(model, encoded_val, device)
                    model.train()

                loss_history.append({"step": opt_step, "train_loss": step_train_loss, "eval_loss": eval_loss_val})
                pct = min(95, 10 + int(85 * opt_step / total_opt_steps))
                _write_status(
                    status_path,
                    {
                        "run_id": run_id,
                        "status": "running",
                        "device": str(device),
                        "epoch": epoch,
                        "step": opt_step,
                        "total_steps": total_opt_steps,
                        "progress": pct,
                        "train_loss": step_train_loss,
                        "eval_loss": eval_loss_val,
                        "base_eval_loss": base_eval_loss,
                    },
                )
                print(
                    f"[{run_id}] step {opt_step}/{total_opt_steps} | train_loss={step_train_loss}"
                    + (f" | eval_loss={eval_loss_val}" if eval_loss_val is not None else "")
                )

    final_eval_loss = _compute_eval_loss(model, encoded_val, device)
    duration_s = round(time.perf_counter() - t0, 2)

    # Sample sanity generations on first 3 validation snippets
    samples: list[str] = []
    model.eval()
    for r in valid_subset[:3]:
        prompt = build_prompt(tokenizer, r["code"], cfg)
        inputs = tokenizer(prompt, return_tensors="pt").to(device)
        with torch.no_grad():
            gen = model.generate(  # type: ignore[no-untyped-call]
                **inputs,
                max_new_tokens=int(cfg["evaluation"]["max_new_tokens"]),
                do_sample=False,
                pad_token_id=pad_id,
            )
        new_tokens = gen[0][inputs["input_ids"].shape[1] :]
        decoded = tokenizer.decode(new_tokens, skip_special_tokens=True)
        samples.append(clean_generation(decoded if isinstance(decoded, str) else " ".join(decoded)))

    adapter_dir = run_dir / "adapter"
    model.save_pretrained(str(adapter_dir))
    tokenizer.save_pretrained(adapter_dir)

    with (run_dir / "loss_history.csv").open("w", newline="", encoding="utf-8") as fh:
        writer = csv.DictWriter(fh, fieldnames=["step", "train_loss", "eval_loss"])
        writer.writeheader()
        writer.writerows(loss_history)

    summary = {
        "run_id": run_id,
        "base_model_id": base_model_id,
        "device": str(device),
        "gpu_name": torch.cuda.get_device_name(0) if device.type == "cuda" else "CPU",
        "dtype": str(dtype),
        "train_samples": len(encoded_train),
        "eval_samples": len(encoded_val),
        "epochs": n_epochs,
        "optimizer_steps": opt_step,
        "trainable_params": trainable_params,
        "total_params": total_params,
        "trainable_pct": round(100 * trainable_params / total_params, 2),
        "base_eval_loss": base_eval_loss,
        "finetuned_eval_loss": final_eval_loss,
        "duration_seconds": duration_s,
        "loss_history": loss_history,
        "completed_at": datetime.now(UTC).isoformat(),
    }
    (run_dir / "run_summary.json").write_text(json.dumps(summary, indent=2, ensure_ascii=False), encoding="utf-8")

    # Save reproducible copy under reports/training_summary.json
    reports_dir = Path("reports")
    reports_dir.mkdir(parents=True, exist_ok=True)
    verdict = validate_run(summary, samples, run_dir, cfg, promote=promote)
    full_summary = {**summary, "validation": verdict}
    (reports_dir / "training_summary.json").write_text(
        json.dumps(full_summary, indent=2, ensure_ascii=False), encoding="utf-8"
    )

    _write_status(
        status_path,
        {
            "run_id": run_id,
            "status": "completed",
            "device": str(device),
            "progress": 100,
            "step": opt_step,
            "total_steps": total_opt_steps,
            "base_eval_loss": base_eval_loss,
            "finetuned_eval_loss": final_eval_loss,
            "promoted": verdict["promoted"],
            "duration_seconds": duration_s,
        },
    )
    print(
        f"[{run_id}] Done in {duration_s}s | base_loss={base_eval_loss} "
        f"-> ft_loss={final_eval_loss} | promoted={verdict['promoted']}"
    )
    return full_summary


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Fine-tune Qwen2.5-Coder-0.5B-Instruct with LoRA.")
    parser.add_argument("--max-samples", type=int, default=None)
    parser.add_argument("--eval-samples", type=int, default=None)
    parser.add_argument("--epochs", type=int, default=None)
    parser.add_argument("--no-promote", action="store_true")
    args = parser.parse_args()
    run_training(
        max_train_samples=args.max_samples,
        max_eval_samples=args.eval_samples,
        epochs=args.epochs,
        promote=not args.no_promote,
    )
