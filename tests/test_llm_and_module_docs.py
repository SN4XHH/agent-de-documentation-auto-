"""Unit tests for LLMProvider, retry on invalid JSON, cost estimation, and module docs."""

from __future__ import annotations

from pathlib import Path

import pytest

from docagent.analyzers.registry import AnalyzerRegistry
from docagent.generators.module_docs import enrich_modules_with_llm, generate_module_docs
from docagent.ir.models import Language, ProjectIR
from docagent.llm.base import StructuredOutputError, batch_modules_by_tokens, estimate_project_cost
from docagent.llm.providers import MockLLMProvider
from docagent.llm.schemas import ModuleDocDraft
from docagent.scanner.scanner import ScannedFile, compute_sha256


def _sample_module(tmp_path: Path, name: str = "calc.py") -> object:
    code = '''"""Math helpers."""

def add(a: int, b: int = 0) -> int:
    """Add two integers."""
    return a + b
'''
    p = tmp_path / name
    p.write_text(code, encoding="utf-8")
    sf = ScannedFile(
        absolute_path=p,
        relative_path=name,
        language=Language.PYTHON,
        sha256=compute_sha256(code.encode("utf-8")),
        size_bytes=len(code),
    )
    return AnalyzerRegistry().analyze(sf)


def test_mock_llm_provider_retry_on_invalid_json() -> None:
    """LLMProvider.generate_structured retries invalid JSON and validates Pydantic output."""
    provider = MockLLMProvider(
        scripted_responses=[
            "not valid json at all",
            '{"module_path": "calc.py", "overview": "Recovered", "key_concepts": [], "symbols": []}',
        ],
        max_retries=3,
    )
    draft, _ = provider.generate_structured("system", "user", ModuleDocDraft)
    assert draft.module_path == "calc.py"
    assert draft.overview == "Recovered"
    assert provider.call_count == 2


def test_mock_llm_provider_exhausts_retries() -> None:
    """LLMProvider raises StructuredOutputError when retries are exhausted."""
    provider = MockLLMProvider(scripted_responses=["bad1", "bad2"], max_retries=2)
    with pytest.raises(StructuredOutputError):
        provider.generate_structured("system", "user", ModuleDocDraft)


def test_module_docs_generation_and_cost_estimate(tmp_path: Path) -> None:
    """Module docs generation produces deterministic Markdown grounded in IR."""
    mod = _sample_module(tmp_path)
    from docagent.ir.models import ModuleIR

    assert isinstance(mod, ModuleIR)
    project = ProjectIR(project_name="Demo", root_path=str(tmp_path), modules=[mod])
    est = estimate_project_cost(project, provider="gemini", model="gemini-2.5-flash")
    assert est.modules_count == 1
    assert est.estimated_input_tokens > 0
    assert est.estimated_cost_usd >= 0.0

    batches = batch_modules_by_tokens([mod], max_tokens_per_batch=6000)
    assert len(batches) == 1

    provider = MockLLMProvider()
    drafts = enrich_modules_with_llm([mod], provider=provider, lang="fr")
    out = generate_module_docs([mod], tmp_path / "docs" / "modules", drafts=drafts, lang="fr")
    md_path = tmp_path / "docs" / "modules" / "calc.md"
    assert md_path in out
    assert md_path.is_file()
    text = md_path.read_text(encoding="utf-8")
    assert "def add(a: int, b: int = 0) -> int" in text
    assert "`a`" in text
