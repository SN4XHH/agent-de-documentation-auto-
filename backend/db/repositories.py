"""Typed SQLAlchemy 2.0 repositories for DocAgent backend persistence."""

from __future__ import annotations

import hashlib
from datetime import UTC, datetime

from sqlalchemy import func, select
from sqlalchemy.orm import Session

from backend.db.models import DocumentORM, DriftIssueORM, EvalResultORM, ProjectORM, RunORM


class ProjectRepository:
    """Typed CRUD repository for `projects`."""

    def __init__(self, session: Session) -> None:
        self.session = session

    def create(
        self,
        name: str,
        root_path: str,
        description: str = "",
        language: str = "fr",
        provider: str = "gemini",
        model: str | None = None,
    ) -> ProjectORM:
        """Create and persist a new ProjectORM."""
        project = ProjectORM(
            name=name,
            root_path=root_path,
            description=description,
            language=language,
            provider=provider,
            model=model,
        )
        self.session.add(project)
        self.session.commit()
        self.session.refresh(project)
        return project

    def get(self, project_id: str) -> ProjectORM | None:
        """Fetch a project by primary key."""
        return self.session.get(ProjectORM, project_id)

    def get_by_root_path(self, root_path: str) -> ProjectORM | None:
        """Fetch a project by its repository root path."""
        stmt = select(ProjectORM).where(ProjectORM.root_path == root_path)
        return self.session.scalar(stmt)

    def list_all(self) -> list[ProjectORM]:
        """List all registered projects ordered by creation time descending."""
        stmt = select(ProjectORM).order_by(ProjectORM.created_at.desc())
        return list(self.session.scalars(stmt).all())

    def update_settings(
        self,
        project: ProjectORM,
        *,
        name: str | None = None,
        description: str | None = None,
        language: str | None = None,
        provider: str | None = None,
        model: str | None = None,
    ) -> ProjectORM:
        """Update project metadata or LLM settings."""
        if name is not None:
            project.name = name
        if description is not None:
            project.description = description
        if language is not None:
            project.language = language
        if provider is not None:
            project.provider = provider
        if model is not None:
            project.model = model
        project.updated_at = datetime.now(UTC)
        self.session.commit()
        self.session.refresh(project)
        return project

    def delete(self, project: ProjectORM) -> None:
        """Delete a project and its cascaded runs, documents, and drift issues."""
        self.session.delete(project)
        self.session.commit()


class RunRepository:
    """Typed repository for `runs`."""

    def __init__(self, session: Session) -> None:
        self.session = session

    def create(
        self,
        project_id: str,
        mode: str,
        provider: str,
        model: str | None,
        status: str = "pending",
    ) -> RunORM:
        """Create a new RunORM."""
        run = RunORM(
            project_id=project_id,
            mode=mode,
            provider=provider,
            model=model,
            status=status,
        )
        self.session.add(run)
        self.session.commit()
        self.session.refresh(run)
        return run

    def get(self, run_id: str) -> RunORM | None:
        """Fetch a run by ID."""
        return self.session.get(RunORM, run_id)

    def list_by_project(self, project_id: str, limit: int = 20) -> list[RunORM]:
        """Return recent runs for a project."""
        stmt = (
            select(RunORM)
            .where(RunORM.project_id == project_id)
            .order_by(RunORM.started_at.desc())
            .limit(limit)
        )
        return list(self.session.scalars(stmt).all())

    def list_recent(self, limit: int = 20) -> list[RunORM]:
        """Return recent runs across all projects."""
        stmt = select(RunORM).order_by(RunORM.started_at.desc()).limit(limit)
        return list(self.session.scalars(stmt).all())

    def update_progress(
        self,
        run_id: str,
        *,
        status: str | None = None,
        progress: int | None = None,
        current_step: str | None = None,
        modules_processed: int | None = None,
        cache_hits: int | None = None,
        llm_calls: int | None = None,
        tokens_used: int | None = None,
        estimated_cost_usd: float | None = None,
        error_message: str | None = None,
        finished: bool = False,
    ) -> RunORM | None:
        """Update execution state, metrics, and progress percentage of a run."""
        run = self.session.get(RunORM, run_id)
        if run is None:
            return None
        if status is not None:
            run.status = status
        if progress is not None:
            run.progress = progress
        if current_step is not None:
            run.current_step = current_step
        if modules_processed is not None:
            run.modules_processed = modules_processed
        if cache_hits is not None:
            run.cache_hits = cache_hits
        if llm_calls is not None:
            run.llm_calls = llm_calls
        if tokens_used is not None:
            run.tokens_used = tokens_used
        if estimated_cost_usd is not None:
            run.estimated_cost_usd = estimated_cost_usd
        if error_message is not None:
            run.error_message = error_message
        if finished:
            run.finished_at = datetime.now(UTC)
        self.session.commit()
        self.session.refresh(run)
        return run


class DocumentRepository:
    """Typed repository for versioned `documents`."""

    def __init__(self, session: Session) -> None:
        self.session = session

    def save_version(
        self,
        project_id: str,
        path: str,
        content: str,
        doc_type: str = "markdown",
    ) -> DocumentORM:
        """Save a new version of `(project_id, path)` if content changed, or return latest."""
        sha = hashlib.sha256(content.encode("utf-8")).hexdigest()
        latest = self.get_latest(project_id, path)
        if latest is not None and latest.sha256 == sha:
            return latest

        max_ver_stmt = select(func.max(DocumentORM.version)).where(
            DocumentORM.project_id == project_id,
            DocumentORM.path == path,
        )
        prev_ver = self.session.scalar(max_ver_stmt) or 0
        doc = DocumentORM(
            project_id=project_id,
            path=path,
            doc_type=doc_type,
            version=int(prev_ver) + 1,
            content=content,
            sha256=sha,
        )
        self.session.add(doc)
        self.session.commit()
        self.session.refresh(doc)
        return doc

    def get_latest(self, project_id: str, path: str) -> DocumentORM | None:
        """Fetch the latest version of a document by `(project_id, path)`."""
        stmt = (
            select(DocumentORM)
            .where(DocumentORM.project_id == project_id, DocumentORM.path == path)
            .order_by(DocumentORM.version.desc())
            .limit(1)
        )
        return self.session.scalar(stmt)

    def get_by_id(self, doc_id: str) -> DocumentORM | None:
        """Fetch a specific historical document version by primary key."""
        return self.session.get(DocumentORM, doc_id)

    def list_versions(self, project_id: str, path: str) -> list[DocumentORM]:
        """List all stored versions of a document ordered newest first."""
        stmt = (
            select(DocumentORM)
            .where(DocumentORM.project_id == project_id, DocumentORM.path == path)
            .order_by(DocumentORM.version.desc())
        )
        return list(self.session.scalars(stmt).all())

    def list_latest_by_project(self, project_id: str) -> list[DocumentORM]:
        """Return only the latest version of every distinct document path for a project."""
        subq = (
            select(
                DocumentORM.path,
                func.max(DocumentORM.version).label("max_version"),
            )
            .where(DocumentORM.project_id == project_id)
            .group_by(DocumentORM.path)
            .subquery()
        )
        stmt = (
            select(DocumentORM)
            .join(
                subq,
                (DocumentORM.path == subq.c.path) & (DocumentORM.version == subq.c.max_version),
            )
            .where(DocumentORM.project_id == project_id)
            .order_by(DocumentORM.path)
        )
        return list(self.session.scalars(stmt).all())


class DriftIssueRepository:
    """Typed repository for `drift_issues`."""

    def __init__(self, session: Session) -> None:
        self.session = session

    def replace_for_project(
        self,
        project_id: str,
        issues: list[dict[str, str | None]],
        run_id: str | None = None,
    ) -> list[DriftIssueORM]:
        """Replace current drift issues for a project with the latest check results."""
        existing = self.list_by_project(project_id)
        for item in existing:
            self.session.delete(item)
        self.session.flush()

        created: list[DriftIssueORM] = []
        for raw in issues:
            orm = DriftIssueORM(
                project_id=project_id,
                run_id=run_id,
                severity=str(raw["severity"]),
                category=str(raw["category"]),
                target=str(raw["target"]),
                doc_file=raw.get("doc_file"),
                message=str(raw["message"]),
                resolved=False,
            )
            self.session.add(orm)
            created.append(orm)
        self.session.commit()
        for orm in created:
            self.session.refresh(orm)
        return created

    def list_by_project(
        self,
        project_id: str,
        severity: str | None = None,
    ) -> list[DriftIssueORM]:
        """List drift issues for a project, optionally filtered by severity."""
        stmt = select(DriftIssueORM).where(DriftIssueORM.project_id == project_id)
        if severity is not None:
            stmt = stmt.where(DriftIssueORM.severity == severity)
        stmt = stmt.order_by(DriftIssueORM.severity, DriftIssueORM.category, DriftIssueORM.target)
        return list(self.session.scalars(stmt).all())


class EvalResultRepository:
    """Typed repository for `eval_results`."""

    def __init__(self, session: Session) -> None:
        self.session = session

    def create(
        self,
        *,
        dataset_name: str,
        provider: str,
        model: str,
        endpoint_precision: float,
        endpoint_recall: float,
        endpoint_f1: float,
        drift_detection_accuracy: float,
        rouge_l: float,
        details_json: str,
        project_id: str | None = None,
    ) -> EvalResultORM:
        """Persist a benchmark evaluation result."""
        row = EvalResultORM(
            project_id=project_id,
            dataset_name=dataset_name,
            provider=provider,
            model=model,
            endpoint_precision=endpoint_precision,
            endpoint_recall=endpoint_recall,
            endpoint_f1=endpoint_f1,
            drift_detection_accuracy=drift_detection_accuracy,
            rouge_l=rouge_l,
            details_json=details_json,
        )
        self.session.add(row)
        self.session.commit()
        self.session.refresh(row)
        return row

    def get(self, eval_id: str) -> EvalResultORM | None:
        """Fetch an evaluation record by ID."""
        return self.session.get(EvalResultORM, eval_id)

    def list_all(self, limit: int = 50) -> list[EvalResultORM]:
        """List recent evaluation runs."""
        stmt = select(EvalResultORM).order_by(EvalResultORM.created_at.desc()).limit(limit)
        return list(self.session.scalars(stmt).all())
