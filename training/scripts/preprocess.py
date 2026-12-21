"""Preprocess CodeSearchNet-Python with AST docstring stripping and leak-free deduplication."""

from __future__ import annotations

import ast
import hashlib
import json
import re
import textwrap
import time
from datetime import UTC, datetime
from pathlib import Path
from typing import Any

from training.scripts.config_loader import load_training_config

_PY2_DOCSTRING_RE = re.compile(
    r'^([ \t]*(?:def|async\s+def|class)\b[^\n]*:\s*\n)([ \t]*(?:r|u|ru|ur)?(?:"{3}[\s\S]*?"{3}|\'{3}[\s\S]*?\'{3})\s*\n?)',
    re.MULTILINE,
)
_PUNCT_SPACE_RE = re.compile(r"\s+([,.;:!?])")
_DASH_SPACE_RE = re.compile(r"\s+-\s+")
_FIRST_SENTENCE_RE = re.compile(r"^(.+?[.!?])(?:\s|$)")


def strip_docstring(code: str, expected_docstring: str = "") -> tuple[str, bool, str]:
    """Remove leading docstring from Python code using `ast`, falling back to regex for Python 2.

    Returns `(cleaned_code, removed_ok, reason)`.
    """
    dedented = textwrap.dedent(code).strip("\n")
    lines = dedented.splitlines()
    if not lines:
        return "", False, "empty_code"

    try:
        tree = ast.parse(dedented)
        target_node: ast.AST | None = None
        for node in tree.body:
            if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
                target_node = node
                break
        body = getattr(target_node, "body", None) if target_node is not None else tree.body
        if (
            body
            and isinstance(body[0], ast.Expr)
            and isinstance(body[0].value, ast.Constant)
            and isinstance(body[0].value.value, str)
        ):
            doc_node = body[0]
            start = doc_node.lineno
            end = doc_node.end_lineno or start
            new_lines = lines[: start - 1] + lines[end:]
            cleaned = "\n".join(new_lines).strip("\n")
            if expected_docstring and expected_docstring.strip() and expected_docstring.strip() in cleaned:
                return "", False, "docstring_not_removable"
            return cleaned, True, "ast"
        if expected_docstring and expected_docstring.strip() and expected_docstring.strip() in dedented:
            return "", False, "docstring_not_removable"
        return dedented, True, "no_docstring"
    except (SyntaxError, ValueError):
        match = _PY2_DOCSTRING_RE.match(dedented)
        if match:
            cleaned = (dedented[: match.start(2)] + dedented[match.end(2) :]).strip("\n")
            if expected_docstring and expected_docstring.strip() and expected_docstring.strip() in cleaned:
                return "", False, "docstring_not_removable"
            return cleaned, True, "regex_py2"
        if expected_docstring and expected_docstring.strip():
            return "", False, "docstring_not_removable"
        return dedented, True, "syntax_fallback"


def clean_summary(summary: str, docstring: str = "") -> str:
    """Normalize summary punctuation and casing; fall back to first sentence of docstring."""
    text = (summary or "").strip()
    if not text and docstring:
        first_line = " ".join(docstring.strip().splitlines())
        m = _FIRST_SENTENCE_RE.match(first_line)
        text = m.group(1) if m else first_line

    text = re.sub(r"\s+", " ", text).strip()
    text = _PUNCT_SPACE_RE.sub(r"\1", text)
    text = _DASH_SPACE_RE.sub("-", text)
    if not text:
        return ""
    text = text[0].upper() + text[1:]
    if text[-1] not in ".!?":
        text += "."
    return text


def _is_likely_english(text: str) -> bool:
    if not text:
        return False
    ascii_chars = sum(1 for ch in text if ord(ch) < 128)
    return (ascii_chars / len(text)) >= 0.90


def _code_dedup_hash(code: str) -> str:
    no_comments = re.sub(r"#.*", "", code)
    compact = re.sub(r"\s+", "", no_comments)
    return hashlib.sha256(compact.encode("utf-8")).hexdigest()


def preprocess_rows(
    rows: list[dict[str, Any]],
    max_code_chars: int = 3000,
    max_code_lines: int = 120,
    min_summary_words: int = 3,
    max_summary_words: int = 48,
) -> tuple[dict[str, list[dict[str, Any]]], dict[str, Any]]:
    """Filter, strip docstrings, deduplicate leak-free (test -> validation -> train), and split."""
    stats: dict[str, int] = {
        "raw_rows": len(rows),
        "rejected_corrupt": 0,
        "rejected_docstring_not_removable": 0,
        "rejected_code_too_long": 0,
        "rejected_summary_too_short": 0,
        "rejected_summary_too_long": 0,
        "rejected_non_english": 0,
        "rejected_empty_body": 0,
        "duplicates_removed": 0,
    }

    buckets: dict[str, list[dict[str, Any]]] = {"test": [], "validation": [], "train": []}
    for row in rows:
        part_raw = str(row.get("partition", "")).strip().lower()
        part = "validation" if part_raw == "valid" else part_raw
        if part not in buckets:
            stats["rejected_corrupt"] += 1
            continue

        code = row.get("code")
        if not isinstance(code, str) or not code.strip() or "\x00" in code or "\ufffd" in code:
            stats["rejected_corrupt"] += 1
            continue

        docstring = str(row.get("docstring") or "")
        summary_raw = str(row.get("summary") or "")
        cleaned_code, ok, _reason = strip_docstring(code, expected_docstring=docstring)
        if not ok:
            stats["rejected_docstring_not_removable"] += 1
            continue

        code_lines = [ln for ln in cleaned_code.splitlines() if ln.strip() and not ln.strip().startswith("#")]
        if len(code_lines) <= 1:
            stats["rejected_empty_body"] += 1
            continue

        if len(cleaned_code) > max_code_chars or len(cleaned_code.splitlines()) > max_code_lines:
            stats["rejected_code_too_long"] += 1
            continue

        target = clean_summary(summary_raw, docstring=docstring)
        if not _is_likely_english(target):
            stats["rejected_non_english"] += 1
            continue

        word_count = len(target.split())
        if word_count < min_summary_words:
            stats["rejected_summary_too_short"] += 1
            continue
        if word_count > max_summary_words:
            stats["rejected_summary_too_long"] += 1
            continue

        buckets[part].append(
            {
                "repo": str(row.get("repo") or ""),
                "path": str(row.get("path") or ""),
                "func_name": str(row.get("func_name") or ""),
                "code": cleaned_code,
                "summary": target,
                "partition": part,
                "url": str(row.get("url") or ""),
                "_dedup_hash": _code_dedup_hash(cleaned_code),
            }
        )

    # Leak-free deduplication: test -> validation -> train
    seen_hashes: set[str] = set()
    final_splits: dict[str, list[dict[str, Any]]] = {"test": [], "validation": [], "train": []}
    for part in ("test", "validation", "train"):
        for item in buckets[part]:
            h = str(item.pop("_dedup_hash"))
            if h in seen_hashes:
                stats["duplicates_removed"] += 1
                continue
            seen_hashes.add(h)
            final_splits[part].append(item)

    stats["retained_total"] = sum(len(v) for v in final_splits.values())
    stats["train_count"] = len(final_splits["train"])
    stats["validation_count"] = len(final_splits["validation"])
    stats["test_count"] = len(final_splits["test"])
    return final_splits, stats


def run_preprocess(config_path: Path | None = None, force: bool = False) -> dict[str, Any]:
    """Read raw Parquet files from data/raw/, preprocess, and save zstd Parquet splits."""
    cfg = load_training_config(config_path)
    ds_cfg = cfg["dataset"]
    raw_dir = Path(str(ds_cfg["raw_dir"]))
    processed_dir = Path(str(ds_cfg["processed_dir"]))
    stats_file = Path(str(ds_cfg["stats_file"]))
    processed_dir.mkdir(parents=True, exist_ok=True)
    stats_file.parent.mkdir(parents=True, exist_ok=True)

    outputs = [processed_dir / f"{s}.parquet" for s in ("train", "validation", "test")]
    if not force and stats_file.is_file() and all(p.is_file() for p in outputs):
        print(f"Preprocessed files already present in {processed_dir}, skipping.")
        return json.loads(stats_file.read_text(encoding="utf-8"))  # type: ignore[no-any-return]

    parquet_files = sorted(raw_dir.rglob("*.parquet"))
    if not parquet_files:
        raise FileNotFoundError(f"No raw parquet files found in {raw_dir}. Run download_dataset first.")

    import pyarrow as pa
    import pyarrow.parquet as pq

    t0 = time.perf_counter()
    all_rows: list[dict[str, Any]] = []
    cols = ["repo", "path", "func_name", "code", "docstring", "summary", "partition", "url"]
    for pf in parquet_files:
        avail_cols = [c for c in cols if c in pq.read_schema(pf).names]
        tbl = pq.read_table(pf, columns=avail_cols)
        all_rows.extend(tbl.to_pylist())

    splits, stats = preprocess_rows(
        all_rows,
        max_code_chars=int(ds_cfg["max_code_chars"]),
        max_code_lines=int(ds_cfg["max_code_lines"]),
        min_summary_words=int(ds_cfg["min_summary_words"]),
        max_summary_words=int(ds_cfg["max_summary_words"]),
    )

    disk_bytes = 0
    schema = pa.schema(
        [
            ("repo", pa.string()),
            ("path", pa.string()),
            ("func_name", pa.string()),
            ("code", pa.string()),
            ("summary", pa.string()),
            ("partition", pa.string()),
            ("url", pa.string()),
        ]
    )
    for part_name, items in splits.items():
        out_path = processed_dir / f"{part_name}.parquet"
        tbl = pa.Table.from_pylist(items, schema=schema)
        pq.write_table(tbl, out_path, compression="zstd")
        disk_bytes += out_path.stat().st_size

    report = {
        **stats,
        "processed_size_mb": round(disk_bytes / (1024 * 1024), 2),
        "duration_seconds": round(time.perf_counter() - t0, 2),
        "generated_at": datetime.now(UTC).isoformat(),
    }
    stats_file.write_text(json.dumps(report, indent=2, ensure_ascii=False), encoding="utf-8")
    print(
        f"Preprocessed {report['raw_rows']} -> {report['retained_total']} samples "
        f"(train={report['train_count']}, valid={report['validation_count']}, test={report['test_count']}) "
        f"in {report['duration_seconds']}s."
    )
    return report


if __name__ == "__main__":
    run_preprocess()
