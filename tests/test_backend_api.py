"""Integration tests for FastAPI backend routes, WebSocket job streaming, and versioned docs."""

from __future__ import annotations

import shutil
import time
from pathlib import Path

from fastapi.testclient import TestClient

from backend.db.models import Base
from backend.db.session import configure_database
from backend.main import app


def _setup_client(tmp_path: Path) -> TestClient:
    db_path = tmp_path / "api_test.db"
    engine = configure_database(f"sqlite:///{db_path.as_posix()}")
    Base.metadata.create_all(bind=engine)
    return TestClient(app)


def test_backend_full_project_lifecycle_and_ws_stream(tmp_path: Path) -> None:
    """Exercise project CRUD, async generate + WS stream, docs GET/PUT versioning, drift, and estimate."""
    fixture_src = Path("tests/fixtures/fastapi_shop")
    repo_dir = tmp_path / "shop_repo"
    shutil.copytree(fixture_src, repo_dir)

    client = _setup_client(tmp_path)

    # Providers metadata never leaks secrets
    prov_resp = client.get("/providers")
    assert prov_resp.status_code == 200
    assert {p["name"] for p in prov_resp.json()} >= {"gemini", "openai", "anthropic", "ollama", "mock"}

    # Create project
    create_resp = client.post(
        "/projects",
        json={
            "name": "FastAPI Shop Backend Test",
            "root_path": str(repo_dir),
            "language": "fr",
            "provider": "mock",
        },
    )
    assert create_resp.status_code == 201, create_resp.text
    project_id = create_resp.json()["id"]

    assert client.get(f"/projects/{project_id}").status_code == 200

    # Estimate cost
    est_resp = client.post("/estimate", json={"project_id": project_id, "provider": "gemini"})
    assert est_resp.status_code == 200
    assert est_resp.json()["modules_count"] == 3

    # Trigger async generation job
    gen_resp = client.post(f"/projects/{project_id}/generate", json={"mode": "full", "provider": "mock"})
    assert gen_resp.status_code == 202
    job_id = gen_resp.json()["id"]

    # Stream job over WebSocket until completion
    events = []
    with client.websocket_connect(f"/jobs/{job_id}/stream") as ws:
        for _ in range(10):
            data = ws.receive_json()
            events.append(data)
            if data.get("status") in {"completed", "failed"}:
                break

    assert any(ev.get("status") == "completed" for ev in events)

    # Verify job final state via GET /jobs/{id}
    for _ in range(20):
        job = client.get(f"/jobs/{job_id}").json()
        if job["status"] == "completed":
            break
        time.sleep(0.05)
    assert job["status"] == "completed"
    assert job["progress"] == 100
    assert job["modules_processed"] == 3

    # Docs listing, GET, and PUT versioning
    docs_list = client.get(f"/projects/{project_id}/docs").json()
    assert any(d["path"] == "README.md" for d in docs_list)

    readme_get = client.get(f"/projects/{project_id}/docs/README.md")
    assert readme_get.status_code == 200
    assert readme_get.json()["version"] == 1

    readme_put = client.put(
        f"/projects/{project_id}/docs/README.md",
        json={"content": readme_get.json()["content"] + "\nManual UI edit\n", "doc_type": "readme"},
    )
    assert readme_put.status_code == 200
    assert readme_put.json()["version"] == 2
    assert len(readme_put.json()["versions"]) == 2

    v1_id = readme_get.json()["id"]
    v1_fetch = client.get(f"/projects/{project_id}/doc-versions/{v1_id}")
    assert v1_fetch.status_code == 200
    assert v1_fetch.json()["version"] == 1
    assert "Manual UI edit" not in v1_fetch.json()["content"]

    # OpenAPI JSON preview
    oa_resp = client.get(f"/projects/{project_id}/openapi")
    assert oa_resp.status_code == 200
    assert "/products" in oa_resp.json()["paths"]

    # Clean check
    chk_resp = client.post(f"/projects/{project_id}/check")
    assert chk_resp.status_code == 200
    assert chk_resp.json()["error_count"] == 0

    # Introduce drift in code -> check persists error into drift_issues
    routes_file = repo_dir / "app" / "api" / "routes.py"
    routes_file.write_text(
        routes_file.read_text(encoding="utf-8").replace("in_stock: bool = False", ""),
        encoding="utf-8",
    )
    chk_fail = client.post(f"/projects/{project_id}/check").json()
    assert chk_fail["error_count"] >= 1
    drift_list = client.get(f"/projects/{project_id}/drift?severity=error").json()
    assert len(drift_list) >= 1

    # Project Health & Grounded AI Assistant
    health_resp = client.get(f"/projects/{project_id}/health")
    assert health_resp.status_code == 200
    assert health_resp.json()["score"] < 100

    ask_resp = client.post(
        f"/projects/{project_id}/ask",
        json={"question": "Quels sont les endpoints products ?", "provider": "mock"},
    )
    assert ask_resp.status_code == 200
    assert "products" in ask_resp.json()["answer"].lower()

    # Dashboard
    dash = client.get("/dashboard").json()
    assert dash["projects_count"] >= 1
    assert "health_score" in dash


def test_backend_eval_routes(tmp_path: Path) -> None:
    """POST /eval/run and GET /eval/{id} run evaluation on datasets/ and persist results."""
    client = _setup_client(tmp_path)
    eval_resp = client.post("/eval/run", json={"datasets_dir": "datasets", "provider": "mock", "lang": "en"})
    assert eval_resp.status_code == 201, eval_resp.text
    eval_data = eval_resp.json()
    assert eval_data["endpoint_precision"] == 1.0
    assert eval_data["endpoint_recall"] == 1.0
    assert eval_data["drift_detection_accuracy"] == 1.0
    assert eval_data["rouge_l"] > 0.0

    fetched = client.get(f"/eval/{eval_data['id']}")
    assert fetched.status_code == 200
    assert fetched.json()["id"] == eval_data["id"]
