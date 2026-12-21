"""Train DocAgent's own custom Seq2Seq Transformer from scratch (zero pre-trained LLM)."""

from __future__ import annotations

import argparse
import csv
import json
import math
import random
import time
from datetime import UTC, datetime
from pathlib import Path
from typing import Any

import pyarrow.parquet as pq
import torch
from torch import nn
from torch.optim import AdamW
from torch.utils.data import DataLoader, Dataset

from training.scripts.config_loader import load_training_config
from training.scripts.seq2seq_model import CodeDocSeq2SeqTransformer, count_parameters
from training.scripts.seq2seq_tokenizer import (
    PAD_ID,
    decode_tokens,
    encode_source,
    encode_target,
    train_custom_bpe_tokenizer,
)

DEFAULT_SEQ2SEQ_CONFIG = Path("training/seq2seq_config.yaml")


class CodeSummaryDataset(Dataset[tuple[list[int], list[int]]]):
    """In-memory tokenized `(code_ids, summary_ids)` dataset."""

    def __init__(self, pairs: list[tuple[list[int], list[int]]]) -> None:
        self._pairs = pairs

    def __len__(self) -> int:
        return len(self._pairs)

    def __getitem__(self, idx: int) -> tuple[list[int], list[int]]:
        return self._pairs[idx]


def _collate_fn(batch: list[tuple[list[int], list[int]]]) -> tuple[torch.Tensor, torch.Tensor, torch.Tensor]:
    max_src = max(len(src) for src, _ in batch)
    max_tgt = max(len(tgt) for _, tgt in batch)
    src_pad: list[list[int]] = []
    tgt_in_pad: list[list[int]] = []
    tgt_out_pad: list[list[int]] = []

    for src, tgt in batch:
        src_pad.append(src + [PAD_ID] * (max_src - len(src)))
        tgt_in = tgt[:-1]
        tgt_out = tgt[1:]
        pad_t = (max_tgt - 1) - len(tgt_in)
        tgt_in_pad.append(tgt_in + [PAD_ID] * pad_t)
        tgt_out_pad.append(tgt_out + [PAD_ID] * pad_t)

    return (
        torch.tensor(src_pad, dtype=torch.long),
        torch.tensor(tgt_in_pad, dtype=torch.long),
        torch.tensor(tgt_out_pad, dtype=torch.long),
    )


def _write_json(path: Path, payload: dict[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(payload, indent=2, ensure_ascii=False), encoding="utf-8")


@torch.no_grad()
def _evaluate_loss(
    model: CodeDocSeq2SeqTransformer,
    loader: DataLoader[tuple[list[int], list[int]]],
    criterion: nn.Module,
    device: torch.device,
) -> float:
    model.eval()
    total_loss = 0.0
    total_tokens = 0
    for src, tgt_in, tgt_out in loader:
        src_t = src.to(device)
        tgt_in_t = tgt_in.to(device)
        tgt_out_t = tgt_out.to(device)
        logits = model(src_t, tgt_in_t)
        loss = criterion(logits.reshape(-1, logits.size(-1)), tgt_out_t.reshape(-1))
        n_toks = int(tgt_out_t.ne(PAD_ID).sum().item())
        total_loss += float(loss.item()) * max(1, n_toks)
        total_tokens += max(1, n_toks)
    return round(total_loss / max(1, total_tokens), 4)


def run_seq2seq_training(
    config_path: Path | None = None,
    max_train_samples: int | None = None,
    max_val_samples: int | None = None,
    epochs: int | None = None,
) -> dict[str, Any]:
    """Train custom BPE tokenizer + Transformer Seq2Seq purely from random initialization."""
    cfg = load_training_config(config_path or DEFAULT_SEQ2SEQ_CONFIG)
    ds_cfg = cfg["dataset"]
    tok_cfg = cfg["tokenizer"]
    m_cfg = cfg["model"]
    t_cfg = cfg["training"]

    seed = int(ds_cfg["seed"])
    random.seed(seed)
    torch.manual_seed(seed)

    processed_dir = Path(str(ds_cfg["processed_dir"]))
    train_path = processed_dir / "train.parquet"
    val_path = processed_dir / "validation.parquet"
    if not train_path.is_file() or not val_path.is_file():
        raise FileNotFoundError(f"Processed splits missing in {processed_dir}. Run preprocess first.")

    train_rows = pq.read_table(train_path, columns=["code", "summary"]).to_pylist()
    val_rows = pq.read_table(val_path, columns=["code", "summary"]).to_pylist()
    random.Random(seed).shuffle(train_rows)

    n_tok = min(len(train_rows), int(ds_cfg["tokenizer_train_samples"]))
    n_train = max_train_samples if max_train_samples is not None else int(ds_cfg["max_train_samples"])
    n_val = max_val_samples if max_val_samples is not None else int(ds_cfg["max_val_samples"])
    n_epochs = epochs if epochs is not None else int(t_cfg["epochs"])

    tokenizer_file = Path(str(m_cfg["tokenizer_file"]))
    checkpoint_file = Path(str(m_cfg["checkpoint_file"]))
    model_card_file = Path(str(m_cfg["model_card_file"]))
    status_file = Path(str(t_cfg["status_file"]))
    summary_file = Path(str(t_cfg["summary_file"]))
    history_csv = Path(str(t_cfg["history_csv"]))

    run_id = f"seq2seq_{datetime.now(UTC).strftime('%Y%m%dT%H%M%S')}"
    device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
    t_start = time.perf_counter()

    _write_json(
        status_file,
        {"run_id": run_id, "status": "training_tokenizer", "progress": 5, "device": str(device)},
    )
    print(f"[{run_id}] Training custom BPE tokenizer from scratch on {n_tok} train examples...", flush=True)
    tok_corpus = (
        text for row in train_rows[:n_tok] for text in (str(row["code"])[:800], str(row["summary"]))
    )
    tokenizer = train_custom_bpe_tokenizer(
        tok_corpus,
        output_path=tokenizer_file,
        vocab_size=int(tok_cfg["vocab_size"]),
        min_frequency=int(tok_cfg["min_frequency"]),
    )
    actual_vocab_size = tokenizer.get_vocab_size()
    print(f"[{run_id}] Custom tokenizer ready: vocab_size={actual_vocab_size}", flush=True)

    max_src = int(tok_cfg["max_src_len"])
    max_tgt = int(tok_cfg["max_tgt_len"])

    train_pairs = [
        (encode_source(tokenizer, str(r["code"]), max_src), encode_target(tokenizer, str(r["summary"]), max_tgt))
        for r in train_rows[:n_train]
    ]
    val_pairs = [
        (encode_source(tokenizer, str(r["code"]), max_src), encode_target(tokenizer, str(r["summary"]), max_tgt))
        for r in val_rows[:n_val]
    ]

    batch_size = int(t_cfg["batch_size"])
    train_loader: DataLoader[tuple[list[int], list[int]]] = DataLoader(
        CodeSummaryDataset(train_pairs), batch_size=batch_size, shuffle=True, collate_fn=_collate_fn
    )
    val_loader: DataLoader[tuple[list[int], list[int]]] = DataLoader(
        CodeSummaryDataset(val_pairs), batch_size=batch_size, shuffle=False, collate_fn=_collate_fn
    )

    model = CodeDocSeq2SeqTransformer(
        vocab_size=actual_vocab_size,
        d_model=int(m_cfg["d_model"]),
        nhead=int(m_cfg["nhead"]),
        num_encoder_layers=int(m_cfg["num_encoder_layers"]),
        num_decoder_layers=int(m_cfg["num_decoder_layers"]),
        dim_feedforward=int(m_cfg["dim_feedforward"]),
        dropout=float(m_cfg["dropout"]),
        max_len=max(max_src, max_tgt) + 8,
        pad_id=PAD_ID,
    ).to(device)
    total_params = count_parameters(model)
    print(
        f"[{run_id}] Initialized from scratch ({total_params:,} params, ZERO pre-trained weights) on {device}",
        flush=True,
    )

    criterion = nn.CrossEntropyLoss(ignore_index=PAD_ID, label_smoothing=float(t_cfg["label_smoothing"]))
    eval_criterion = nn.CrossEntropyLoss(ignore_index=PAD_ID)
    init_val_loss = _evaluate_loss(model, val_loader, eval_criterion, device)
    print(f"[{run_id}] Random-init val loss: {init_val_loss}", flush=True)

    optimizer = AdamW(
        model.parameters(),
        lr=float(t_cfg["learning_rate"]),
        weight_decay=float(t_cfg["weight_decay"]),
        betas=(0.9, 0.98),
    )
    total_steps = max(1, len(train_loader) * n_epochs)
    warmup_steps = max(1, int(total_steps * float(t_cfg["warmup_ratio"])))

    def lr_lambda(step: int) -> float:
        if step < warmup_steps:
            return float(step + 1) / float(warmup_steps)
        progress = float(step - warmup_steps) / float(max(1, total_steps - warmup_steps))
        return max(0.08, 0.5 * (1.0 + math.cos(math.pi * progress)))

    scheduler = torch.optim.lr_scheduler.LambdaLR(optimizer, lr_lambda)
    grad_clip = float(t_cfg["grad_clip"])

    best_val_loss = init_val_loss
    history: list[dict[str, Any]] = [
        {"epoch": 0, "train_loss": None, "val_loss": init_val_loss, "lr": float(t_cfg["learning_rate"])}
    ]
    checkpoint_file.parent.mkdir(parents=True, exist_ok=True)

    for epoch in range(1, n_epochs + 1):
        t_ep = time.perf_counter()
        model.train()
        ep_loss = 0.0
        ep_tokens = 0

        for src, tgt_in, tgt_out in train_loader:
            src_t = src.to(device)
            tgt_in_t = tgt_in.to(device)
            tgt_out_t = tgt_out.to(device)

            optimizer.zero_grad()
            logits = model(src_t, tgt_in_t)
            loss = criterion(logits.reshape(-1, logits.size(-1)), tgt_out_t.reshape(-1))
            loss.backward()
            torch.nn.utils.clip_grad_norm_(model.parameters(), grad_clip)
            optimizer.step()
            scheduler.step()

            n_toks = int(tgt_out_t.ne(PAD_ID).sum().item())
            ep_loss += float(loss.item()) * max(1, n_toks)
            ep_tokens += max(1, n_toks)

        train_loss = round(ep_loss / max(1, ep_tokens), 4)
        val_loss = _evaluate_loss(model, val_loader, eval_criterion, device)
        cur_lr = round(float(scheduler.get_last_lr()[0]), 6)
        ep_sec = round(time.perf_counter() - t_ep, 1)

        history.append({"epoch": epoch, "train_loss": train_loss, "val_loss": val_loss, "lr": cur_lr})
        improved = val_loss < best_val_loss
        if improved:
            best_val_loss = val_loss
            torch.save(
                {
                    "model_config": model.get_architecture_config(),
                    "state_dict": model.state_dict(),
                    "run_id": run_id,
                    "epoch": epoch,
                    "val_loss": val_loss,
                    "max_src_len": max_src,
                    "max_tgt_len": max_tgt,
                },
                checkpoint_file,
            )

        pct = 10 + int(85 * epoch / n_epochs)
        _write_json(
            status_file,
            {
                "run_id": run_id,
                "status": "running",
                "device": str(device),
                "epoch": epoch,
                "total_epochs": n_epochs,
                "progress": pct,
                "train_loss": train_loss,
                "val_loss": val_loss,
                "best_val_loss": best_val_loss,
            },
        )
        mark = " *BEST*" if improved else ""
        print(
            f"[{run_id}] Epoch {epoch}/{n_epochs} ({ep_sec}s) | train={train_loss} | val={val_loss} | lr={cur_lr}{mark}",
            flush=True,
        )

    # Load best checkpoint to verify sample generations
    best_ckpt = torch.load(checkpoint_file, map_location=device, weights_only=True)
    model.load_state_dict(best_ckpt["state_dict"])
    samples: list[dict[str, str]] = []
    for row in val_rows[:3]:
        src_ids = encode_source(tokenizer, str(row["code"]), max_src)
        gen_ids = model.generate_greedy(
            torch.tensor([src_ids], dtype=torch.long, device=device),
            max_new_tokens=int(cfg["evaluation"]["max_new_tokens"]),
            repetition_penalty=float(cfg["evaluation"]["repetition_penalty"]),
        )[0].tolist()
        samples.append(
            {
                "reference": str(row["summary"]),
                "prediction": decode_tokens(tokenizer, gen_ids),
            }
        )

    duration_s = round(time.perf_counter() - t_start, 2)
    history_csv.parent.mkdir(parents=True, exist_ok=True)
    with history_csv.open("w", newline="", encoding="utf-8") as fh:
        writer = csv.DictWriter(fh, fieldnames=["epoch", "train_loss", "val_loss", "lr"])
        writer.writeheader()
        writer.writerows(history)

    model_card = {
        "architecture": "CodeDocSeq2SeqTransformer (from scratch, ZERO pre-trained LLM)",
        "run_id": run_id,
        "uses_pretrained_llm": False,
        "tokenizer_type": "Custom Byte-Level BPE (trained on CodeSearchNet-Python train split)",
        "vocab_size": actual_vocab_size,
        "total_params": total_params,
        "d_model": int(m_cfg["d_model"]),
        "nhead": int(m_cfg["nhead"]),
        "num_encoder_layers": int(m_cfg["num_encoder_layers"]),
        "num_decoder_layers": int(m_cfg["num_decoder_layers"]),
        "dim_feedforward": int(m_cfg["dim_feedforward"]),
        "train_samples": len(train_pairs),
        "val_samples": len(val_pairs),
        "epochs": n_epochs,
        "best_epoch": int(best_ckpt["epoch"]),
        "init_val_loss": init_val_loss,
        "best_val_loss": best_val_loss,
        "duration_seconds": duration_s,
        "checkpoint_file": str(checkpoint_file),
        "tokenizer_file": str(tokenizer_file),
        "trained_at": datetime.now(UTC).isoformat(),
    }
    _write_json(model_card_file, model_card)

    summary = {
        **model_card,
        "device": str(device),
        "loss_history": history,
        "sample_generations": samples,
    }
    _write_json(summary_file, summary)
    _write_json(
        status_file,
        {
            "run_id": run_id,
            "status": "completed",
            "device": str(device),
            "progress": 100,
            "epochs": n_epochs,
            "init_val_loss": init_val_loss,
            "best_val_loss": best_val_loss,
            "duration_seconds": duration_s,
        },
    )
    print(f"[{run_id}] Completed in {duration_s}s | val_loss: {init_val_loss} -> {best_val_loss}", flush=True)
    return summary


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Train custom Seq2Seq Transformer from scratch (no pre-trained LLM).")
    parser.add_argument("--max-samples", type=int, default=None)
    parser.add_argument("--val-samples", type=int, default=None)
    parser.add_argument("--epochs", type=int, default=None)
    args = parser.parse_args()
    run_seq2seq_training(
        max_train_samples=args.max_samples,
        max_val_samples=args.val_samples,
        epochs=args.epochs,
    )
