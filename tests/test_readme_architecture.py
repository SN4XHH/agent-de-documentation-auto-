"""Tests for non-destructive README updates and Mermaid architecture generation."""

from __future__ import annotations

from pathlib import Path

from docagent.analyzers.registry import AnalyzerRegistry
from docagent.generators.architecture import generate_architecture_doc
from docagent.generators.readme import generate_readme
from docagent.ir.models import Language, LayerKind, ProjectIR
from docagent.llm.providers import MockLLMProvider
from docagent.scanner.scanner import ScannedFile, compute_sha256


def _build_layered_project(tmp_path: Path) -> ProjectIR:
    files = {
        "app/api/routes.py": (
            "from app.services.billing import charge\n\n"
            "def pay(amount: float) -> bool:\n    return charge(amount)\n"
        ),
        "app/services/billing.py": (
            "from app.models.invoice import Invoice\n\n"
            "def charge(amount: float) -> bool:\n    return amount > 0\n"
        ),
        "app/models/invoice.py": (
            "from pydantic import BaseModel\n\n"
            "class Invoice(BaseModel):\n    id: int\n    total: float\n"
        ),
    }
    registry = AnalyzerRegistry()
    modules = []
    schemas = {}
    layers: dict[LayerKind, list[str]] = {}
    for rel, code in files.items():
        full = tmp_path / rel
        full.parent.mkdir(parents=True, exist_ok=True)
        full.write_text(code, encoding="utf-8")
        sf = ScannedFile(
            absolute_path=full,
            relative_path=rel,
            language=Language.PYTHON,
            sha256=compute_sha256(code.encode("utf-8")),
            size_bytes=len(code),
        )
        mod = registry.analyze(sf)
        modules.append(mod)
        for sc in mod.schemas:
            schemas[sc.name] = sc
        layers.setdefault(mod.layer, []).append(mod.path)

    project = ProjectIR(
        project_name="BillingApp",
        root_path=str(tmp_path),
        modules=modules,
        schemas=schemas,
        layers=layers,
    )
    project.sort_deterministic()
    return project


def test_readme_preserves_manual_sections_byte_for_byte(tmp_path: Path) -> None:
    """Manual text outside DocAgent markers must remain 100% intact across regenerations."""
    project = _build_layered_project(tmp_path)
    readme_path = tmp_path / "README.md"

    manual_header = "# Custom Banner\n\nHand-written intro with exact spacing:   keep me!\n\n"
    manual_footer = "\n\n## Custom License\n\nCopyright (c) 2026 — Do NOT touch this footer.\n"
    initial_readme = (
        manual_header
        + "## Présentation\n\n<!-- docagent:start:presentation -->\nOLD TEXT\n<!-- docagent:end:presentation -->\n\n"
        + "## Hand Section\n\nUntouched manual paragraph.\n\n"
        + "## Structure du projet\n\n<!-- docagent:start:structure -->\nOLD TREE\n<!-- docagent:end:structure -->"
        + manual_footer
    )
    readme_path.write_text(initial_readme, encoding="utf-8")

    updated = generate_readme(project, readme_path, provider=MockLLMProvider(), lang="fr")
    assert updated.startswith(manual_header)
    assert "## Hand Section\n\nUntouched manual paragraph." in updated
    assert updated.endswith(manual_footer)
    assert "OLD TEXT" not in updated
    assert "OLD TREE" not in updated
    assert "app/api/routes.py" in updated


def test_readme_created_with_six_sections_if_missing(tmp_path: Path) -> None:
    """When README.md does not exist, it is created with all 6 managed sections."""
    project = _build_layered_project(tmp_path)
    readme_path = tmp_path / "README.md"
    content = generate_readme(project, readme_path, provider=MockLLMProvider(), lang="fr")

    for section in ("presentation", "installation", "utilisation", "structure", "api", "contribution"):
        assert f"<!-- docagent:start:{section} -->" in content
        assert f"<!-- docagent:end:{section} -->" in content


def test_architecture_generates_mermaid_and_conventions(tmp_path: Path) -> None:
    """Architecture generator emits component, sequence, and ER Mermaid diagrams."""
    project = _build_layered_project(tmp_path)
    arch_path = tmp_path / "docs" / "ARCHITECTURE.md"
    content = generate_architecture_doc(project, arch_path, provider=MockLLMProvider(), lang="fr")

    assert arch_path.is_file()
    assert "```mermaid\nflowchart TD" in content
    assert "```mermaid\nsequenceDiagram" in content
    assert "```mermaid\nerDiagram" in content
    assert "Décisions et conventions" in content
    assert "app_api_routes_py --> app_services_billing_py" in content
