"""Core orchestration pipeline connecting scanner, analyzers, cache, LLM, generators, DB, and drift."""

from __future__ import annotations

import json
from dataclasses import dataclass, field
from pathlib import Path

from docagent.analyzers.registry import AnalyzerRegistry
from docagent.cache.database import DocAgentDatabase
from docagent.cache.git_diff import get_changed_files_since_commit, get_head_commit_sha
from docagent.cache.hash_cache import HashCache
from docagent.config import DocAgentConfig
from docagent.drift.detector import DriftDetector, DriftReport
from docagent.extractors.api.registry import APIExtractorRegistry
from docagent.generators.architecture import generate_architecture_doc
from docagent.generators.module_docs import (
    enrich_modules_with_llm,
    generate_module_docs,
    module_doc_relative_path,
)
from docagent.generators.openapi import generate_api_docs
from docagent.generators.portal import generate_portal_html
from docagent.generators.readme import generate_readme
from docagent.ir.models import DependencyIR, EndpointIR, LayerKind, ModuleIR, ProjectIR, SchemaIR
from docagent.llm.base import CostEstimate, LLMProvider, estimate_project_cost
from docagent.llm.dataset import DatasetSample, export_llm_dataset
from docagent.llm.prompt_loader import load_prompt
from docagent.llm.providers import create_provider
from docagent.llm.schemas import ApiEnrichDraft, ModuleDocDraft
from docagent.scanner.scanner import RepositoryScanner, ScannedFile


@dataclass
class PipelineResult:
    """Result returned by `run_generate` including artifacts, stats, and drift report."""

    project: ProjectIR
    generated_files: dict[Path, str] = field(default_factory=dict)
    drift_report: DriftReport | None = None
    cost_estimate: CostEstimate | None = None
    cache_hits: int = 0
    llm_calls: int = 0
    tokens_used: int = 0


def build_project_ir(root: Path, config: DocAgentConfig) -> tuple[ProjectIR, list[ScannedFile]]:
    """Scan repository, analyze all source files, and extract API endpoints deterministically."""
    scanner = RepositoryScanner(root, config.scanner)
    scanned_files = scanner.scan()

    analyzer_registry = AnalyzerRegistry()
    api_registry = APIExtractorRegistry()

    modules: list[ModuleIR] = []
    schemas: dict[str, SchemaIR] = {}
    endpoints: list[EndpointIR] = []
    dependencies: list[DependencyIR] = []
    layers: dict[LayerKind, list[str]] = {}

    for sf in scanned_files:
        mod = analyzer_registry.analyze(sf)
        try:
            raw_source = sf.absolute_path.read_text(encoding="utf-8", errors="replace")
        except OSError:
            raw_source = ""
        api_registry.extract_for_module(mod, raw_source)

        modules.append(mod)
        for sc in mod.schemas:
            schemas[sc.name] = sc
        endpoints.extend(mod.endpoints)
        dependencies.extend(mod.dependencies)
        layers.setdefault(mod.layer, []).append(mod.path)

    project = ProjectIR(
        project_name=config.project.name,
        root_path=str(root.resolve()),
        commit_sha=get_head_commit_sha(root),
        modules=modules,
        schemas=schemas,
        endpoints=endpoints,
        dependencies=dependencies,
        layers=layers,
    )
    project.sort_deterministic()
    return project, scanned_files


def _resolve_provider(config: DocAgentConfig) -> LLMProvider | None:
    """Instantiate configured LLMProvider if LLM generation is enabled."""
    if not config.llm.enabled:
        return None
    return create_provider(
        provider_name=config.llm.provider,
        model=config.llm.model,
        temperature=config.llm.temperature,
        requests_per_minute=config.llm.requests_per_minute,
        max_retries=config.llm.max_retries,
        timeout_seconds=config.llm.timeout_seconds,
    )


def _enrich_api_descriptions(
    project: ProjectIR,
    provider: LLMProvider | None,
    lang: str,
) -> dict[str, str]:
    """Use LLMProvider to enrich endpoint descriptions strictly from EndpointIR."""
    if provider is None or not project.endpoints:
        return {}
    payload = {"endpoints": [ep.model_dump(mode="json") for ep in project.endpoints]}
    system_prompt = load_prompt("api_enrich", version="v1")
    user_prompt = (
        f"TARGET_LANG={lang}\n"
        f"Write concise endpoint summaries and descriptions strictly from IR_JSON.\n"
        f"IR_JSON: {json.dumps(payload, ensure_ascii=False)}"
    )
    draft, _ = provider.generate_structured(
        system_prompt=system_prompt,
        user_prompt=user_prompt,
        response_model=ApiEnrichDraft,
    )
    return {item.endpoint_id: item.description for item in draft.endpoints}


def run_generate(
    root: Path,
    config: DocAgentConfig,
    incremental: bool = False,
    dry_run: bool = False,
    estimate_only: bool = False,
) -> PipelineResult:
    """Run the full or incremental documentation generation pipeline."""
    project, scanned_files = build_project_ir(root, config)
    db_path = root / config.output.database_file
    cache_dir = root / config.output.cache_dir

    db = DocAgentDatabase(db_path) if not dry_run else None
    cache = HashCache(cache_dir, db) if db is not None else None
    # Read-only cache lookup even during dry-run if DB already exists
    readonly_db = DocAgentDatabase(db_path) if dry_run and db_path.is_file() else db

    lang = config.language
    changed_git_paths: set[str] | None = None
    if incremental and readonly_db is not None:
        last_commit = readonly_db.get_last_documented_commit()
        changed_git_paths = get_changed_files_since_commit(root, last_commit)

    modules_to_llm: list[ModuleIR] = []
    cached_drafts: dict[str, ModuleDocDraft] = {}
    cache_hits = 0

    for mod in project.modules:
        cached = readonly_db.get_cached_module_draft(mod.sha256, lang) if readonly_db else None
        if incremental:
            is_git_changed = changed_git_paths is None or mod.path in changed_git_paths
            if cached is not None and not is_git_changed:
                cached_drafts[mod.path] = cached
                cache_hits += 1
                continue
        if cached is not None:
            cached_drafts[mod.path] = cached
            cache_hits += 1
            continue
        modules_to_llm.append(mod)

    provider = _resolve_provider(config)
    model_name = provider.model if provider is not None else (config.llm.model or "none")
    cost_est = estimate_project_cost(
        project=project,
        provider=config.llm.provider,
        model=model_name,
        max_tokens_per_batch=config.llm.max_tokens_per_batch,
        modules_to_process=modules_to_llm,
    )

    if estimate_only:
        return PipelineResult(
            project=project,
            cost_estimate=cost_est,
            cache_hits=cache_hits,
        )

    if provider is not None and modules_to_llm:
        new_drafts = enrich_modules_with_llm(
            modules_to_llm,
            provider=provider,
            lang=lang,
            max_tokens_per_batch=config.llm.max_tokens_per_batch,
        )
        for mod in modules_to_llm:
            draft = new_drafts.get(mod.path)
            if draft is not None:
                cached_drafts[mod.path] = draft
                if cache is not None and not dry_run:
                    cache.put_draft(mod.sha256, lang, provider.provider_name, provider.model, draft)

    endpoint_descs = _enrich_api_descriptions(project, provider, lang=lang)

    generated: dict[Path, str] = {}
    modules_out_dir = root / config.output.modules_dir
    generated.update(
        generate_module_docs(
            project.modules,
            output_dir=modules_out_dir,
            drafts=cached_drafts,
            lang=lang,
            dry_run=dry_run,
        )
    )

    api_out_dir = root / config.output.api_dir
    generated.update(
        generate_api_docs(
            project,
            output_dir=api_out_dir,
            lang=lang,
            endpoint_descriptions=endpoint_descs,
            dry_run=dry_run,
        )
    )

    arch_path = root / config.output.architecture_file
    generated[arch_path] = generate_architecture_doc(
        project,
        output_path=arch_path,
        provider=provider,
        lang=lang,
        dry_run=dry_run,
    )

    readme_path = root / config.output.readme_file
    generated[readme_path] = generate_readme(
        project,
        readme_path=readme_path,
        provider=provider,
        lang=lang,
        dry_run=dry_run,
    )

    detector = DriftDetector(root, config.output, config.drift)
    drift_report = detector.detect(project, write_report=not dry_run)

    tokens_used = (provider.total_input_tokens + provider.total_output_tokens) if provider else 0
    llm_calls = provider.call_count if provider else 0

    table_previews: dict[str, list[dict[str, object]]] = {}
    llm_drafts: list[dict[str, object]] = []
    dataset_samples: list[DatasetSample] = []

    if db is not None and cache is not None and not dry_run:
        db.upsert_project_ir(project)
        db.record_generation_run(
            mode="incremental" if incremental else "full",
            provider=config.llm.provider,
            model=model_name,
            commit_sha=project.commit_sha,
            modules_processed=len(project.modules),
            cache_hits=cache_hits,
            llm_calls=llm_calls,
            tokens_used=tokens_used,
        )
        db.record_drift_run(
            commit_sha=project.commit_sha,
            error_count=drift_report.error_count,
            warning_count=drift_report.warning_count,
            info_count=drift_report.info_count,
            report_json=drift_report.model_dump_json(),
        )
        cache.save_manifest(project.modules, project.commit_sha)
        dataset_path = root / config.output.dataset_file
        dataset_samples = export_llm_dataset(
            project, db, output_path=dataset_path, lang=lang, dry_run=False
        )
        db_stats = db.get_stats()
        table_previews = db.get_table_previews()
        llm_drafts = db.get_llm_cache_entries()
    else:
        db_stats = {
            "counts": {
                "modules": len(project.modules),
                "symbols": sum(len(m.symbols) for m in project.modules),
                "endpoints": len(project.endpoints),
                "schemas": len(project.schemas),
                "llm_cache": cache_hits,
            },
            "recent_runs": [],
        }

    llm_info = {
        "provider": config.llm.provider,
        "model": model_name,
        "temperature": config.llm.temperature,
        "max_retries": config.llm.max_retries,
        "max_tokens_per_batch": config.llm.max_tokens_per_batch,
    }

    portal_path = root / config.output.portal_file
    generated[portal_path] = generate_portal_html(
        project=project,
        drift_report=drift_report,
        db_stats=db_stats,
        output_path=portal_path,
        lang=lang,
        dry_run=dry_run,
        llm_info=llm_info,
        cost_estimate=cost_est,
        table_previews=table_previews,
        llm_drafts=llm_drafts,
        dataset_samples=dataset_samples,
    )

    return PipelineResult(
        project=project,
        generated_files=generated,
        drift_report=drift_report,
        cost_estimate=cost_est,
        cache_hits=cache_hits,
        llm_calls=llm_calls,
        tokens_used=tokens_used,
    )


def run_check(root: Path, config: DocAgentConfig) -> DriftReport:
    """Detect code-to-documentation drift without modifying documentation files."""
    project, _ = build_project_ir(root, config)
    detector = DriftDetector(root, config.output, config.drift)
    report = detector.detect(project, write_report=False)

    db_path = root / config.output.database_file
    if db_path.is_file():
        db = DocAgentDatabase(db_path)
        db.record_drift_run(
            commit_sha=project.commit_sha,
            error_count=report.error_count,
            warning_count=report.warning_count,
            info_count=report.info_count,
            report_json=report.model_dump_json(),
        )
    return report


def run_diff(
    root: Path,
    config: DocAgentConfig,
) -> dict[Path, tuple[str, str]]:
    """Compute `{path: (old_content, new_content)}` for all proposed documentation updates."""
    result = run_generate(root, config, incremental=False, dry_run=True)
    diffs: dict[Path, tuple[str, str]] = {}
    for path, new_content in sorted(result.generated_files.items(), key=lambda kv: str(kv[0])):
        old_content = path.read_text(encoding="utf-8") if path.is_file() else ""
        if old_content != new_content:
            diffs[path] = (old_content, new_content)
    return diffs


__all__ = [
    "PipelineResult",
    "build_project_ir",
    "module_doc_relative_path",
    "run_check",
    "run_diff",
    "run_generate",
]
