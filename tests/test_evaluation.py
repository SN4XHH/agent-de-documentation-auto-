"""Unit tests for evaluation service (precision, recall, drift accuracy, and ROUGE-L)."""

from __future__ import annotations

from pathlib import Path

from backend.services.eval_service import compute_rouge_l, run_benchmark_evaluation


def test_rouge_l_computation() -> None:
    """ROUGE-L computes expected LCS F1 scores."""
    assert compute_rouge_l("FastAPI order management endpoints", "FastAPI order management endpoints") == 1.0
    assert compute_rouge_l("", "reference") == 0.0
    score = compute_rouge_l(
        "Pydantic models OrderCreate and OrderOut for customer orders.",
        "Pydantic models OrderCreate and OrderOut defining customer order payloads and responses.",
    )
    assert 0.5 < score < 1.0


def test_benchmark_evaluation_over_datasets() -> None:
    """Benchmark evaluation scores endpoint precision/recall, drift accuracy, and ROUGE-L on 3 datasets."""
    summary = run_benchmark_evaluation(Path("datasets"), provider_name="mock", lang="en")
    assert len(summary["projects"]) == 8
    assert summary["endpoint_precision"] == 1.0
    assert summary["endpoint_recall"] == 1.0
    assert summary["endpoint_f1"] == 1.0
    assert summary["drift_detection_accuracy"] == 1.0
    assert summary["rouge_l"] > 0.1
