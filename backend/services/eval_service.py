"""Evaluation service computing endpoint precision/recall, drift accuracy, and ROUGE-L."""

from __future__ import annotations

import json
import re
from pathlib import Path
from typing import Any

from docagent.config import DocAgentConfig
from docagent.drift.detector import DriftDetector
from docagent.generators.module_docs import enrich_modules_with_llm
from docagent.llm.providers import create_provider
from docagent.pipeline import build_project_ir


def _tokenize(text: str) -> list[str]:
    """Lowercase alphanumeric tokenization for ROUGE-L computation."""
    return re.findall(r"[a-zA-Z0-9_]+", text.lower())


def compute_rouge_l(candidate: str, reference: str) -> float:
    """Compute ROUGE-L F1 score between candidate and reference text via LCS."""
    cand_tokens = _tokenize(candidate)
    ref_tokens = _tokenize(reference)
    if not cand_tokens or not ref_tokens:
        return 0.0

    m, n = len(cand_tokens), len(ref_tokens)
    dp = [0] * (n + 1)
    for i in range(1, m + 1):
        prev = 0
        for j in range(1, n + 1):
            temp = dp[j]
            if cand_tokens[i - 1] == ref_tokens[j - 1]:
                dp[j] = prev + 1
            else:
                dp[j] = max(dp[j], dp[j - 1])
            prev = temp

    lcs = dp[n]
    if lcs == 0:
        return 0.0
    precision = lcs / m
    recall = lcs / n
    return round((2 * precision * recall) / (precision + recall), 4)


def run_benchmark_evaluation(
    datasets_dir: Path,
    provider_name: str = "mock",
    model: str | None = None,
    lang: str = "en",
) -> dict[str, Any]:
    """Evaluate DocAgent across all benchmark dataset projects in `datasets_dir`."""
    if not datasets_dir.is_dir():
        raise FileNotFoundError(f"Datasets directory not found: {datasets_dir}")

    provider = create_provider(provider_name=provider_name, model=model, temperature=0.0)
    project_dirs = sorted(p for p in datasets_dir.iterdir() if p.is_dir() and (p / "expected.json").is_file())
    if not project_dirs:
        raise ValueError(f"No evaluation projects with expected.json found in {datasets_dir}")

    total_tp = 0
    total_fp = 0
    total_fn = 0
    drift_checks_passed = 0
    drift_checks_total = 0
    rouge_scores: list[float] = []
    per_project: list[dict[str, Any]] = []

    for proj_dir in project_dirs:
        expected = json.loads((proj_dir / "expected.json").read_text(encoding="utf-8"))
        cfg = DocAgentConfig(language="en" if lang == "en" else "fr")
        cfg.project.name = str(expected.get("name", proj_dir.name))
        cfg.llm.provider = provider_name  # type: ignore[assignment]
        cfg.llm.model = model

        project_ir, _ = build_project_ir(proj_dir, cfg)
        predicted_eps = {ep.id for ep in project_ir.endpoints}
        expected_eps = {str(e) for e in expected.get("expected_endpoints", [])}

        tp = len(predicted_eps & expected_eps)
        fp = len(predicted_eps - expected_eps)
        fn = len(expected_eps - predicted_eps)
        total_tp += tp
        total_fp += fp
        total_fn += fn

        # Drift evaluation
        report = DriftDetector(proj_dir, cfg.output, cfg.drift).detect(project_ir, write_report=False)
        detected_cats = {issue.category.value for issue in report.issues}
        expected_cats = {str(c) for c in expected.get("expected_drift_categories", [])}
        has_drift = bool(expected.get("has_intentional_drift", False))

        if has_drift:
            for cat in expected_cats:
                drift_checks_total += 1
                if cat in detected_cats:
                    drift_checks_passed += 1
        else:
            drift_checks_total += 1
            # Clean project without pre-existing docs has no stale/mismatch error unless broken
            error_cats = {i.category.value for i in report.issues if i.severity == "error"}
            if not (error_cats - {"missing_endpoint"}):
                drift_checks_passed += 1

        # ROUGE-L evaluation on generated module descriptions
        drafts = enrich_modules_with_llm(project_ir.modules, provider=provider, lang=lang)
        ref_descs: dict[str, str] = expected.get("reference_descriptions", {})
        proj_rouge: list[float] = []
        for mod_path, ref_text in ref_descs.items():
            draft = drafts.get(mod_path)
            cand_text = draft.overview if draft else ""
            score = compute_rouge_l(cand_text, ref_text)
            proj_rouge.append(score)
            rouge_scores.append(score)

        per_project.append(
            {
                "project": expected.get("name", proj_dir.name),
                "expected_endpoints": sorted(expected_eps),
                "predicted_endpoints": sorted(predicted_eps),
                "tp": tp,
                "fp": fp,
                "fn": fn,
                "has_intentional_drift": has_drift,
                "expected_drift_categories": sorted(expected_cats),
                "detected_drift_categories": sorted(detected_cats),
                "avg_rouge_l": round(sum(proj_rouge) / len(proj_rouge), 4) if proj_rouge else 0.0,
            }
        )

    precision = round(total_tp / (total_tp + total_fp), 4) if (total_tp + total_fp) else 1.0
    recall = round(total_tp / (total_tp + total_fn), 4) if (total_tp + total_fn) else 1.0
    f1 = round((2 * precision * recall) / (precision + recall), 4) if (precision + recall) else 0.0
    drift_acc = round(drift_checks_passed / drift_checks_total, 4) if drift_checks_total else 1.0
    avg_rouge = round(sum(rouge_scores) / len(rouge_scores), 4) if rouge_scores else 0.0

    return {
        "dataset_name": datasets_dir.name,
        "provider": provider.provider_name,
        "model": provider.model,
        "endpoint_precision": precision,
        "endpoint_recall": recall,
        "endpoint_f1": f1,
        "drift_detection_accuracy": drift_acc,
        "rouge_l": avg_rouge,
        "projects": per_project,
    }
