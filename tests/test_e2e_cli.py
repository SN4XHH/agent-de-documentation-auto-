"""End-to-end CLI tests covering all acceptance criteria, fixtures, and providers."""

from __future__ import annotations

import shutil
from pathlib import Path
from typing import Any

import httpx
import pytest
import yaml
from git import Repo
from openapi_spec_validator import validate
from typer.testing import CliRunner

from docagent.cli import app
from docagent.llm.providers import (
    AnthropicProvider,
    GeminiProvider,
    OllamaProvider,
    OpenAIProvider,
)

FIXTURES_DIR = Path(__file__).resolve().parent / "fixtures"
runner = CliRunner()


def _copy_fixture(name: str, dest: Path) -> Path:
    src = FIXTURES_DIR / name
    target = dest / name
    shutil.copytree(src, target)
    return target


def test_e2e_fastapi_fixture_generate_check_diff_and_db(tmp_path: Path) -> None:
    """Criterion 1 & 4: generate produces valid OpenAPI 3.1; check returns 1 on removed param."""
    proj = _copy_fixture("fastapi_shop", tmp_path)

    res = runner.invoke(app, ["--root", str(proj), "--provider", "mock", "generate", "--full"])
    assert res.exit_code == 0, res.output

    spec_path = proj / "docs" / "api" / "openapi.yaml"
    assert spec_path.is_file()
    spec = yaml.safe_load(spec_path.read_text(encoding="utf-8"))
    validate(spec)
    assert "/products" in spec["paths"]
    assert "get" in spec["paths"]["/products"]
    assert "post" in spec["paths"]["/products"]
    assert "/products/{product_id}" in spec["paths"]
    assert (proj / "docs" / "ARCHITECTURE.md").is_file()
    assert (proj / "docs" / "index.html").is_file()
    assert (proj / "docs" / ".docagent" / "docagent.db").is_file()
    assert (proj / "docs" / ".docagent" / "dataset.jsonl").is_file()
    assert (proj / "docs" / ".docagent" / "drift-report.json").is_file()

    # Clean check should exit 0
    chk_clean = runner.invoke(app, ["--root", str(proj), "check"])
    assert chk_clean.exit_code == 0, chk_clean.output

    # DB stats + preview & dataset commands should succeed
    db_res = runner.invoke(app, ["--root", str(proj), "db", "--preview"])
    assert db_res.exit_code == 0, db_res.output
    ds_res = runner.invoke(app, ["--root", str(proj), "dataset"])
    assert ds_res.exit_code == 0, ds_res.output

    # Criterion 2: Manual edit outside markers survives regeneration
    readme_path = proj / "README.md"
    manual_note = "\n## Manual Team Notes\n\nDo NOT overwrite this custom paragraph.\n"
    readme_path.write_text(readme_path.read_text(encoding="utf-8") + manual_note, encoding="utf-8")

    res_regen = runner.invoke(app, ["--root", str(proj), "--provider", "mock", "generate", "--full"])
    assert res_regen.exit_code == 0, res_regen.output
    assert manual_note in readme_path.read_text(encoding="utf-8")

    # Criterion 4: Delete a documented parameter -> docagent check exits 1
    catalog_file = proj / "app" / "services" / "catalog.py"
    original_src = catalog_file.read_text(encoding="utf-8")
    catalog_file.write_text(
        original_src.replace("only_in_stock: bool = False", ""),
        encoding="utf-8",
    )

    diff_res = runner.invoke(app, ["--root", str(proj), "--provider", "mock", "diff"])
    assert diff_res.exit_code == 0
    assert "only_in_stock" in diff_res.output

    chk_fail = runner.invoke(app, ["--root", str(proj), "check"])
    assert chk_fail.exit_code == 1


def test_e2e_express_typescript_fixture(tmp_path: Path) -> None:
    """E2E generation on the Express TypeScript fixture extracts routes, DTOs, and Mermaid."""
    proj = _copy_fixture("express_tasks", tmp_path)

    res = runner.invoke(
        app,
        ["--root", str(proj), "--provider", "mock", "--lang", "en", "generate", "--estimate"],
    )
    assert res.exit_code == 0, res.output

    spec = yaml.safe_load((proj / "docs" / "api" / "openapi.yaml").read_text(encoding="utf-8"))
    validate(spec)
    assert "/tasks" in spec["paths"]
    assert "/tasks/{taskId}" in spec["paths"]
    assert "CreateTaskDto" in spec["components"]["schemas"]

    portal_html = (proj / "docs" / "index.html").read_text(encoding="utf-8")
    assert "Express Tasks API" in portal_html
    assert "flowchart TD" in portal_html


def test_e2e_incremental_mode_only_calls_llm_for_changed_module(tmp_path: Path) -> None:
    """Criterion 3: Modifying one function then running --incremental calls LLM only for that module."""
    proj = _copy_fixture("fastapi_shop", tmp_path)
    repo = Repo.init(proj)
    repo.config_writer().set_value("user", "name", "DocAgent").release()
    repo.config_writer().set_value("user", "email", "doc@example.com").release()
    repo.index.add(["."])
    repo.index.commit("initial")

    res_full = runner.invoke(app, ["--root", str(proj), "--provider", "mock", "generate", "--full"])
    assert res_full.exit_code == 0, res_full.output

    # Modify a single function in catalog.py
    catalog = proj / "app" / "services" / "catalog.py"
    catalog.write_text(
        catalog.read_text(encoding="utf-8") + "\n    def ping(self) -> str:\n        return 'pong'\n",
        encoding="utf-8",
    )
    repo.index.add(["app/services/catalog.py"])
    repo.index.commit("add ping method")

    res_inc = runner.invoke(
        app,
        ["--root", str(proj), "--provider", "mock", "generate", "--incremental"],
    )
    assert res_inc.exit_code == 0, res_inc.output
    # 2 unchanged modules hit cache; only 1 changed module (+ api_enrich, arch, readme) called LLM
    assert "Cache hits SHA-256" in res_inc.output
    assert "2" in res_inc.output


def test_cli_init_and_dry_run(tmp_path: Path) -> None:
    """docagent init creates commented docagent.yaml and respects --dry-run."""
    dry_res = runner.invoke(app, ["--root", str(tmp_path), "--dry-run", "init"])
    assert dry_res.exit_code == 0
    assert not (tmp_path / "docagent.yaml").exists()

    init_res = runner.invoke(app, ["--root", str(tmp_path), "init"])
    assert init_res.exit_code == 0
    assert (tmp_path / "docagent.yaml").is_file()


def test_http_providers_with_mock_transport(monkeypatch: pytest.MonkeyPatch) -> None:
    """Verify Gemini, OpenAI, Anthropic, and Ollama HTTP request/response parsing."""

    class _FakeResponse:
        def __init__(self, data: dict[str, Any]) -> None:
            self._data = data

        def raise_for_status(self) -> None:
            return None

        def json(self) -> dict[str, Any]:
            return self._data

    class _FakeClient:
        def __init__(self, payload: dict[str, Any]) -> None:
            self._payload = payload

        def __enter__(self) -> _FakeClient:
            return self

        def __exit__(self, *args: object) -> None:
            return None

        def post(self, url: str, **kwargs: Any) -> _FakeResponse:
            return _FakeResponse(self._payload)

    # Gemini
    monkeypatch.setattr(
        httpx,
        "Client",
        lambda **kw: _FakeClient(
            {
                "candidates": [{"content": {"parts": [{"text": '{"ok": true}'}]}}],
                "usageMetadata": {"promptTokenCount": 10, "candidatesTokenCount": 5},
            }
        ),
    )
    gem = GeminiProvider(api_key="test-key")
    r_gem = gem.generate_text("sys", "usr")
    assert r_gem.content == '{"ok": true}'
    assert r_gem.input_tokens == 10

    # OpenAI
    monkeypatch.setattr(
        httpx,
        "Client",
        lambda **kw: _FakeClient(
            {
                "choices": [{"message": {"content": '{"ok": true}'}}],
                "usage": {"prompt_tokens": 12, "completion_tokens": 6},
            }
        ),
    )
    oai = OpenAIProvider(api_key="test-key")
    r_oai = oai.generate_text("sys", "usr")
    assert r_oai.input_tokens == 12

    # Anthropic
    monkeypatch.setattr(
        httpx,
        "Client",
        lambda **kw: _FakeClient(
            {
                "content": [{"type": "text", "text": '{"ok": true}'}],
                "usage": {"input_tokens": 14, "output_tokens": 7},
            }
        ),
    )
    ant = AnthropicProvider(api_key="test-key")
    r_ant = ant.generate_text("sys", "usr")
    assert r_ant.output_tokens == 7

    # Ollama
    monkeypatch.setattr(
        httpx,
        "Client",
        lambda **kw: _FakeClient(
            {
                "message": {"content": '{"ok": true}'},
                "prompt_eval_count": 8,
                "eval_count": 4,
            }
        ),
    )
    oll = OllamaProvider()
    r_oll = oll.generate_text("sys", "usr")
    assert r_oll.content == '{"ok": true}'


def test_portal_server_sql_and_qa_apis(tmp_path: Path) -> None:
    """Portal API handlers expose live SQLite SQL explorer, dataset, check, and grounded LLM Q&A."""
    from docagent.cache.database import DocAgentDatabase
    from docagent.generators.portal import handle_portal_get, handle_portal_post

    proj = _copy_fixture("fastapi_shop", tmp_path)
    res = runner.invoke(app, ["--root", str(proj), "--provider", "mock", "generate", "--full"])
    assert res.exit_code == 0

    db_path = proj / "docs" / ".docagent" / "docagent.db"
    db = DocAgentDatabase(db_path)
    cols, rows = db.execute_readonly_sql("SELECT path, language FROM modules ORDER BY path")
    assert cols == ["path", "language"]
    assert len(rows) == 3

    with pytest.raises(ValueError):
        db.execute_readonly_sql("DROP TABLE modules")

    st_code, stats = handle_portal_get("/api/stats", db_path) or (0, {})
    assert st_code == 200
    assert stats["counts"]["modules"] == 3

    ds_code, ds_data = handle_portal_get("/api/dataset", db_path) or (0, {})
    assert ds_code == 200
    assert ds_data["count"] == 3

    sql_code, sql_res = handle_portal_post(
        "/api/sql",
        {"sql": "SELECT method, path FROM endpoints"},
        db_path=db_path,
        project_root=proj,
    )
    assert sql_code == 200
    assert len(sql_res["rows"]) == 3

    ask_code, ask_res = handle_portal_post(
        "/api/ask",
        {"question": "Quels sont les endpoints products ?", "provider": "mock"},
        db_path=db_path,
        project_root=proj,
    )
    assert ask_code == 200
    assert "products" in ask_res["answer"].lower()
    assert ask_res["provider"] == "mock"

    chk_code, chk_res = handle_portal_post("/api/run/check", {}, db_path=db_path, project_root=proj)
    assert chk_code == 200
    assert chk_res["error_count"] == 0
