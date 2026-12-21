"""FastAPI backend application exposing DocAgent persistence, jobs, WebSocket streaming, and evals."""

from __future__ import annotations

import asyncio
import difflib
import json
import os
import subprocess
import sys
from collections.abc import AsyncIterator
from contextlib import asynccontextmanager
from pathlib import Path
from typing import Any

import yaml
from fastapi import Depends, FastAPI, HTTPException, WebSocket, WebSocketDisconnect
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session

from backend.db.models import Base
from backend.db.repositories import (
    DocumentRepository,
    DriftIssueRepository,
    EvalResultRepository,
    ProjectRepository,
    RunRepository,
)
from backend.db.session import get_db, get_engine, get_session_factory
from backend.schemas import (
    AskRequest,
    AskResponse,
    DashboardStatsOut,
    DocumentOut,
    DocumentSummaryOut,
    DocumentUpdate,
    DriftCheckResponse,
    DriftIssueOut,
    EstimateOut,
    EstimateRequest,
    EvalResultOut,
    EvalRunRequest,
    GenerateRequest,
    JobOut,
    ProjectCreate,
    ProjectHealthOut,
    ProjectOut,
    ProjectUpdate,
    ProviderInfoOut,
    Seq2SeqTrainRequest,
    TrainingStartRequest,
)
from backend.services.eval_service import run_benchmark_evaluation
from backend.services.job_manager import job_manager
from docagent.cache.database import DocAgentDatabase
from docagent.config import DocAgentConfig, load_config
from docagent.llm.base import estimate_project_cost
from docagent.llm.local_hf import LocalFinetunedService
from docagent.llm.local_seq2seq import LocalSeq2SeqService
from docagent.llm.prompt_loader import load_prompt
from docagent.llm.providers import create_provider
from docagent.llm.schemas import QAAnswerDraft
from docagent.pipeline import build_project_ir, run_check, run_diff


@asynccontextmanager
async def _lifespan(_app: FastAPI) -> AsyncIterator[None]:
    """Ensure database tables exist on startup."""
    engine = get_engine()
    Base.metadata.create_all(bind=engine)
    yield


app = FastAPI(
    title="DocAgent Platform API",
    version="0.1.0",
    description="Backend API orchestrating DocAgent static analysis, LLM docs, versioning, drift, and evaluations.",
    lifespan=_lifespan,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/health")
def health() -> dict[str, str]:
    """Healthcheck endpoint."""
    return {"status": "ok"}


@app.get("/providers", response_model=list[ProviderInfoOut])
def list_providers() -> list[ProviderInfoOut]:
    """List supported LLM providers and whether server-side credentials are present."""
    specs = [
        ("gemini", "gemini-2.5-flash", "GEMINI_API_KEY"),
        ("openai", "gpt-4o-mini", "OPENAI_API_KEY"),
        ("anthropic", "claude-3-5-sonnet-latest", "ANTHROPIC_API_KEY"),
        ("ollama", "llama3.1", None),
        ("seq2seq", "custom-seq2seq-transformer", None),
        ("finetuned", "qwen2.5-coder-0.5b-lora", None),
        ("mock", "mock-deterministic", None),
    ]
    out: list[ProviderInfoOut] = []
    for name, default_model, env_var in specs:
        if name == "seq2seq":
            configured = LocalSeq2SeqService.is_available()
        elif name == "finetuned":
            configured = LocalFinetunedService.is_available()
        elif env_var is None:
            configured = True
        else:
            configured = bool(os.getenv(env_var))
        out.append(
            ProviderInfoOut(
                name=name,
                default_model=default_model,
                env_var=env_var,
                configured=configured,
            )
        )
    return out


@app.get("/dashboard", response_model=DashboardStatsOut)
def get_dashboard(db: Session = Depends(get_db)) -> DashboardStatsOut:
    """Return global platform KPIs and recent runs."""
    projects = ProjectRepository(db).list_all()
    runs = RunRepository(db).list_recent(limit=10)
    doc_repo = DocumentRepository(db)
    drift_repo = DriftIssueRepository(db)
    evals = EvalResultRepository(db).list_all(limit=1)

    docs_count = sum(len(doc_repo.list_latest_by_project(p.id)) for p in projects)
    open_errors = sum(len(drift_repo.list_by_project(p.id, severity="error")) for p in projects)
    health_score = max(0, min(100, 100 - open_errors * 8))

    return DashboardStatsOut(
        projects_count=len(projects),
        runs_count=len(runs),
        documents_count=docs_count,
        open_drift_errors=open_errors,
        health_score=health_score,
        latest_eval=EvalResultOut.model_validate(evals[0]) if evals else None,
        recent_runs=[JobOut.model_validate(r) for r in runs],
    )


@app.post("/projects", response_model=ProjectOut, status_code=201)
def create_project(payload: ProjectCreate, db: Session = Depends(get_db)) -> ProjectOut:
    """Register a repository path in the DocAgent platform database."""
    resolved = str(Path(payload.root_path).resolve())
    if not Path(resolved).is_dir():
        raise HTTPException(status_code=400, detail=f"Repository root directory does not exist: {resolved}")

    repo = ProjectRepository(db)
    existing = repo.get_by_root_path(resolved)
    if existing is not None:
        raise HTTPException(status_code=409, detail="Project already registered for this root_path.")

    proj = repo.create(
        name=payload.name,
        root_path=resolved,
        description=payload.description,
        language=payload.language,
        provider=payload.provider,
        model=payload.model,
    )
    return ProjectOut.model_validate(proj)


@app.get("/projects", response_model=list[ProjectOut])
def list_projects(db: Session = Depends(get_db)) -> list[ProjectOut]:
    """List all registered projects."""
    return [ProjectOut.model_validate(p) for p in ProjectRepository(db).list_all()]


@app.get("/projects/{project_id}", response_model=ProjectOut)
def get_project(project_id: str, db: Session = Depends(get_db)) -> ProjectOut:
    """Fetch a single project by ID."""
    proj = ProjectRepository(db).get(project_id)
    if proj is None:
        raise HTTPException(status_code=404, detail="Project not found.")
    return ProjectOut.model_validate(proj)


@app.patch("/projects/{project_id}", response_model=ProjectOut)
def update_project(project_id: str, payload: ProjectUpdate, db: Session = Depends(get_db)) -> ProjectOut:
    """Update project configuration (name, language, provider, model)."""
    repo = ProjectRepository(db)
    proj = repo.get(project_id)
    if proj is None:
        raise HTTPException(status_code=404, detail="Project not found.")
    updated = repo.update_settings(
        proj,
        name=payload.name,
        description=payload.description,
        language=payload.language,
        provider=payload.provider,
        model=payload.model,
    )
    return ProjectOut.model_validate(updated)


@app.delete("/projects/{project_id}", status_code=204)
def delete_project(project_id: str, db: Session = Depends(get_db)) -> None:
    """Delete a project and all cascaded runs, documents, and drift issues."""
    repo = ProjectRepository(db)
    proj = repo.get(project_id)
    if proj is None:
        raise HTTPException(status_code=404, detail="Project not found.")
    repo.delete(proj)


@app.post("/projects/{project_id}/generate", response_model=JobOut, status_code=202)
def start_generate(
    project_id: str,
    payload: GenerateRequest,
    db: Session = Depends(get_db),
) -> JobOut:
    """Enqueue an asynchronous DocAgent documentation generation job."""
    proj = ProjectRepository(db).get(project_id)
    if proj is None:
        raise HTTPException(status_code=404, detail="Project not found.")

    run_id = job_manager.start_generation_job(
        project_id=project_id,
        mode=payload.mode,
        provider_override=payload.provider,
        model_override=payload.model,
        lang_override=payload.lang,
    )
    run = RunRepository(db).get(run_id)
    assert run is not None
    return JobOut.model_validate(run)


@app.get("/projects/{project_id}/runs", response_model=list[JobOut])
def list_project_runs(project_id: str, db: Session = Depends(get_db)) -> list[JobOut]:
    """List recent runs for a project."""
    if ProjectRepository(db).get(project_id) is None:
        raise HTTPException(status_code=404, detail="Project not found.")
    runs = RunRepository(db).list_by_project(project_id)
    return [JobOut.model_validate(r) for r in runs]


@app.get("/jobs/{job_id}", response_model=JobOut)
def get_job(job_id: str, db: Session = Depends(get_db)) -> JobOut:
    """Fetch current job status and metrics."""
    run = RunRepository(db).get(job_id)
    if run is None:
        raise HTTPException(status_code=404, detail="Job not found.")
    return JobOut.model_validate(run)


@app.websocket("/jobs/{job_id}/stream")
async def stream_job(websocket: WebSocket, job_id: str) -> None:
    """Stream real-time progress events for an asynchronous generation job."""
    await websocket.accept()
    loop = asyncio.get_running_loop()
    queue = job_manager.subscribe(job_id, loop)

    try:
        session = get_session_factory()()
        try:
            run = RunRepository(session).get(job_id)
            if run is None:
                await websocket.send_json({"error": "Job not found", "run_id": job_id})
                await websocket.close(code=1008)
                return
            initial = {
                "run_id": run.id,
                "status": run.status,
                "progress": run.progress,
                "current_step": run.current_step,
                "modules_processed": run.modules_processed,
                "tokens_used": run.tokens_used,
            }
        finally:
            session.close()

        await websocket.send_json(initial)
        if initial["status"] in {"completed", "failed"}:
            await websocket.close()
            return

        while True:
            try:
                event = await asyncio.wait_for(queue.get(), timeout=0.35)
                await websocket.send_json(event)
                if event.get("status") in {"completed", "failed"}:
                    await websocket.close()
                    break
            except TimeoutError:
                poll_session = get_session_factory()()
                try:
                    polled = RunRepository(poll_session).get(job_id)
                    if polled is not None and polled.status in {"completed", "failed"}:
                        await websocket.send_json(
                            {
                                "run_id": polled.id,
                                "status": polled.status,
                                "progress": polled.progress,
                                "current_step": polled.current_step,
                                "modules_processed": polled.modules_processed,
                                "cache_hits": polled.cache_hits,
                                "llm_calls": polled.llm_calls,
                                "tokens_used": polled.tokens_used,
                                "error_message": polled.error_message,
                            }
                        )
                        await websocket.close()
                        break
                finally:
                    poll_session.close()
    except WebSocketDisconnect:
        return
    finally:
        job_manager.unsubscribe(job_id, queue)


@app.get("/projects/{project_id}/docs", response_model=list[DocumentSummaryOut])
def list_project_docs(project_id: str, db: Session = Depends(get_db)) -> list[DocumentSummaryOut]:
    """List latest versioned documents stored for a project."""
    if ProjectRepository(db).get(project_id) is None:
        raise HTTPException(status_code=404, detail="Project not found.")
    docs = DocumentRepository(db).list_latest_by_project(project_id)
    return [DocumentSummaryOut.model_validate(d) for d in docs]


@app.get("/projects/{project_id}/doc-versions/{doc_id}", response_model=DocumentOut)
def get_project_doc_version(project_id: str, doc_id: str, db: Session = Depends(get_db)) -> DocumentOut:
    """Fetch a specific historical version of a project document."""
    if ProjectRepository(db).get(project_id) is None:
        raise HTTPException(status_code=404, detail="Project not found.")
    repo = DocumentRepository(db)
    target = repo.get_by_id(doc_id)
    if target is None or target.project_id != project_id:
        raise HTTPException(status_code=404, detail="Document version not found.")
    versions = repo.list_versions(project_id, target.path)
    return DocumentOut(
        id=target.id,
        project_id=target.project_id,
        path=target.path,
        doc_type=target.doc_type,
        version=target.version,
        sha256=target.sha256,
        created_at=target.created_at,
        content=target.content,
        versions=[DocumentSummaryOut.model_validate(v) for v in versions],
    )


@app.get("/projects/{project_id}/docs/{doc_path:path}", response_model=DocumentOut)
def get_project_doc(project_id: str, doc_path: str, db: Session = Depends(get_db)) -> DocumentOut:
    """Fetch a document's latest content and version history."""
    proj = ProjectRepository(db).get(project_id)
    if proj is None:
        raise HTTPException(status_code=404, detail="Project not found.")

    repo = DocumentRepository(db)
    latest = repo.get_latest(project_id, doc_path)
    if latest is None:
        disk_path = Path(proj.root_path).resolve() / doc_path
        if disk_path.is_file():
            latest = repo.save_version(project_id, doc_path, disk_path.read_text(encoding="utf-8"))
        else:
            raise HTTPException(status_code=404, detail=f"Document not found: {doc_path}")

    versions = repo.list_versions(project_id, doc_path)
    return DocumentOut(
        id=latest.id,
        project_id=latest.project_id,
        path=latest.path,
        doc_type=latest.doc_type,
        version=latest.version,
        sha256=latest.sha256,
        created_at=latest.created_at,
        content=latest.content,
        versions=[DocumentSummaryOut.model_validate(v) for v in versions],
    )


@app.put("/projects/{project_id}/docs/{doc_path:path}", response_model=DocumentOut)
def update_project_doc(
    project_id: str,
    doc_path: str,
    payload: DocumentUpdate,
    db: Session = Depends(get_db),
) -> DocumentOut:
    """Save a manual edit as a new document version in DB and write to disk."""
    proj = ProjectRepository(db).get(project_id)
    if proj is None:
        raise HTTPException(status_code=404, detail="Project not found.")

    root = Path(proj.root_path).resolve()
    target_file = (root / doc_path).resolve()
    if not target_file.is_relative_to(root):
        raise HTTPException(status_code=400, detail="Invalid document path.")

    target_file.parent.mkdir(parents=True, exist_ok=True)
    target_file.write_text(payload.content, encoding="utf-8")

    repo = DocumentRepository(db)
    saved = repo.save_version(project_id, doc_path, payload.content, doc_type=payload.doc_type)
    versions = repo.list_versions(project_id, doc_path)
    return DocumentOut(
        id=saved.id,
        project_id=saved.project_id,
        path=saved.path,
        doc_type=saved.doc_type,
        version=saved.version,
        sha256=saved.sha256,
        created_at=saved.created_at,
        content=saved.content,
        versions=[DocumentSummaryOut.model_validate(v) for v in versions],
    )


@app.get("/projects/{project_id}/openapi")
def get_project_openapi(project_id: str, db: Session = Depends(get_db)) -> dict[str, Any]:
    """Return parsed OpenAPI 3.1 JSON for the project."""
    proj = ProjectRepository(db).get(project_id)
    if proj is None:
        raise HTTPException(status_code=404, detail="Project not found.")

    doc = DocumentRepository(db).get_latest(project_id, "docs/api/openapi.yaml")
    raw_yaml: str | None = doc.content if doc else None
    if raw_yaml is None:
        disk_spec = Path(proj.root_path).resolve() / "docs" / "api" / "openapi.yaml"
        if disk_spec.is_file():
            raw_yaml = disk_spec.read_text(encoding="utf-8")
    if raw_yaml is None:
        return {"openapi": "3.1.0", "info": {"title": proj.name, "version": "0.1.0"}, "paths": {}}
    parsed = yaml.safe_load(raw_yaml)
    return parsed if isinstance(parsed, dict) else {}


@app.get("/projects/{project_id}/diff")
def get_project_diff(project_id: str, db: Session = Depends(get_db)) -> list[dict[str, str]]:
    """Compute proposed documentation diffs using `docagent.pipeline.run_diff`."""
    proj = ProjectRepository(db).get(project_id)
    if proj is None:
        raise HTTPException(status_code=404, detail="Project not found.")
    root = Path(proj.root_path).resolve()
    cfg = load_config(root=root)
    cfg.project.name = proj.name
    cfg.llm.provider = proj.provider  # type: ignore[assignment]
    cfg.llm.model = proj.model
    cfg.language = "en" if proj.language == "en" else "fr"

    diffs = run_diff(root, cfg)
    items: list[dict[str, str]] = []
    for abs_path, (old_txt, new_txt) in diffs.items():
        rel = abs_path.relative_to(root).as_posix() if abs_path.is_relative_to(root) else str(abs_path)
        udiff = "".join(
            difflib.unified_diff(
                old_txt.splitlines(keepends=True),
                new_txt.splitlines(keepends=True),
                fromfile=f"a/{rel}",
                tofile=f"b/{rel}",
            )
        )
        items.append({"path": rel, "diff": udiff})
    return items


@app.post("/projects/{project_id}/check", response_model=DriftCheckResponse)
def check_project_drift(project_id: str, db: Session = Depends(get_db)) -> DriftCheckResponse:
    """Run DocAgent drift detection on disk and persist issues into `drift_issues`."""
    proj = ProjectRepository(db).get(project_id)
    if proj is None:
        raise HTTPException(status_code=404, detail="Project not found.")

    root = Path(proj.root_path).resolve()
    cfg = load_config(root=root)
    cfg.project.name = proj.name
    report = run_check(root, cfg)

    drift_repo = DriftIssueRepository(db)
    stored = drift_repo.replace_for_project(
        project_id=project_id,
        issues=[
            {
                "severity": i.severity,
                "category": i.category.value,
                "target": i.target,
                "doc_file": i.doc_file,
                "message": i.message,
            }
            for i in report.issues
        ],
    )
    return DriftCheckResponse(
        project_id=project_id,
        error_count=report.error_count,
        warning_count=report.warning_count,
        info_count=report.info_count,
        issues=[DriftIssueOut.model_validate(row) for row in stored],
    )


@app.get("/projects/{project_id}/drift", response_model=list[DriftIssueOut])
def get_project_drift(
    project_id: str,
    severity: str | None = None,
    db: Session = Depends(get_db),
) -> list[DriftIssueOut]:
    """Retrieve persisted drift issues for a project, optionally filtered by severity."""
    if ProjectRepository(db).get(project_id) is None:
        raise HTTPException(status_code=404, detail="Project not found.")
    rows = DriftIssueRepository(db).list_by_project(project_id, severity=severity)
    return [DriftIssueOut.model_validate(r) for r in rows]


@app.post("/estimate", response_model=EstimateOut)
def estimate_cost(payload: EstimateRequest, db: Session = Depends(get_db)) -> EstimateOut:
    """Estimate token usage and USD cost before running LLM generation."""
    root_path = payload.root_path
    if payload.project_id:
        proj = ProjectRepository(db).get(payload.project_id)
        if proj is None:
            raise HTTPException(status_code=404, detail="Project not found.")
        root_path = proj.root_path

    if not root_path or not Path(root_path).is_dir():
        raise HTTPException(status_code=400, detail="Valid project_id or root_path is required.")

    root = Path(root_path).resolve()
    cfg: DocAgentConfig = load_config(root=root)
    project_ir, _ = build_project_ir(root, cfg)

    default_models = {
        "gemini": "gemini-2.5-flash",
        "openai": "gpt-4o-mini",
        "anthropic": "claude-3-5-sonnet-latest",
        "ollama": "llama3.1",
        "mock": "mock-deterministic",
    }
    model_name = payload.model or default_models.get(payload.provider, "gemini-2.5-flash")
    est = estimate_project_cost(
        project=project_ir,
        provider=payload.provider,
        model=model_name,
        max_tokens_per_batch=cfg.llm.max_tokens_per_batch,
    )
    return EstimateOut.model_validate(est.model_dump())


@app.post("/eval/run", response_model=EvalResultOut, status_code=201)
def run_eval(payload: EvalRunRequest, db: Session = Depends(get_db)) -> EvalResultOut:
    """Run benchmark evaluation over `datasets/` and store metrics in `eval_results`."""
    datasets_path = Path(payload.datasets_dir).resolve()
    if not datasets_path.is_dir():
        raise HTTPException(status_code=400, detail=f"Datasets directory not found: {datasets_path}")

    summary = run_benchmark_evaluation(
        datasets_dir=datasets_path,
        provider_name=payload.provider,
        model=payload.model,
        lang=payload.lang,
    )
    saved = EvalResultRepository(db).create(
        project_id=payload.project_id,
        dataset_name=str(summary["dataset_name"]),
        provider=str(summary["provider"]),
        model=str(summary["model"]),
        endpoint_precision=float(summary["endpoint_precision"]),
        endpoint_recall=float(summary["endpoint_recall"]),
        endpoint_f1=float(summary["endpoint_f1"]),
        drift_detection_accuracy=float(summary["drift_detection_accuracy"]),
        rouge_l=float(summary["rouge_l"]),
        details_json=json.dumps(summary["projects"], ensure_ascii=False),
    )
    return EvalResultOut.model_validate(saved)


@app.get("/eval", response_model=list[EvalResultOut])
def list_evals(db: Session = Depends(get_db)) -> list[EvalResultOut]:
    """List persisted evaluation runs."""
    return [EvalResultOut.model_validate(e) for e in EvalResultRepository(db).list_all()]


@app.get("/eval/{eval_id}", response_model=EvalResultOut)
def get_eval(eval_id: str, db: Session = Depends(get_db)) -> EvalResultOut:
    """Retrieve a single evaluation result by ID."""
    ev = EvalResultRepository(db).get(eval_id)
    if ev is None:
        raise HTTPException(status_code=404, detail="Evaluation result not found.")
    return EvalResultOut.model_validate(ev)


@app.get("/projects/{project_id}/health", response_model=ProjectHealthOut)
def get_project_health(project_id: str, db: Session = Depends(get_db)) -> ProjectHealthOut:
    """Compute a deterministic 0-100 documentation health score for a project."""
    proj = ProjectRepository(db).get(project_id)
    if proj is None:
        raise HTTPException(status_code=404, detail="Project not found.")

    docs = DocumentRepository(db).list_latest_by_project(project_id)
    errors = DriftIssueRepository(db).list_by_project(project_id, severity="error")
    warnings = DriftIssueRepository(db).list_by_project(project_id, severity="warning")
    has_openapi = any(d.path.endswith("openapi.yaml") for d in docs)
    has_arch = any(d.path.endswith("ARCHITECTURE.md") for d in docs)

    score = 100
    if not docs:
        score -= 35
    if not has_openapi:
        score -= 10
    if not has_arch:
        score -= 10
    score -= len(errors) * 12
    score -= len(warnings) * 3
    score = max(0, min(100, score))

    return ProjectHealthOut(
        project_id=project_id,
        score=score,
        documents_count=len(docs),
        error_count=len(errors),
        warning_count=len(warnings),
        has_openapi=has_openapi,
        has_architecture=has_arch,
    )


@app.post("/projects/{project_id}/ask", response_model=AskResponse)
def ask_project_assistant(
    project_id: str,
    payload: AskRequest,
    db: Session = Depends(get_db),
) -> AskResponse:
    """Answer a developer question strictly grounded in the project's IR/SQLite index."""
    proj = ProjectRepository(db).get(project_id)
    if proj is None:
        raise HTTPException(status_code=404, detail="Project not found.")

    root = Path(proj.root_path).resolve()
    cfg = load_config(root=root)
    db_file = root / cfg.output.database_file

    if db_file.is_file():
        ctx = DocAgentDatabase(db_file).retrieve_qa_context(payload.question)
    else:
        project_ir, _ = build_project_ir(root, cfg)
        ctx = {
            "counts": {
                "modules": len(project_ir.modules),
                "symbols": sum(len(m.symbols) for m in project_ir.modules),
                "endpoints": len(project_ir.endpoints),
                "schemas": len(project_ir.schemas),
            },
            "matching_modules": [
                {"path": m.path, "language": m.language.value, "layer": m.layer.value}
                for m in project_ir.modules[:10]
            ],
            "matching_symbols": [
                {"module_path": m.path, "qualified_name": s.qualified_name, "signature": s.signature}
                for m in project_ir.modules
                for s in m.symbols[:5]
            ][:15],
            "matching_endpoints": [
                {"method": e.method.value, "path": e.path, "handler_name": e.handler_name}
                for e in project_ir.endpoints[:10]
            ],
            "matching_schemas": [
                {"name": sc.name, "module_path": sc.module_path, "kind": sc.kind}
                for sc in project_ir.schemas.values()
            ][:10],
        }

    eff_provider = payload.provider or proj.provider
    eff_model = payload.model if payload.model is not None else proj.model
    eff_lang = payload.lang or proj.language

    provider = create_provider(
        provider_name=eff_provider,
        model=eff_model,
        temperature=0.0,
    )
    sys_prompt = load_prompt("qa", "v1")
    usr_prompt = (
        f"TARGET_LANG={eff_lang}\n"
        f"QUESTION: {payload.question}\n"
        f"CONTEXT_JSON: {json.dumps(ctx, ensure_ascii=False)}"
    )
    draft, resp = provider.generate_structured(sys_prompt, usr_prompt, QAAnswerDraft)
    return AskResponse(
        answer=draft.answer,
        cited_modules=draft.cited_modules,
        cited_symbols=draft.cited_symbols,
        confidence=draft.confidence,
        provider=resp.provider,
        model=resp.model,
        tokens=resp.input_tokens + resp.output_tokens,
    )


_ACTIVE_TRAINING_PROC: subprocess.Popen[bytes] | None = None


def _read_json_file(path: Path) -> dict[str, Any] | None:
    if not path.is_file():
        return None
    try:
        loaded = json.loads(path.read_text(encoding="utf-8"))
        return loaded if isinstance(loaded, dict) else None
    except Exception:
        return None


@app.get("/training/overview")
def get_training_overview() -> dict[str, Any]:
    """Return preprocessed CodeSearchNet dataset stats, LoRA training status, and eval comparison."""
    global _ACTIVE_TRAINING_PROC
    running = _ACTIVE_TRAINING_PROC is not None and _ACTIVE_TRAINING_PROC.poll() is None
    if not running:
        _ACTIVE_TRAINING_PROC = None

    model_card = _read_json_file(Path("models/finetuned/model_card.json"))
    seq2seq_card = _read_json_file(Path("models/seq2seq/model_card.json"))
    return {
        "running": running,
        "adapter_available": LocalFinetunedService.is_available(),
        "model_card": model_card,
        "dataset_stats": _read_json_file(Path("reports/dataset_statistics.json")),
        "status": _read_json_file(Path("training/logs/status.json")),
        "training_summary": _read_json_file(Path("reports/training_summary.json")),
        "lora_evaluation": _read_json_file(Path("reports/lora_evaluation.json")),
        "seq2seq_available": LocalSeq2SeqService.is_available(),
        "seq2seq_model_card": seq2seq_card,
        "seq2seq_status": _read_json_file(Path("training/logs/seq2seq_status.json")),
        "seq2seq_training_summary": _read_json_file(Path("reports/seq2seq_training_summary.json")),
        "seq2seq_evaluation": _read_json_file(Path("reports/seq2seq_evaluation.json")),
    }


@app.post("/training/start", status_code=202)
def start_lora_training(payload: TrainingStartRequest) -> dict[str, Any]:
    """Launch LoRA fine-tuning in a separate Python process if none is active."""
    global _ACTIVE_TRAINING_PROC
    if _ACTIVE_TRAINING_PROC is not None and _ACTIVE_TRAINING_PROC.poll() is None:
        raise HTTPException(status_code=409, detail="A training or evaluation job is already running.")

    cmd = [
        sys.executable,
        "-m",
        "training.scripts.train_lora",
        "--max-samples",
        str(payload.max_train_samples),
        "--eval-samples",
        str(payload.max_eval_samples),
        "--epochs",
        str(payload.epochs),
    ]
    if not payload.promote:
        cmd.append("--no-promote")
    _ACTIVE_TRAINING_PROC = subprocess.Popen(cmd)
    return {"started": True, "pid": _ACTIVE_TRAINING_PROC.pid, "command": " ".join(cmd)}


@app.post("/training/evaluate", status_code=202)
def start_lora_evaluation(max_samples: int = 50) -> dict[str, Any]:
    """Launch controlled Base vs LoRA Fine-Tuned evaluation in a separate process."""
    global _ACTIVE_TRAINING_PROC
    if _ACTIVE_TRAINING_PROC is not None and _ACTIVE_TRAINING_PROC.poll() is None:
        raise HTTPException(status_code=409, detail="A training or evaluation job is already running.")

    cmd = [sys.executable, "-m", "training.scripts.evaluate_lora", "--max-samples", str(max(5, min(500, max_samples)))]
    _ACTIVE_TRAINING_PROC = subprocess.Popen(cmd)
    return {"started": True, "pid": _ACTIVE_TRAINING_PROC.pid, "command": " ".join(cmd)}


@app.post("/training/seq2seq/start", status_code=202)
def start_seq2seq_training(payload: Seq2SeqTrainRequest) -> dict[str, Any]:
    """Launch from-scratch Seq2Seq Transformer training in a separate Python process."""
    global _ACTIVE_TRAINING_PROC
    if _ACTIVE_TRAINING_PROC is not None and _ACTIVE_TRAINING_PROC.poll() is None:
        raise HTTPException(status_code=409, detail="A training or evaluation job is already running.")

    cmd = [
        sys.executable,
        "-m",
        "training.scripts.train_seq2seq",
        "--max-samples",
        str(payload.max_train_samples),
        "--val-samples",
        str(payload.max_val_samples),
        "--epochs",
        str(payload.epochs),
    ]
    _ACTIVE_TRAINING_PROC = subprocess.Popen(cmd)
    return {"started": True, "pid": _ACTIVE_TRAINING_PROC.pid, "command": " ".join(cmd)}


@app.post("/training/seq2seq/evaluate", status_code=202)
def start_seq2seq_evaluation(max_samples: int = 100) -> dict[str, Any]:
    """Launch evaluation of the custom from-scratch Seq2Seq Transformer vs random baseline."""
    global _ACTIVE_TRAINING_PROC
    if _ACTIVE_TRAINING_PROC is not None and _ACTIVE_TRAINING_PROC.poll() is None:
        raise HTTPException(status_code=409, detail="A training or evaluation job is already running.")

    cmd = [
        sys.executable,
        "-m",
        "training.scripts.evaluate_seq2seq",
        "--max-samples",
        str(max(10, min(1000, max_samples))),
    ]
    _ACTIVE_TRAINING_PROC = subprocess.Popen(cmd)
    return {"started": True, "pid": _ACTIVE_TRAINING_PROC.pid, "command": " ".join(cmd)}
