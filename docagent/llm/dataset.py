"""Structured JSONL dataset builder pairing static IR inputs with validated LLM JSON outputs."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Literal

from pydantic import BaseModel

from docagent.cache.database import DocAgentDatabase
from docagent.ir.models import ProjectIR
from docagent.llm.prompt_loader import load_prompt

DatasetTask = Literal["module_doc", "api_enrich", "architecture", "readme"]


class DatasetSample(BaseModel):
    """Single instruction-tuning / evaluation sample in JSONL format."""

    id: str
    task: DatasetTask
    lang: str
    provider: str
    model: str
    sha256: str
    system_prompt: str
    user_input: str
    assistant_output: str


def list_versioned_prompts() -> dict[str, str]:
    """Load all versioned v1 prompts for inspection in CLI and Web UI."""
    return {
        "module_doc_v1": load_prompt("module_doc", "v1"),
        "api_enrich_v1": load_prompt("api_enrich", "v1"),
        "architecture_v1": load_prompt("architecture", "v1"),
        "readme_v1": load_prompt("readme", "v1"),
        "qa_v1": load_prompt("qa", "v1"),
    }


def build_dataset_samples(
    project: ProjectIR,
    db: DocAgentDatabase,
    lang: str = "fr",
) -> list[DatasetSample]:
    """Build deterministic `(IR_JSON -> structured JSON)` dataset samples from SQLite cache."""
    mod_prompt = load_prompt("module_doc", "v1")
    cache_entries = {
        (str(entry["sha256"]), str(entry["lang"])): entry
        for entry in db.get_llm_cache_entries(limit=500)
    }

    samples: list[DatasetSample] = []
    for mod in sorted(project.modules, key=lambda m: m.path):
        entry = cache_entries.get((mod.sha256, lang))
        if entry is None:
            continue
        user_input = (
            f"TARGET_LANG={lang}\n"
            f"Document the following module strictly using only facts in IR_JSON.\n"
            f"IR_JSON: {json.dumps(mod.model_dump(mode='json'), ensure_ascii=False)}"
        )
        samples.append(
            DatasetSample(
                id=f"module::{mod.path}",
                task="module_doc",
                lang=lang,
                provider=str(entry["provider"]),
                model=str(entry["model"]),
                sha256=mod.sha256,
                system_prompt=mod_prompt,
                user_input=user_input,
                assistant_output=str(entry["draft_json"]),
            )
        )
    return samples


def export_llm_dataset(
    project: ProjectIR,
    db: DocAgentDatabase,
    output_path: Path,
    lang: str = "fr",
    dry_run: bool = False,
) -> list[DatasetSample]:
    """Export deterministic JSONL dataset to `docs/.docagent/dataset.jsonl`."""
    samples = build_dataset_samples(project, db, lang=lang)
    if not dry_run:
        output_path.parent.mkdir(parents=True, exist_ok=True)
        lines = [sample.model_dump_json() for sample in samples]
        output_path.write_text("\n".join(lines) + ("\n" if lines else ""), encoding="utf-8")
    return samples
