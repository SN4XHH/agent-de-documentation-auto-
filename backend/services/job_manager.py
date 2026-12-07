"""Asynchronous background job runner with live WebSocket progress streaming."""

from __future__ import annotations

import asyncio
import threading
from pathlib import Path
from typing import Any

from backend.db.repositories import (
    DocumentRepository,
    DriftIssueRepository,
    ProjectRepository,
    RunRepository,
)
from backend.db.session import get_session_factory
from docagent.config import DocAgentConfig, load_config
from docagent.pipeline import run_generate


def _infer_doc_type(rel_path: str) -> str:
    """Classify generated documentation path into a clean document type label."""
    if rel_path.endswith("openapi.yaml"):
        return "openapi"
    if rel_path.endswith("ARCHITECTURE.md"):
        return "architecture"
    if rel_path.endswith("README.md") and "/" not in rel_path:
        return "readme"
    if rel_path.endswith("index.html"):
        return "portal"
    if "/api/" in rel_path:
        return "api_doc"
    return "module"


class JobManager:
    """Coordinates background DocAgent runs and pushes progress frames to WS subscribers."""

    def __init__(self) -> None:
        self._lock = threading.Lock()
        self._subscribers: dict[str, list[tuple[asyncio.AbstractEventLoop, asyncio.Queue[dict[str, Any]]]]] = {}

    def subscribe(self, run_id: str, loop: asyncio.AbstractEventLoop) -> asyncio.Queue[dict[str, Any]]:
        """Register an asyncio queue to receive live progress events for `run_id`."""
        queue: asyncio.Queue[dict[str, Any]] = asyncio.Queue()
        with self._lock:
            self._subscribers.setdefault(run_id, []).append((loop, queue))
        return queue

    def unsubscribe(self, run_id: str, queue: asyncio.Queue[dict[str, Any]]) -> None:
        """Remove a subscriber queue when a WebSocket disconnects."""
        with self._lock:
            subs = self._subscribers.get(run_id, [])
            self._subscribers[run_id] = [(lp, q) for lp, q in subs if q is not queue]

    def _emit(self, run_id: str, event: dict[str, Any]) -> None:
        with self._lock:
            subs = list(self._subscribers.get(run_id, []))
        for loop, queue in subs:
            if not loop.is_closed():
                loop.call_soon_threadsafe(queue.put_nowait, event)

    def start_generation_job(
        self,
        *,
        project_id: str,
        mode: str = "full",
        provider_override: str | None = None,
        model_override: str | None = None,
        lang_override: str | None = None,
    ) -> str:
        """Create a pending RunORM and execute DocAgent generation in a background thread."""
        session = get_session_factory()()
        try:
            proj = ProjectRepository(session).get(project_id)
            if proj is None:
                raise ValueError(f"Project not found: {project_id}")

            eff_provider = provider_override or proj.provider
            eff_model = model_override if model_override is not None else proj.model
            eff_lang = lang_override or proj.language

            run = RunRepository(session).create(
                project_id=project_id,
                mode=mode,
                provider=eff_provider,
                model=eff_model,
                status="pending",
            )
            run_id = run.id
        finally:
            session.close()

        worker = threading.Thread(
            target=self._execute_run,
            kwargs={
                "run_id": run_id,
                "project_id": project_id,
                "mode": mode,
                "eff_provider": eff_provider,
                "eff_model": eff_model,
                "eff_lang": eff_lang,
            },
            daemon=True,
        )
        worker.start()
        return run_id

    def _execute_run(
        self,
        *,
        run_id: str,
        project_id: str,
        mode: str,
        eff_provider: str,
        eff_model: str | None,
        eff_lang: str,
    ) -> None:
        session = get_session_factory()()
        run_repo = RunRepository(session)
        doc_repo = DocumentRepository(session)
        drift_repo = DriftIssueRepository(session)
        try:
            proj = ProjectRepository(session).get(project_id)
            if proj is None:
                run_repo.update_progress(run_id, status="failed", error_message="Project deleted", finished=True)
                return

            root = Path(proj.root_path).resolve()
            config: DocAgentConfig = load_config(root=root)
            config.project.name = proj.name
            config.llm.provider = eff_provider  # type: ignore[assignment]
            config.llm.model = eff_model
            config.language = "en" if eff_lang == "en" else "fr"

            self._push_progress(run_repo, run_id, "running", 15, "scanning_repository")
            self._push_progress(run_repo, run_id, "running", 40, "analyzing_and_generating_docs")

            result = run_generate(
                root=root,
                config=config,
                incremental=(mode == "incremental"),
                dry_run=False,
                estimate_only=False,
            )

            self._push_progress(run_repo, run_id, "running", 80, "persisting_documents_and_drift")
            for abs_path, content in sorted(result.generated_files.items(), key=lambda kv: str(kv[0])):
                rel = abs_path.relative_to(root).as_posix() if abs_path.is_relative_to(root) else abs_path.name
                doc_repo.save_version(
                    project_id=project_id,
                    path=rel,
                    content=content,
                    doc_type=_infer_doc_type(rel),
                )

            if result.drift_report is not None:
                drift_repo.replace_for_project(
                    project_id=project_id,
                    issues=[
                        {
                            "severity": i.severity,
                            "category": i.category.value,
                            "target": i.target,
                            "doc_file": i.doc_file,
                            "message": i.message,
                        }
                        for i in result.drift_report.issues
                    ],
                    run_id=run_id,
                )

            est_cost = result.cost_estimate.estimated_cost_usd if result.cost_estimate else 0.0
            run_repo.update_progress(
                run_id,
                status="completed",
                progress=100,
                current_step="completed",
                modules_processed=len(result.project.modules),
                cache_hits=result.cache_hits,
                llm_calls=result.llm_calls,
                tokens_used=result.tokens_used,
                estimated_cost_usd=est_cost,
                finished=True,
            )
            self._emit(
                run_id,
                {
                    "run_id": run_id,
                    "status": "completed",
                    "progress": 100,
                    "current_step": "completed",
                    "modules_processed": len(result.project.modules),
                    "cache_hits": result.cache_hits,
                    "llm_calls": result.llm_calls,
                    "tokens_used": result.tokens_used,
                },
            )
        except Exception as exc:
            run_repo.update_progress(
                run_id,
                status="failed",
                current_step="failed",
                error_message=str(exc),
                finished=True,
            )
            self._emit(
                run_id,
                {
                    "run_id": run_id,
                    "status": "failed",
                    "progress": 100,
                    "current_step": "failed",
                    "error_message": str(exc),
                },
            )
        finally:
            session.close()

    def _push_progress(
        self,
        run_repo: RunRepository,
        run_id: str,
        status: str,
        progress: int,
        step: str,
    ) -> None:
        run_repo.update_progress(run_id, status=status, progress=progress, current_step=step)
        self._emit(
            run_id,
            {
                "run_id": run_id,
                "status": status,
                "progress": progress,
                "current_step": step,
            },
        )


job_manager = JobManager()
