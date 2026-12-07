"""SQLite persistence layer for DocAgent (IR index, LLM SHA-256 cache, runs, and drift history)."""

from __future__ import annotations

import json
import sqlite3
from datetime import UTC, datetime
from pathlib import Path
from typing import Any

from docagent.ir.models import ProjectIR
from docagent.llm.schemas import ModuleDocDraft

SCHEMA_SQL = """-- DocAgent SQLite Database Schema
PRAGMA foreign_keys = ON;

CREATE TABLE IF NOT EXISTS projects (
    id INTEGER PRIMARY KEY CHECK (id = 1),
    name TEXT NOT NULL,
    root_path TEXT NOT NULL,
    commit_sha TEXT,
    updated_at TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS modules (
    path TEXT PRIMARY KEY,
    name TEXT NOT NULL,
    language TEXT NOT NULL,
    sha256 TEXT NOT NULL,
    layer TEXT NOT NULL,
    lines_of_code INTEGER NOT NULL DEFAULT 0,
    updated_at TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS symbols (
    id TEXT PRIMARY KEY,
    module_path TEXT NOT NULL REFERENCES modules(path) ON DELETE CASCADE,
    name TEXT NOT NULL,
    qualified_name TEXT NOT NULL,
    kind TEXT NOT NULL,
    visibility TEXT NOT NULL,
    signature TEXT NOT NULL,
    return_type TEXT,
    docstring TEXT,
    start_line INTEGER NOT NULL,
    end_line INTEGER NOT NULL
);

CREATE TABLE IF NOT EXISTS endpoints (
    id TEXT PRIMARY KEY,
    framework TEXT NOT NULL,
    method TEXT NOT NULL,
    path TEXT NOT NULL,
    handler_name TEXT NOT NULL,
    module_path TEXT NOT NULL REFERENCES modules(path) ON DELETE CASCADE,
    auth_required INTEGER NOT NULL DEFAULT 0,
    request_body_schema TEXT
);

CREATE TABLE IF NOT EXISTS schemas (
    name TEXT NOT NULL,
    module_path TEXT NOT NULL REFERENCES modules(path) ON DELETE CASCADE,
    kind TEXT NOT NULL,
    table_name TEXT,
    fields_json TEXT NOT NULL,
    PRIMARY KEY (name, module_path)
);

CREATE TABLE IF NOT EXISTS dependencies (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    source_module TEXT NOT NULL REFERENCES modules(path) ON DELETE CASCADE,
    target_module TEXT NOT NULL,
    kind TEXT NOT NULL,
    is_external INTEGER NOT NULL DEFAULT 0
);

CREATE TABLE IF NOT EXISTS llm_cache (
    sha256 TEXT NOT NULL,
    lang TEXT NOT NULL,
    provider TEXT NOT NULL,
    model TEXT NOT NULL,
    draft_json TEXT NOT NULL,
    created_at TEXT NOT NULL,
    PRIMARY KEY (sha256, lang)
);

CREATE TABLE IF NOT EXISTS generation_runs (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    mode TEXT NOT NULL,
    provider TEXT NOT NULL,
    model TEXT NOT NULL,
    commit_sha TEXT,
    modules_processed INTEGER NOT NULL,
    cache_hits INTEGER NOT NULL,
    llm_calls INTEGER NOT NULL,
    tokens_used INTEGER NOT NULL,
    created_at TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS drift_runs (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    commit_sha TEXT,
    error_count INTEGER NOT NULL,
    warning_count INTEGER NOT NULL,
    info_count INTEGER NOT NULL,
    report_json TEXT NOT NULL,
    created_at TEXT NOT NULL
);

CREATE INDEX IF NOT EXISTS idx_symbols_module ON symbols(module_path);
CREATE INDEX IF NOT EXISTS idx_endpoints_module ON endpoints(module_path);
CREATE INDEX IF NOT EXISTS idx_deps_source ON dependencies(source_module);
"""


def _utc_now() -> str:
    return datetime.now(UTC).isoformat()


class DocAgentDatabase:
    """Normalized SQLite store backing DocAgent's index, cache, and audit history."""

    def __init__(self, db_path: Path) -> None:
        """Open (and initialize if needed) the SQLite database at `db_path`."""
        self.db_path = db_path
        self.db_path.parent.mkdir(parents=True, exist_ok=True)
        self._init_schema()

    def _connect(self) -> sqlite3.Connection:
        conn = sqlite3.connect(str(self.db_path))
        conn.row_factory = sqlite3.Row
        conn.execute("PRAGMA foreign_keys = ON;")
        return conn

    def _init_schema(self) -> None:
        with self._connect() as conn:
            conn.executescript(SCHEMA_SQL)
        schema_sql_path = self.db_path.parent / "schema.sql"
        schema_sql_path.write_text(SCHEMA_SQL, encoding="utf-8")

    def upsert_project_ir(self, project: ProjectIR) -> None:
        """Persist the full ProjectIR snapshot into normalized SQLite tables."""
        now = _utc_now()
        with self._connect() as conn:
            conn.execute(
                """
                INSERT INTO projects (id, name, root_path, commit_sha, updated_at)
                VALUES (1, ?, ?, ?, ?)
                ON CONFLICT(id) DO UPDATE SET
                    name = excluded.name,
                    root_path = excluded.root_path,
                    commit_sha = excluded.commit_sha,
                    updated_at = excluded.updated_at
                """,
                (project.project_name, project.root_path, project.commit_sha, now),
            )
            conn.execute("DELETE FROM dependencies")
            conn.execute("DELETE FROM endpoints")
            conn.execute("DELETE FROM schemas")
            conn.execute("DELETE FROM symbols")
            conn.execute("DELETE FROM modules")

            for mod in project.modules:
                conn.execute(
                    """
                    INSERT INTO modules (path, name, language, sha256, layer, lines_of_code, updated_at)
                    VALUES (?, ?, ?, ?, ?, ?, ?)
                    """,
                    (mod.path, mod.name, mod.language.value, mod.sha256, mod.layer.value, mod.lines_of_code, now),
                )
                for sym in mod.symbols:
                    conn.execute(
                        """
                        INSERT INTO symbols (
                            id, module_path, name, qualified_name, kind, visibility,
                            signature, return_type, docstring, start_line, end_line
                        ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                        """,
                        (
                            sym.id,
                            mod.path,
                            sym.name,
                            sym.qualified_name,
                            sym.kind.value,
                            sym.visibility.value,
                            sym.signature,
                            sym.return_type,
                            sym.docstring,
                            sym.location.start_line,
                            sym.location.end_line,
                        ),
                    )
                    for child in sym.children:
                        conn.execute(
                            """
                            INSERT OR REPLACE INTO symbols (
                                id, module_path, name, qualified_name, kind, visibility,
                                signature, return_type, docstring, start_line, end_line
                            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                            """,
                            (
                                child.id,
                                mod.path,
                                child.name,
                                child.qualified_name,
                                child.kind.value,
                                child.visibility.value,
                                child.signature,
                                child.return_type,
                                child.docstring,
                                child.location.start_line,
                                child.location.end_line,
                            ),
                        )
                for sc in mod.schemas:
                    conn.execute(
                        """
                        INSERT OR REPLACE INTO schemas (name, module_path, kind, table_name, fields_json)
                        VALUES (?, ?, ?, ?, ?)
                        """,
                        (
                            sc.name,
                            mod.path,
                            sc.kind,
                            sc.table_name,
                            json.dumps([f.model_dump(mode="json") for f in sc.fields], ensure_ascii=False),
                        ),
                    )
                for ep in mod.endpoints:
                    conn.execute(
                        """
                        INSERT OR REPLACE INTO endpoints (
                            id, framework, method, path, handler_name, module_path, auth_required, request_body_schema
                        ) VALUES (?, ?, ?, ?, ?, ?, ?, ?)
                        """,
                        (
                            ep.id,
                            ep.framework.value,
                            ep.method.value,
                            ep.path,
                            ep.handler_name,
                            mod.path,
                            int(ep.auth_required),
                            ep.request_body_schema,
                        ),
                    )
                for dep in mod.dependencies:
                    conn.execute(
                        """
                        INSERT INTO dependencies (source_module, target_module, kind, is_external)
                        VALUES (?, ?, ?, ?)
                        """,
                        (dep.source_module, dep.target_module, dep.kind, int(dep.is_external)),
                    )

    def get_tracked_hashes(self) -> dict[str, str]:
        """Return `{module_path: sha256}` from the database."""
        with self._connect() as conn:
            rows = conn.execute("SELECT path, sha256 FROM modules ORDER BY path").fetchall()
            return {str(r["path"]): str(r["sha256"]) for r in rows}

    def get_cached_module_draft(self, sha256: str, lang: str) -> ModuleDocDraft | None:
        """Retrieve a previously cached ModuleDocDraft matching `(sha256, lang)`."""
        with self._connect() as conn:
            row = conn.execute(
                "SELECT draft_json FROM llm_cache WHERE sha256 = ? AND lang = ?",
                (sha256, lang),
            ).fetchone()
            if row is None:
                return None
            try:
                return ModuleDocDraft.model_validate_json(str(row["draft_json"]))
            except Exception:
                return None

    def save_module_draft(
        self,
        sha256: str,
        lang: str,
        provider: str,
        model: str,
        draft: ModuleDocDraft,
    ) -> None:
        """Persist a ModuleDocDraft keyed by source SHA-256 and language."""
        with self._connect() as conn:
            conn.execute(
                """
                INSERT INTO llm_cache (sha256, lang, provider, model, draft_json, created_at)
                VALUES (?, ?, ?, ?, ?, ?)
                ON CONFLICT(sha256, lang) DO UPDATE SET
                    provider = excluded.provider,
                    model = excluded.model,
                    draft_json = excluded.draft_json,
                    created_at = excluded.created_at
                """,
                (sha256, lang, provider, model, draft.model_dump_json(), _utc_now()),
            )

    def get_last_documented_commit(self) -> str | None:
        """Return the commit SHA recorded by the most recent generation run."""
        with self._connect() as conn:
            row = conn.execute(
                "SELECT commit_sha FROM generation_runs WHERE commit_sha IS NOT NULL ORDER BY id DESC LIMIT 1"
            ).fetchone()
            if row and row["commit_sha"]:
                return str(row["commit_sha"])
            proj_row = conn.execute("SELECT commit_sha FROM projects WHERE id = 1").fetchone()
            return str(proj_row["commit_sha"]) if proj_row and proj_row["commit_sha"] else None

    def record_generation_run(
        self,
        mode: str,
        provider: str,
        model: str,
        commit_sha: str | None,
        modules_processed: int,
        cache_hits: int,
        llm_calls: int,
        tokens_used: int,
    ) -> int:
        """Record metadata for a documentation generation run."""
        with self._connect() as conn:
            cur = conn.execute(
                """
                INSERT INTO generation_runs (
                    mode, provider, model, commit_sha, modules_processed,
                    cache_hits, llm_calls, tokens_used, created_at
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
                """,
                (
                    mode,
                    provider,
                    model,
                    commit_sha,
                    modules_processed,
                    cache_hits,
                    llm_calls,
                    tokens_used,
                    _utc_now(),
                ),
            )
            return int(cur.lastrowid or 0)

    def record_drift_run(
        self,
        commit_sha: str | None,
        error_count: int,
        warning_count: int,
        info_count: int,
        report_json: str,
    ) -> int:
        """Record a drift check run and full JSON report."""
        with self._connect() as conn:
            cur = conn.execute(
                """
                INSERT INTO drift_runs (
                    commit_sha, error_count, warning_count, info_count, report_json, created_at
                ) VALUES (?, ?, ?, ?, ?, ?)
                """,
                (commit_sha, error_count, warning_count, info_count, report_json, _utc_now()),
            )
            return int(cur.lastrowid or 0)

    def get_stats(self) -> dict[str, Any]:
        """Return aggregate statistics and recent history from the SQLite database."""
        with self._connect() as conn:
            counts: dict[str, int] = {}
            for table in (
                "modules",
                "symbols",
                "endpoints",
                "schemas",
                "dependencies",
                "llm_cache",
                "generation_runs",
                "drift_runs",
            ):
                row = conn.execute(f"SELECT COUNT(*) AS c FROM {table}").fetchone()
                counts[table] = int(row["c"]) if row else 0

            lang_rows = conn.execute(
                "SELECT language, COUNT(*) AS count FROM modules GROUP BY language ORDER BY language"
            ).fetchall()
            layer_rows = conn.execute(
                "SELECT layer, COUNT(*) AS count FROM modules GROUP BY layer ORDER BY layer"
            ).fetchall()
            recent_runs = [
                dict(r)
                for r in conn.execute(
                    "SELECT mode, provider, model, modules_processed, cache_hits, llm_calls, tokens_used, created_at "
                    "FROM generation_runs ORDER BY id DESC LIMIT 5"
                ).fetchall()
            ]
            recent_drifts = [
                dict(r)
                for r in conn.execute(
                    "SELECT error_count, warning_count, info_count, created_at FROM drift_runs ORDER BY id DESC LIMIT 5"
                ).fetchall()
            ]
        return {
            "db_path": str(self.db_path),
            "counts": counts,
            "by_language": {str(r["language"]): int(r["count"]) for r in lang_rows},
            "by_layer": {str(r["layer"]): int(r["count"]) for r in layer_rows},
            "recent_runs": recent_runs,
            "recent_drifts": recent_drifts,
        }

    def get_llm_cache_entries(self, limit: int = 50) -> list[dict[str, Any]]:
        """Return cached LLM draft rows ordered most recent first."""
        with self._connect() as conn:
            rows = conn.execute(
                "SELECT sha256, lang, provider, model, draft_json, created_at "
                "FROM llm_cache ORDER BY created_at DESC LIMIT ?",
                (limit,),
            ).fetchall()
            return [dict(r) for r in rows]

    def get_table_previews(self, limit: int = 25) -> dict[str, list[dict[str, Any]]]:
        """Return sample rows from key SQLite tables for UI and CLI inspection."""
        lim = int(limit)
        queries = {
            "modules": (
                "SELECT path, language, layer, lines_of_code, substr(sha256, 1, 12) AS sha_short "
                f"FROM modules ORDER BY path LIMIT {lim}"
            ),
            "symbols": (
                "SELECT module_path, qualified_name, kind, visibility, start_line "
                f"FROM symbols ORDER BY module_path, start_line LIMIT {lim}"
            ),
            "endpoints": (
                "SELECT method, path, framework, handler_name, auth_required, request_body_schema "
                f"FROM endpoints ORDER BY path LIMIT {lim}"
            ),
            "schemas": f"SELECT name, module_path, kind, table_name FROM schemas ORDER BY name LIMIT {lim}",
            "llm_cache": (
                "SELECT substr(sha256, 1, 12) AS sha_short, lang, provider, model, created_at "
                f"FROM llm_cache ORDER BY created_at DESC LIMIT {lim}"
            ),
        }
        with self._connect() as conn:
            return {
                tbl: [dict(r) for r in conn.execute(sql).fetchall()]
                for tbl, sql in queries.items()
            }

    def execute_readonly_sql(self, sql: str, max_rows: int = 100) -> tuple[list[str], list[list[Any]]]:
        """Execute a read-only SELECT/PRAGMA/WITH query against `docagent.db`."""
        cleaned = sql.strip().rstrip(";")
        upper = cleaned.upper()
        if not (upper.startswith("SELECT ") or upper.startswith("PRAGMA ") or upper.startswith("WITH ")):
            raise ValueError("Only read-only SELECT, WITH, or PRAGMA queries are allowed.")
        forbidden = ("INSERT ", "UPDATE ", "DELETE ", "DROP ", "ALTER ", "CREATE ", "ATTACH ", "DETACH ")
        if any(tok in upper for tok in forbidden):
            raise ValueError("Mutating SQL statements are forbidden in read-only explorer.")

        uri = f"{self.db_path.resolve().as_uri()}?mode=ro"
        conn = sqlite3.connect(uri, uri=True)
        try:
            cur = conn.execute(cleaned)
            columns = [desc[0] for desc in (cur.description or [])]
            rows = [list(r) for r in cur.fetchmany(max_rows)]
            return columns, rows
        finally:
            conn.close()

    def retrieve_qa_context(self, question: str) -> dict[str, Any]:
        """Retrieve relevant modules, symbols, endpoints, and schemas from SQLite for LLM Q&A."""
        tokens = [
            tok.lower()
            for tok in question.replace("/", " ").replace(".", " ").replace("_", " ").split()
            if len(tok) >= 3
        ][:6]

        stats = self.get_stats()
        with self._connect() as conn:
            all_modules = [
                dict(r)
                for r in conn.execute(
                    "SELECT path, language, layer, lines_of_code FROM modules ORDER BY path"
                ).fetchall()
            ]
            all_symbols = [
                dict(r)
                for r in conn.execute(
                    "SELECT module_path, qualified_name, kind, signature, docstring "
                    "FROM symbols ORDER BY module_path, start_line"
                ).fetchall()
            ]
            all_endpoints = [
                dict(r)
                for r in conn.execute(
                    "SELECT method, path, framework, handler_name, auth_required, "
                    "request_body_schema FROM endpoints ORDER BY path"
                ).fetchall()
            ]
            all_schemas = [
                dict(r)
                for r in conn.execute(
                    "SELECT name, module_path, kind, table_name FROM schemas ORDER BY name"
                ).fetchall()
            ]

        def _matches(text: str) -> bool:
            low = text.lower()
            return any(t in low for t in tokens) if tokens else True

        matching_modules = [
            m for m in all_modules if _matches(f"{m['path']} {m['layer']} {m['language']}")
        ] or all_modules[:8]
        matching_symbols = [
            s for s in all_symbols
            if _matches(f"{s['module_path']} {s['qualified_name']} {s['signature']} {s['docstring'] or ''}")
        ][:15] or all_symbols[:10]
        matching_endpoints = [
            e for e in all_endpoints
            if _matches(f"{e['method']} {e['path']} {e['handler_name']} {e['request_body_schema'] or ''}")
        ] or all_endpoints[:10]
        matching_schemas = [
            sc for sc in all_schemas
            if _matches(f"{sc['name']} {sc['module_path']} {sc['kind']}")
        ] or all_schemas[:10]

        return {
            "counts": stats["counts"],
            "matching_modules": matching_modules[:12],
            "matching_symbols": matching_symbols,
            "matching_endpoints": matching_endpoints,
            "matching_schemas": matching_schemas,
        }
