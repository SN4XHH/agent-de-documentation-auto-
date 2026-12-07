"""Professional interactive HTML documentation portal generator & live HTTP API server."""

from __future__ import annotations

import functools
import json
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from typing import Any

from jinja2 import Environment, FileSystemLoader

from docagent.cache.database import SCHEMA_SQL, DocAgentDatabase
from docagent.config import load_config
from docagent.drift.detector import DriftReport
from docagent.generators.architecture import (
    build_component_mermaid,
    build_er_mermaid,
    build_sequence_mermaid,
    resolve_internal_dependencies,
)
from docagent.ir.models import ProjectIR
from docagent.llm.base import CostEstimate
from docagent.llm.dataset import DatasetSample, list_versioned_prompts
from docagent.llm.prompt_loader import load_prompt
from docagent.llm.providers import create_provider
from docagent.llm.schemas import QAAnswerDraft

_TEMPLATE_DIR = Path(__file__).resolve().parent.parent / "templates"


def generate_portal_html(
    project: ProjectIR,
    drift_report: DriftReport,
    db_stats: dict[str, Any],
    output_path: Path,
    lang: str = "fr",
    dry_run: bool = False,
    llm_info: dict[str, Any] | None = None,
    cost_estimate: CostEstimate | None = None,
    table_previews: dict[str, list[dict[str, Any]]] | None = None,
    llm_drafts: list[dict[str, Any]] | None = None,
    dataset_samples: list[DatasetSample] | None = None,
) -> str:
    """Render a self-contained professional HTML documentation portal (`docs/index.html`)."""
    edges = resolve_internal_dependencies(project)
    component_mermaid = build_component_mermaid(project, edges)
    sequence_mermaid = build_sequence_mermaid(project)
    er_mermaid = build_er_mermaid(project)

    total_symbols = sum(
        len(mod.symbols) + sum(len(s.children) for s in mod.symbols)
        for mod in project.modules
    )

    prompts = list_versioned_prompts()
    samples = dataset_samples or []
    previews = table_previews or {}
    drafts = llm_drafts or []
    llm_meta = llm_info or {
        "provider": "gemini",
        "model": "gemini-2.5-flash",
        "temperature": 0.0,
        "max_retries": 3,
        "max_tokens_per_batch": 6000,
    }

    is_fr = lang == "fr"
    env = Environment(loader=FileSystemLoader(str(_TEMPLATE_DIR)), autoescape=True)
    template = env.get_template("portal.html.j2")
    rendered = template.render(
        project=project,
        drift=drift_report,
        db_stats=db_stats,
        lang=lang,
        total_symbols=total_symbols,
        component_mermaid=component_mermaid,
        sequence_mermaid=sequence_mermaid,
        er_mermaid=er_mermaid,
        llm_meta=llm_meta,
        cost_estimate=cost_estimate,
        prompts=prompts,
        llm_drafts=drafts[:25],
        table_previews=previews,
        dataset_samples=samples[:25],
        dataset_total=len(samples),
        schema_sql=SCHEMA_SQL,
        subtitle=(
            "Agent de documentation autonome — IR statique, Assistant LLM, SQLite SQL, Dataset JSONL, OpenAPI 3.1 & Mermaid"
            if is_fr
            else (
                "Autonomous Documentation Agent — Static IR, LLM Assistant, SQLite SQL, "
                "JSONL Dataset, OpenAPI 3.1 & Mermaid"
            )
        ),
        search_placeholder=(
            "Filtrer modules, API, schémas, dataset..."
            if is_fr
            else "Filter modules, APIs, schemas, dataset..."
        ),
        nav_overview="Vue d'ensemble" if is_fr else "Overview",
        nav_agent="Console Agent & LLM" if is_fr else "Agent & LLM Console",
        nav_modules="Modules",
        nav_api="API OpenAPI",
        nav_arch="Architecture",
        nav_llm="Prompts & Cache LLM" if is_fr else "Prompts & LLM Cache",
        nav_db="Base SQLite & Dataset" if is_fr else "SQLite DB & Dataset",
        nav_drift="Écarts (Drift)" if is_fr else "Drift Report",
        kpi_modules="Modules",
        kpi_symbols="Symboles" if is_fr else "Symbols",
        kpi_endpoints="Endpoints",
        kpi_schemas="Schémas" if is_fr else "Schemas",
        kpi_errors="Erreurs Drift" if is_fr else "Drift Errors",
        heading_layers="Couches architecturales" if is_fr else "Architectural Layers",
        heading_schemas="Schémas & Modèles" if is_fr else "Schemas & Models",
    )

    if not dry_run:
        output_path.parent.mkdir(parents=True, exist_ok=True)
        output_path.write_text(rendered, encoding="utf-8")
    return rendered


def handle_portal_get(path: str, db_path: Path) -> tuple[int, dict[str, Any]] | None:
    """Handle JSON API GET routes for the DocAgent portal, returning `(status, payload)` or `None`."""
    if path == "/api/stats":
        stats = DocAgentDatabase(db_path).get_stats() if db_path.is_file() else {}
        return 200, stats
    if path == "/api/tables":
        previews = DocAgentDatabase(db_path).get_table_previews() if db_path.is_file() else {}
        return 200, previews
    if path == "/api/dataset":
        dataset_file = db_path.parent / "dataset.jsonl"
        rows = (
            [
                json.loads(line)
                for line in dataset_file.read_text(encoding="utf-8").splitlines()
                if line.strip()
            ]
            if dataset_file.is_file()
            else []
        )
        return 200, {"count": len(rows), "samples": rows}
    return None


def handle_portal_post(
    path: str,
    body: dict[str, Any],
    db_path: Path,
    project_root: Path,
) -> tuple[int, dict[str, Any]]:
    """Handle JSON API POST routes (`/api/sql`, `/api/ask`, `/api/run/generate`, `/api/run/check`)."""
    try:
        if path == "/api/sql":
            sql = str(body.get("sql", ""))
            if not db_path.is_file():
                return 404, {"error": "SQLite database not found."}
            cols, rows = DocAgentDatabase(db_path).execute_readonly_sql(sql)
            return 200, {"columns": cols, "rows": rows}

        if path == "/api/ask":
            question = str(body.get("question", "")).strip()
            if not question:
                return 400, {"error": "Question is required."}
            cfg = load_config(root=project_root)
            prov_name = str(body.get("provider") or cfg.llm.provider)
            model_name = body.get("model") or cfg.llm.model
            lang_code = str(body.get("lang") or cfg.language)
            empty_ctx: dict[str, Any] = {
                "counts": {},
                "matching_modules": [],
                "matching_symbols": [],
                "matching_endpoints": [],
                "matching_schemas": [],
            }
            ctx = DocAgentDatabase(db_path).retrieve_qa_context(question) if db_path.is_file() else empty_ctx
            provider = create_provider(
                provider_name=prov_name,
                model=str(model_name) if model_name else None,
                temperature=0.0,
            )
            sys_prompt = load_prompt("qa", "v1")
            usr_prompt = (
                f"TARGET_LANG={lang_code}\n"
                f"QUESTION: {question}\n"
                f"CONTEXT_JSON: {json.dumps(ctx, ensure_ascii=False)}"
            )
            draft, resp = provider.generate_structured(sys_prompt, usr_prompt, QAAnswerDraft)
            return 200, {
                "answer": draft.answer,
                "cited_modules": draft.cited_modules,
                "cited_symbols": draft.cited_symbols,
                "confidence": draft.confidence,
                "provider": resp.provider,
                "model": resp.model,
                "tokens": resp.input_tokens + resp.output_tokens,
            }

        if path == "/api/run/generate":
            from docagent.pipeline import run_generate

            cfg = load_config(root=project_root)
            if body.get("provider"):
                cfg.llm.provider = str(body["provider"])  # type: ignore[assignment]
            if body.get("model"):
                cfg.llm.model = str(body["model"])
            if body.get("lang") in ("fr", "en"):
                cfg.language = str(body["lang"])  # type: ignore[assignment]
            incremental = body.get("mode") == "incremental"
            res = run_generate(project_root, cfg, incremental=incremental, dry_run=False)
            return 200, {
                "status": "ok",
                "modules": len(res.project.modules),
                "endpoints": len(res.project.endpoints),
                "schemas": len(res.project.schemas),
                "cache_hits": res.cache_hits,
                "llm_calls": res.llm_calls,
                "tokens_used": res.tokens_used,
                "files_generated": len(res.generated_files),
            }

        if path == "/api/run/check":
            from docagent.pipeline import run_check

            cfg = load_config(root=project_root)
            report = run_check(project_root, cfg)
            return 200, report.model_dump(mode="json")

        return 404, {"error": f"Unknown endpoint: {path}"}
    except Exception as exc:
        return 400, {"error": str(exc)}


def create_portal_server(
    docs_dir: Path,
    db_path: Path,
    host: str = "127.0.0.1",
    port: int = 8765,
    root: Path | None = None,
) -> ThreadingHTTPServer:
    """Create a live HTTP server serving `docs/` plus SQLite, LLM Q&A, and pipeline run APIs."""
    project_root = (root or docs_dir.parent).resolve()

    class _PortalHandler(SimpleHTTPRequestHandler):
        def _send_json(self, data: Any, status: int = 200) -> None:
            payload = json.dumps(data, ensure_ascii=False).encode("utf-8")
            self.send_response(status)
            self.send_header("Content-Type", "application/json; charset=utf-8")
            self.send_header("Content-Length", str(len(payload)))
            self.end_headers()
            self.wfile.write(payload)

        def _read_json_body(self) -> dict[str, Any]:
            length = int(self.headers.get("Content-Length", "0") or "0")
            if length <= 0:
                return {}
            raw = self.rfile.read(length).decode("utf-8", errors="replace")
            loaded = json.loads(raw) if raw.strip() else {}
            return loaded if isinstance(loaded, dict) else {}

        def do_GET(self) -> None:
            handled = handle_portal_get(self.path, db_path)
            if handled is not None:
                status, data = handled
                self._send_json(data, status=status)
                return
            if self.path == "/api/dataset/download":
                dataset_file = db_path.parent / "dataset.jsonl"
                content = dataset_file.read_bytes() if dataset_file.is_file() else b""
                self.send_response(200)
                self.send_header("Content-Type", "application/x-ndjson; charset=utf-8")
                self.send_header("Content-Disposition", 'attachment; filename="dataset.jsonl"')
                self.send_header("Content-Length", str(len(content)))
                self.end_headers()
                self.wfile.write(content)
                return
            super().do_GET()

        def do_POST(self) -> None:
            status, payload = handle_portal_post(
                path=self.path,
                body=self._read_json_body(),
                db_path=db_path,
                project_root=project_root,
            )
            self._send_json(payload, status=status)

        def log_message(self, format: str, *args: object) -> None:
            return

    handler_cls = functools.partial(_PortalHandler, directory=str(docs_dir))
    return ThreadingHTTPServer((host, port), handler_cls)
