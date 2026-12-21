"""Download and verify CodeSearchNet-Python Parquet files into data/raw/ with caching."""

from __future__ import annotations

import json
import os
import time
from datetime import UTC, datetime
from pathlib import Path
from typing import Any

os.environ.setdefault("HF_HUB_DISABLE_XET", "1")

import pyarrow.parquet as pq
from huggingface_hub import snapshot_download

from training.scripts.config_loader import load_training_config

REQUIRED_COLUMNS = {"code", "docstring", "summary", "partition"}


def _manifest_is_valid(manifest_path: Path, raw_dir: Path) -> bool:
    if not manifest_path.is_file():
        return False
    try:
        data = json.loads(manifest_path.read_text(encoding="utf-8"))
        files = data.get("files", [])
        if not files:
            return False
        for item in files:
            fpath = raw_dir / str(item["relative_path"])
            if not fpath.is_file() or fpath.stat().st_size != int(item["size_bytes"]):
                return False
        return True
    except Exception:
        return False


def download_dataset(config_path: Path | None = None, force: bool = False) -> dict[str, Any]:
    """Download Parquet files once and verify schema/row counts."""
    cfg = load_training_config(config_path)
    ds_cfg = cfg["dataset"]
    repo_id = str(ds_cfg["hf_repo_id"])
    raw_dir = Path(str(ds_cfg["raw_dir"]))
    raw_dir.mkdir(parents=True, exist_ok=True)
    manifest_path = raw_dir / "download_manifest.json"

    if not force and _manifest_is_valid(manifest_path, raw_dir):
        print(f"Dataset cache valid in {raw_dir}, skipping network download.")
        return json.loads(manifest_path.read_text(encoding="utf-8"))  # type: ignore[no-any-return]

    t0 = time.perf_counter()
    last_err: Exception | None = None
    for attempt in range(1, 5):
        try:
            print(f"Downloading {repo_id} (attempt {attempt}/4)...")
            snapshot_download(
                repo_id=repo_id,
                repo_type="dataset",
                allow_patterns=["*.parquet"],
                local_dir=str(raw_dir),
                max_workers=1,
            )
            last_err = None
            break
        except Exception as exc:
            last_err = exc
            wait_s = min(30, 2**attempt)
            print(f"Download attempt {attempt} failed: {exc}. Retrying in {wait_s}s...")
            time.sleep(wait_s)

    if last_err is not None:
        raise RuntimeError(f"Failed to download {repo_id} after 4 attempts: {last_err}")

    parquet_files = sorted(raw_dir.rglob("*.parquet"))
    if not parquet_files:
        raise FileNotFoundError(f"No parquet files found under {raw_dir}")

    file_records: list[dict[str, Any]] = []
    total_rows = 0
    for pf in parquet_files:
        table_meta = pq.read_metadata(pf)
        schema_names = set(pq.read_schema(pf).names)
        missing = REQUIRED_COLUMNS - schema_names
        if missing:
            raise ValueError(f"Parquet {pf.name} missing required columns: {sorted(missing)}")
        rows = int(table_meta.num_rows)
        total_rows += rows
        file_records.append(
            {
                "relative_path": pf.relative_to(raw_dir).as_posix(),
                "size_bytes": pf.stat().st_size,
                "num_rows": rows,
            }
        )

    manifest = {
        "repo_id": repo_id,
        "downloaded_at": datetime.now(UTC).isoformat(),
        "duration_seconds": round(time.perf_counter() - t0, 2),
        "total_rows": total_rows,
        "total_size_mb": round(sum(r["size_bytes"] for r in file_records) / (1024 * 1024), 2),
        "files": file_records,
    }
    manifest_path.write_text(json.dumps(manifest, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"Downloaded {total_rows} rows across {len(file_records)} Parquet files in {manifest['duration_seconds']}s.")
    return manifest


if __name__ == "__main__":
    download_dataset()
