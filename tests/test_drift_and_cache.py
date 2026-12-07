"""Tests for SQLite DB, SHA-256 hash cache, Git incremental mode, and drift detection."""

from __future__ import annotations

from pathlib import Path

from git import Repo

from docagent.analyzers.registry import AnalyzerRegistry
from docagent.cache.database import DocAgentDatabase
from docagent.cache.git_diff import get_changed_files_since_commit, get_head_commit_sha
from docagent.cache.hash_cache import HashCache
from docagent.drift.detector import DriftCategory, DriftDetector
from docagent.generators.module_docs import enrich_modules_with_llm, generate_module_docs
from docagent.generators.openapi import generate_api_docs
from docagent.ir.models import ProjectIR
from docagent.llm.providers import MockLLMProvider
from docagent.scanner.scanner import RepositoryScanner


def _analyze_repo(root: Path) -> ProjectIR:
    files = RepositoryScanner(root).scan()
    modules = AnalyzerRegistry().analyze_many(files)
    project = ProjectIR(
        project_name="DriftTest",
        root_path=str(root),
        commit_sha=get_head_commit_sha(root),
        modules=modules,
    )
    project.sort_deterministic()
    return project


def test_drift_detects_removed_parameter_and_broken_link(tmp_path: Path) -> None:
    """Modifying a function signature (removing a documented param) triggers an error drift."""
    src_file = tmp_path / "math_ops.py"
    src_file.write_text(
        '"""Math ops."""\n\n'
        'def compute(x: int, factor: float = 1.0) -> float:\n'
        '    """Compute value."""\n'
        '    return x * factor\n',
        encoding="utf-8",
    )

    project = _analyze_repo(tmp_path)
    provider = MockLLMProvider()
    drafts = enrich_modules_with_llm(project.modules, provider=provider, lang="fr")
    generate_module_docs(project.modules, tmp_path / "docs" / "modules", drafts=drafts, lang="fr")
    generate_api_docs(project, tmp_path / "docs" / "api", lang="fr")

    # Baseline check: no errors
    detector = DriftDetector(tmp_path)
    clean_report = detector.detect(project)
    assert clean_report.error_count == 0
    assert not clean_report.has_failure()

    # Remove `factor` parameter in source without regenerating docs, and add a broken link
    src_file.write_text(
        '"""Math ops."""\n\ndef compute(x: int) -> float:\n    """Compute value."""\n    return float(x)\n',
        encoding="utf-8",
    )
    (tmp_path / "README.md").write_text("[Missing](docs/does_not_exist.md)\n", encoding="utf-8")

    updated_project = _analyze_repo(tmp_path)
    drift_report = detector.detect(updated_project)
    assert drift_report.error_count >= 2
    assert drift_report.has_failure()
    categories = {issue.category for issue in drift_report.issues}
    assert DriftCategory.STALE_PARAMETER in categories
    assert DriftCategory.BROKEN_LINK in categories
    assert (tmp_path / "docs" / ".docagent" / "drift-report.json").is_file()


def test_sqlite_db_cache_and_git_incremental_skips_unchanged_modules(tmp_path: Path) -> None:
    """Unchanged modules hit SHA-256 SQLite cache and only changed files trigger LLM calls."""
    repo = Repo.init(tmp_path)
    repo.config_writer().set_value("user", "name", "DocAgent").release()
    repo.config_writer().set_value("user", "email", "docagent@example.com").release()

    (tmp_path / "a.py").write_text(
        '"""Mod A."""\n\ndef fn_a(x: int) -> int:\n    """A."""\n    return x\n', encoding="utf-8"
    )
    (tmp_path / "b.py").write_text(
        '"""Mod B."""\n\ndef fn_b(y: int) -> int:\n    """B."""\n    return y\n', encoding="utf-8"
    )
    repo.index.add(["a.py", "b.py"])
    first_commit = repo.index.commit("initial")

    db = DocAgentDatabase(tmp_path / "docs" / ".docagent" / "docagent.db")
    cache = HashCache(tmp_path / "docs" / ".docagent", db)

    project1 = _analyze_repo(tmp_path)
    provider1 = MockLLMProvider()
    drafts1 = enrich_modules_with_llm(project1.modules, provider=provider1, lang="fr")
    for mod in project1.modules:
        cache.put_draft(mod.sha256, "fr", provider1.provider_name, provider1.model, drafts1[mod.path])
    db.upsert_project_ir(project1)
    db.record_generation_run("full", provider1.provider_name, provider1.model, first_commit.hexsha, 2, 0, 2, 100)
    cache.save_manifest(project1.modules, first_commit.hexsha)

    assert provider1.call_count == 2
    assert db.get_stats()["counts"]["modules"] == 2
    assert db.get_last_documented_commit() == first_commit.hexsha

    # Modify only b.py and commit
    (tmp_path / "b.py").write_text(
        '"""Mod B v2."""\n\ndef fn_b(y: int, z: int = 1) -> int:\n    """B2."""\n    return y + z\n', encoding="utf-8"
    )
    repo.index.add(["b.py"])
    repo.index.commit("update b")

    changed = get_changed_files_since_commit(tmp_path, db.get_last_documented_commit())
    assert changed is not None
    assert "b.py" in changed
    assert "a.py" not in changed

    scanned_changed = RepositoryScanner(tmp_path).scan(only_files=changed)
    assert [f.relative_path for f in scanned_changed] == ["b.py"]
    assert cache.get_draft(project1.modules[0].sha256, "fr") is not None

    provider2 = MockLLMProvider()
    changed_mods = AnalyzerRegistry().analyze_many(scanned_changed)
    enrich_modules_with_llm(changed_mods, provider=provider2, lang="fr")
    assert provider2.call_count == 1
