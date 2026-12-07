"""Unit tests for SQLAlchemy 2.0 models, Alembic migrations, and typed repositories."""

from __future__ import annotations

from pathlib import Path

from alembic import command
from alembic.config import Config
from sqlalchemy import inspect

from backend.db.repositories import (
    DocumentRepository,
    DriftIssueRepository,
    EvalResultRepository,
    ProjectRepository,
    RunRepository,
)
from backend.db.session import configure_database, get_session_factory


def test_alembic_migrations_and_repositories(tmp_path: Path) -> None:
    """Alembic upgrade head creates all 5 tables and repositories perform typed CRUD."""
    db_file = tmp_path / "test_platform.db"
    db_url = f"sqlite:///{db_file.as_posix()}"

    alembic_cfg = Config("alembic.ini")
    alembic_cfg.set_main_option("sqlalchemy.url", db_url)
    command.upgrade(alembic_cfg, "head")

    engine = configure_database(db_url)
    tables = set(inspect(engine).get_table_names())
    assert {"projects", "runs", "documents", "drift_issues", "eval_results"}.issubset(tables)

    session = get_session_factory()()
    try:
        proj_repo = ProjectRepository(session)
        proj = proj_repo.create(name="DemoProj", root_path=str(tmp_path), provider="mock")
        assert proj_repo.get(proj.id) is not None
        assert len(proj_repo.list_all()) == 1

        run_repo = RunRepository(session)
        run = run_repo.create(proj.id, mode="full", provider="mock", model="mock-deterministic")
        updated_run = run_repo.update_progress(
            run.id,
            status="completed",
            progress=100,
            current_step="done",
            modules_processed=4,
            finished=True,
        )
        assert updated_run is not None
        assert updated_run.status == "completed"
        assert updated_run.progress == 100

        doc_repo = DocumentRepository(session)
        v1 = doc_repo.save_version(proj.id, "README.md", "# v1", doc_type="readme")
        v1_dup = doc_repo.save_version(proj.id, "README.md", "# v1", doc_type="readme")
        v2 = doc_repo.save_version(proj.id, "README.md", "# v2", doc_type="readme")
        assert v1.version == 1
        assert v1_dup.id == v1.id
        assert v2.version == 2
        assert len(doc_repo.list_versions(proj.id, "README.md")) == 2
        assert len(doc_repo.list_latest_by_project(proj.id)) == 1

        drift_repo = DriftIssueRepository(session)
        drift_repo.replace_for_project(
            proj.id,
            [
                {
                    "severity": "error",
                    "category": "stale_parameter",
                    "target": "mod.py::fn(x)",
                    "doc_file": "docs/modules/mod.md",
                    "message": "Param x removed",
                }
            ],
            run_id=run.id,
        )
        assert len(drift_repo.list_by_project(proj.id, severity="error")) == 1
        assert len(drift_repo.list_by_project(proj.id, severity="warning")) == 0

        eval_repo = EvalResultRepository(session)
        ev = eval_repo.create(
            project_id=proj.id,
            dataset_name="default-3-projects",
            provider="mock",
            model="mock-deterministic",
            endpoint_precision=1.0,
            endpoint_recall=1.0,
            endpoint_f1=1.0,
            drift_detection_accuracy=1.0,
            rouge_l=0.85,
            details_json="{}",
        )
        assert eval_repo.get(ev.id) is not None
        assert len(eval_repo.list_all()) == 1
    finally:
        session.close()
        engine.dispose()
