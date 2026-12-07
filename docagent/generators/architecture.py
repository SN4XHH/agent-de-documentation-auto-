"""Architecture document generator with dependency graph, layer detection, and Mermaid diagrams."""

from __future__ import annotations

import json
import re
from pathlib import Path
from typing import Any

from jinja2 import Environment, FileSystemLoader

from docagent.ir.models import LayerKind, ModuleIR, ProjectIR
from docagent.llm.base import LLMProvider
from docagent.llm.prompt_loader import load_prompt
from docagent.llm.schemas import ArchitectureDraft

_TEMPLATE_DIR = Path(__file__).resolve().parent.parent / "templates"


def _safe_node_id(path: str) -> str:
    """Create a deterministic Mermaid-safe identifier from a module path."""
    cleaned = re.sub(r"[^a-zA-Z0-9_]", "_", path)
    if cleaned and cleaned[0].isdigit():
        cleaned = f"m_{cleaned}"
    return cleaned or "mod"


def resolve_internal_dependencies(project: ProjectIR) -> list[tuple[str, str]]:
    """Resolve import targets in ProjectIR to internal module paths deterministically."""
    by_dotted: dict[str, str] = {mod.name: mod.path for mod in project.modules}
    by_stem: dict[str, str] = {Path(mod.path).with_suffix("").as_posix(): mod.path for mod in project.modules}
    edges: set[tuple[str, str]] = set()

    for mod in project.modules:
        mod_dir = Path(mod.path).parent
        for dep in mod.dependencies:
            target = dep.target_module
            resolved: str | None = None

            if target in by_dotted:
                resolved = by_dotted[target]
            elif target.startswith("."):
                # Relative Python or TS/JS import
                clean_rel = target.lstrip(".")
                if target.startswith(("./", "../")):
                    candidate = (mod_dir / target).as_posix()
                    norm_candidate = str(Path(candidate))
                    for k, v in by_stem.items():
                        if k == norm_candidate or k.endswith(f"/{clean_rel}"):
                            resolved = v
                            break
                elif clean_rel in by_dotted:
                    resolved = by_dotted[clean_rel]
                else:
                    for dotted, path in by_dotted.items():
                        if dotted.endswith(f".{clean_rel}") or dotted == clean_rel:
                            resolved = path
                            break
            else:
                for dotted, path in by_dotted.items():
                    if dotted == target or dotted.startswith(f"{target}."):
                        resolved = path
                        break

            if resolved and resolved != mod.path:
                edges.add((mod.path, resolved))

    return sorted(edges)


def build_component_mermaid(project: ProjectIR, edges: list[tuple[str, str]]) -> str:
    """Build a Mermaid flowchart grouping modules by architectural layer."""
    lines = ["flowchart TD"]
    grouped: dict[LayerKind, list[ModuleIR]] = {}
    for mod in sorted(project.modules, key=lambda m: m.path):
        grouped.setdefault(mod.layer, []).append(mod)

    for layer in sorted(grouped, key=lambda item: item.value):
        mods = grouped[layer]
        lines.append(f'  subgraph layer_{layer.value}["Layer: {layer.value}"]')
        for mod in mods:
            nid = _safe_node_id(mod.path)
            lines.append(f'    {nid}["{mod.path}"]')
        lines.append("  end")

    for src, dst in edges:
        lines.append(f"  {_safe_node_id(src)} --> {_safe_node_id(dst)}")

    if not project.modules:
        lines.append('  empty["No modules scanned"]')
    return "\n".join(lines)


def build_sequence_mermaid(project: ProjectIR) -> str:
    """Build a Mermaid sequenceDiagram illustrating a typical request flow."""
    has_api = bool(project.endpoints or project.layers.get(LayerKind.API))
    has_service = bool(project.layers.get(LayerKind.SERVICE))
    has_data = bool(project.layers.get(LayerKind.DATA) or project.layers.get(LayerKind.DOMAIN))

    lines = ["sequenceDiagram", "  actor Client"]
    if has_api:
        ep_label = project.endpoints[0].id if project.endpoints else "HTTP Request"
        lines.append("  participant API as API Layer")
        if has_service:
            lines.append("  participant Service as Service Layer")
        if has_data:
            lines.append("  participant Data as Data / Domain Layer")

        lines.append(f"  Client->>API: {ep_label}")
        if has_service and has_data:
            lines.append("  API->>Service: Validate & dispatch")
            lines.append("  Service->>Data: Load / persist entities")
            lines.append("  Data-->>Service: Domain model / result")
            lines.append("  Service-->>API: DTO / response payload")
        elif has_service:
            lines.append("  API->>Service: Execute business logic")
            lines.append("  Service-->>API: Result payload")
        elif has_data:
            lines.append("  API->>Data: Query / update models")
            lines.append("  Data-->>API: Serialized schema")
        lines.append("  API-->>Client: HTTP 200 / JSON")
    else:
        lines.append("  participant Entry as Entry Module")
        lines.append("  participant Core as Core Modules")
        lines.append("  Client->>Entry: Invoke command / call")
        lines.append("  Entry->>Core: Process data")
        lines.append("  Core-->>Entry: Return result")
        lines.append("  Entry-->>Client: Output")

    return "\n".join(lines)


def build_er_mermaid(project: ProjectIR) -> str | None:
    """Build a Mermaid erDiagram when data schemas/models are present."""
    if not project.schemas:
        return None
    lines = ["erDiagram"]
    for name in sorted(project.schemas)[:15]:
        sc = project.schemas[name]
        safe_name = re.sub(r"[^a-zA-Z0-9_]", "_", name)
        lines.append(f"  {safe_name} {{")
        for field in sc.fields[:12]:
            ftype = re.sub(r"[^a-zA-Z0-9_]", "_", field.type_annotation or "any")
            fname = re.sub(r"[^a-zA-Z0-9_]", "_", field.name)
            lines.append(f"    {ftype} {fname}")
        lines.append("  }")
        for field in sc.fields:
            if field.nested_ref and field.nested_ref in project.schemas:
                target = re.sub(r"[^a-zA-Z0-9_]", "_", field.nested_ref)
                lines.append(f'  {safe_name} ||--o{{ {target} : "{field.name}"')
    return "\n".join(lines)


def infer_conventions(project: ProjectIR, lang: str = "fr") -> list[str]:
    """Deterministically infer architectural conventions from the ProjectIR."""
    conventions: list[str] = []
    langs = sorted({m.language.value for m in project.modules})
    frameworks = sorted({e.framework.value for e in project.endpoints})
    layers_present = sorted({m.layer.value for m in project.modules if m.layer != LayerKind.UNKNOWN})

    if lang == "fr":
        if langs:
            conventions.append(f"Langages utilisés : {', '.join(langs)}.")
        if frameworks:
            conventions.append(f"Framework(s) API détecté(s) : {', '.join(frameworks)}.")
        if layers_present:
            conventions.append(f"Architecture en couches observée : {', '.join(layers_present)}.")
        if project.schemas:
            conventions.append(
                f"{len(project.schemas)} schéma(s) de données typé(s) détecté(s) (Pydantic / DTO / Interfaces / ORM)."
            )
    else:
        if langs:
            conventions.append(f"Languages used: {', '.join(langs)}.")
        if frameworks:
            conventions.append(f"Detected API framework(s): {', '.join(frameworks)}.")
        if layers_present:
            conventions.append(f"Observed architectural layers: {', '.join(layers_present)}.")
        if project.schemas:
            conventions.append(f"{len(project.schemas)} typed data schema(s) detected (Pydantic / DTO / Interfaces / ORM).")
    return conventions


def generate_architecture_doc(
    project: ProjectIR,
    output_path: Path,
    provider: LLMProvider | None = None,
    lang: str = "fr",
    dry_run: bool = False,
) -> str:
    """Generate `docs/ARCHITECTURE.md` with layers, Mermaid diagrams, and conventions."""
    edges = resolve_internal_dependencies(project)
    component_mermaid = build_component_mermaid(project, edges)
    sequence_mermaid = build_sequence_mermaid(project)
    er_mermaid = build_er_mermaid(project)

    draft: ArchitectureDraft | None = None
    if provider is not None:
        summary_ir = {
            "project_name": project.project_name,
            "modules_count": len(project.modules),
            "endpoints_count": len(project.endpoints),
            "layers": {k.value: v for k, v in project.layers.items()},
            "dependencies": edges[:50],
            "schemas": sorted(project.schemas.keys()),
        }
        system_prompt = load_prompt("architecture", version="v1")
        user_prompt = (
            f"TARGET_LANG={lang}\n"
            f"Summarize the project architecture strictly from IR_JSON.\n"
            f"IR_JSON: {json.dumps(summary_ir, ensure_ascii=False)}"
        )
        draft, _ = provider.generate_structured(
            system_prompt=system_prompt,
            user_prompt=user_prompt,
            response_model=ArchitectureDraft,
        )

    is_fr = lang == "fr"
    layer_rows: list[dict[str, Any]] = []
    for layer in sorted(project.layers, key=lambda item: item.value):
        mod_paths = project.layers[layer]
        role = (
            draft.layer_responsibilities.get(layer.value, "")
            if draft
            else (f"Couche `{layer.value}`" if is_fr else f"`{layer.value}` layer")
        )
        layer_rows.append(
            {
                "layer": layer.value,
                "count": len(mod_paths),
                "modules_str": ", ".join(f"`{p}`" for p in mod_paths[:8]),
                "role": role,
            }
        )

    conventions = (
        draft.conventions_and_decisions
        if draft and draft.conventions_and_decisions
        else infer_conventions(project, lang=lang)
    )
    executive_summary = (
        draft.executive_summary
        if draft
        else (
            f"Vue d'architecture de **{project.project_name}** couvrant {len(project.modules)} module(s)."
            if is_fr
            else f"Architecture overview of **{project.project_name}** covering {len(project.modules)} module(s)."
        )
    )
    request_flow = (
        draft.request_flow_explanation
        if draft
        else (
            "Le diagramme ci-dessus illustre le cheminement d'une requête typique à travers les couches."
            if is_fr
            else "The diagram above illustrates a typical request flow across architectural layers."
        )
    )

    env = Environment(loader=FileSystemLoader(str(_TEMPLATE_DIR)), autoescape=False)
    template = env.get_template("architecture.md.j2")
    rendered = template.render(
        title=f"Architecture — {project.project_name}",
        executive_summary=executive_summary,
        heading_layers="Couches applicatives" if is_fr else "Architectural Layers",
        col_layer="Couche" if is_fr else "Layer",
        col_count="Modules",
        col_modules="Fichiers" if is_fr else "Files",
        col_role="Responsabilité" if is_fr else "Responsibility",
        layer_rows=layer_rows,
        heading_component_diagram="Vue des composants" if is_fr else "Component Diagram",
        component_mermaid=component_mermaid,
        heading_sequence_diagram="Flux d'une requête type" if is_fr else "Typical Request Flow",
        sequence_mermaid=sequence_mermaid,
        request_flow_explanation=request_flow,
        heading_er_diagram="Modèles & Schémas de données" if is_fr else "Data Models & Schemas",
        er_mermaid=er_mermaid,
        heading_decisions="Décisions et conventions" if is_fr else "Decisions and Conventions",
        conventions=conventions,
    )

    if not dry_run:
        output_path.parent.mkdir(parents=True, exist_ok=True)
        output_path.write_text(rendered, encoding="utf-8")
    return rendered
