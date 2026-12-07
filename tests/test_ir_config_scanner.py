"""Unit tests for IR models, config loading, and repository scanner."""

from __future__ import annotations

from pathlib import Path

from docagent.config import load_config, render_default_config_yaml
from docagent.ir.models import (
    EndpointIR,
    FrameworkKind,
    HttpMethod,
    Language,
    LayerKind,
    ModuleIR,
    ProjectIR,
    SourceLocation,
    SymbolIR,
    SymbolKind,
)
from docagent.scanner.scanner import RepositoryScanner


def test_default_config_and_env_overrides(tmp_path: Path, monkeypatch: object) -> None:
    """load_config reads docagent.yaml and applies environment overrides."""
    yaml_text = render_default_config_yaml("SampleApp")
    (tmp_path / "docagent.yaml").write_text(yaml_text, encoding="utf-8")

    import pytest

    assert isinstance(monkeypatch, pytest.MonkeyPatch)
    monkeypatch.setenv("DOCAGENT_PROVIDER", "openai")
    monkeypatch.setenv("DOCAGENT_MODEL", "gpt-4o-mini")
    monkeypatch.setenv("DOCAGENT_LANG", "en")

    cfg = load_config(root=tmp_path)
    assert cfg.project.name == "SampleApp"
    assert cfg.llm.provider == "openai"
    assert cfg.llm.model == "gpt-4o-mini"
    assert cfg.language == "en"


def test_scanner_respects_gitignore_and_docagentignore(tmp_path: Path) -> None:
    """RepositoryScanner excludes ignored files, binary files, and unknown extensions."""
    (tmp_path / ".gitignore").write_text("ignored_dir/\n*.secret.py\n", encoding="utf-8")
    (tmp_path / ".docagentignore").write_text("skip_me.ts\n", encoding="utf-8")

    (tmp_path / "src").mkdir()
    (tmp_path / "src" / "main.py").write_text("def hello() -> str:\n    return 'hi'\n", encoding="utf-8")
    (tmp_path / "src" / "skip_me.ts").write_text("export const x = 1;\n", encoding="utf-8")
    (tmp_path / "src" / "app.secret.py").write_text("SECRET = '123'\n", encoding="utf-8")
    (tmp_path / "src" / "binary.py").write_bytes(b"\x00\x01\x02binary")
    (tmp_path / "src" / "notes.txt").write_text("not code", encoding="utf-8")
    (tmp_path / "ignored_dir").mkdir()
    (tmp_path / "ignored_dir" / "bad.py").write_text("x = 1\n", encoding="utf-8")

    scanner = RepositoryScanner(tmp_path)
    files = scanner.scan()
    rel_paths = [f.relative_path for f in files]

    assert rel_paths == ["src/main.py"]
    assert files[0].language == Language.PYTHON
    assert len(files[0].sha256) == 64


def test_project_ir_deterministic_sorting() -> None:
    """ProjectIR.sort_deterministic sorts modules, symbols, endpoints, and layers."""
    mod_b = ModuleIR(
        path="z_mod.py",
        name="z_mod",
        language=Language.PYTHON,
        sha256="b" * 64,
        symbols=[
            SymbolIR(
                id="z_mod.py::b",
                name="b",
                qualified_name="b",
                kind=SymbolKind.FUNCTION,
                signature="def b()",
                location=SourceLocation(file_path="z_mod.py", start_line=10, end_line=12),
            ),
            SymbolIR(
                id="z_mod.py::a",
                name="a",
                qualified_name="a",
                kind=SymbolKind.FUNCTION,
                signature="def a()",
                location=SourceLocation(file_path="z_mod.py", start_line=2, end_line=4),
            ),
        ],
    )
    mod_a = ModuleIR(
        path="a_mod.py",
        name="a_mod",
        language=Language.PYTHON,
        sha256="a" * 64,
    )
    ep_b = EndpointIR(
        id="POST /users",
        framework=FrameworkKind.FASTAPI,
        method=HttpMethod.POST,
        path="/users",
        handler_name="create_user",
        module_path="z_mod.py",
        location=SourceLocation(file_path="z_mod.py", start_line=1, end_line=2),
    )
    ep_a = EndpointIR(
        id="GET /items",
        framework=FrameworkKind.FASTAPI,
        method=HttpMethod.GET,
        path="/items",
        handler_name="list_items",
        module_path="a_mod.py",
        location=SourceLocation(file_path="a_mod.py", start_line=1, end_line=2),
    )
    project = ProjectIR(
        project_name="Demo",
        root_path="/tmp/demo",
        modules=[mod_b, mod_a],
        endpoints=[ep_b, ep_a],
        layers={LayerKind.SERVICE: ["z_mod.py", "a_mod.py"]},
    )
    project.sort_deterministic()

    assert [m.path for m in project.modules] == ["a_mod.py", "z_mod.py"]
    assert [s.name for s in project.modules[1].symbols] == ["a", "b"]
    assert [e.path for e in project.endpoints] == ["/items", "/users"]
    assert project.layers[LayerKind.SERVICE] == ["a_mod.py", "z_mod.py"]
