"""Per-module Markdown documentation generator using IR + LLMProvider."""

from __future__ import annotations

import json
from dataclasses import dataclass
from pathlib import Path
from typing import Any

from jinja2 import Environment, FileSystemLoader

from docagent.ir.models import ModuleIR, SymbolIR
from docagent.llm.base import LLMProvider, batch_modules_by_tokens
from docagent.llm.prompt_loader import load_prompt
from docagent.llm.schemas import ModuleDocDraft, SymbolDocDraft

_TEMPLATE_DIR = Path(__file__).resolve().parent.parent / "templates"


@dataclass
class _RenderedSymbol:
    """Internal template view model for a symbol and its children."""

    qualified_name: str
    kind: Any
    signature: str
    visibility: Any
    return_type: str | None
    location: Any
    summary: str
    usage_notes: str
    parameters: list[dict[str, Any]]
    children: list[_RenderedSymbol]


def module_doc_relative_path(module_path: str) -> str:
    """Map a source module POSIX path to its Markdown path inside `docs/modules/`."""
    return str(Path(module_path).with_suffix(".md").as_posix())


def enrich_modules_with_llm(
    modules: list[ModuleIR],
    provider: LLMProvider,
    lang: str = "fr",
    max_tokens_per_batch: int = 6000,
) -> dict[str, ModuleDocDraft]:
    """Generate structured ModuleDocDraft objects using batched/module LLM calls."""
    if not modules:
        return {}

    system_prompt = load_prompt("module_doc", version="v1")
    drafts: dict[str, ModuleDocDraft] = {}

    batches = batch_modules_by_tokens(modules, max_tokens_per_batch=max_tokens_per_batch)
    for batch in batches:
        for mod in batch:
            compact_ir = mod.model_dump(mode="json")
            user_prompt = (
                f"TARGET_LANG={lang}\n"
                f"Document the following module strictly using only facts in IR_JSON.\n"
                f"IR_JSON: {json.dumps(compact_ir, ensure_ascii=False)}"
            )
            draft, _ = provider.generate_structured(
                system_prompt=system_prompt,
                user_prompt=user_prompt,
                response_model=ModuleDocDraft,
            )
            drafts[mod.path] = draft

    return drafts


def _build_symbol_view(
    sym: SymbolIR,
    draft_map: dict[str, SymbolDocDraft],
    lang: str,
) -> _RenderedSymbol:
    """Merge deterministic SymbolIR facts with LLM natural-language notes."""
    draft = draft_map.get(sym.id)
    summary = (
        draft.summary
        if draft and draft.summary
        else (sym.docstring or (f"Symbole `{sym.name}`." if lang == "fr" else f"Symbol `{sym.name}`."))
    )
    usage_notes = draft.usage_notes if draft else ""
    param_notes = draft.parameter_notes if draft else {}

    rendered_params: list[dict[str, Any]] = []
    for p in sym.parameters:
        rendered_params.append(
            {
                "name": p.name,
                "type_annotation": p.type_annotation,
                "required": p.required,
                "default_value": p.default_value,
                "description": p.description or param_notes.get(p.name, ""),
            }
        )

    children = [_build_symbol_view(c, draft_map, lang) for c in sym.children]
    return _RenderedSymbol(
        qualified_name=sym.qualified_name,
        kind=sym.kind,
        signature=sym.signature,
        visibility=sym.visibility,
        return_type=sym.return_type,
        location=sym.location,
        summary=summary,
        usage_notes=usage_notes,
        parameters=rendered_params,
        children=children,
    )


def render_module_markdown(
    module: ModuleIR,
    draft: ModuleDocDraft | None = None,
    lang: str = "fr",
) -> str:
    """Render deterministic Markdown documentation for a single ModuleIR."""
    env = Environment(loader=FileSystemLoader(str(_TEMPLATE_DIR)), autoescape=False)
    template = env.get_template("module_doc.md.j2")
    is_fr = lang == "fr"

    draft_map: dict[str, SymbolDocDraft] = {}
    if draft is not None:
        draft_map = {s.symbol_id: s for s in draft.symbols}

    overview = (
        draft.overview
        if draft and draft.overview
        else (
            module.docstring
            or (
                f"Module `{module.path}` ({module.language.value})."
                if is_fr
                else f"Module `{module.path}` ({module.language.value})."
            )
        )
    )
    key_concepts = draft.key_concepts if draft else []
    symbols = [_build_symbol_view(sym, draft_map, lang) for sym in module.symbols]

    return template.render(
        module=module,
        overview=overview,
        key_concepts=key_concepts,
        symbols=symbols,
        label_path="Chemin" if is_fr else "Path",
        label_lang="Langage" if is_fr else "Language",
        label_layer="Couche" if is_fr else "Layer",
        heading_overview="Aperçu" if is_fr else "Overview",
        label_concepts="Concepts clés" if is_fr else "Key concepts",
        heading_deps="Dépendances" if is_fr else "Dependencies",
        col_target="Cible" if is_fr else "Target",
        col_kind="Type" if is_fr else "Kind",
        col_symbols="Symboles" if is_fr else "Symbols",
        col_scope="Portée" if is_fr else "Scope",
        heading_schemas="Schémas & Modèles" if is_fr else "Schemas & Models",
        col_field="Champ" if is_fr else "Field",
        col_type="Type",
        col_required="Requis" if is_fr else "Required",
        col_default="Défaut" if is_fr else "Default",
        label_values="Valeurs" if is_fr else "Values",
        heading_symbols="Symboles" if is_fr else "Symbols",
        label_no_symbols="Aucun symbole public détecté." if is_fr else "No symbols detected.",
        label_visibility="Visibilité" if is_fr else "Visibility",
        label_returns="Retour" if is_fr else "Returns",
        label_location="Source" if is_fr else "Location",
        col_param="Paramètre" if is_fr else "Parameter",
        col_desc="Description",
    )


def generate_module_docs(
    modules: list[ModuleIR],
    output_dir: Path,
    drafts: dict[str, ModuleDocDraft] | None = None,
    lang: str = "fr",
    dry_run: bool = False,
) -> dict[Path, str]:
    """Render and optionally write Markdown files for a list of ModuleIRs."""
    drafts_map = drafts or {}
    files: dict[Path, str] = {}
    for mod in sorted(modules, key=lambda m: m.path):
        rel_md = module_doc_relative_path(mod.path)
        target = output_dir / rel_md
        content = render_module_markdown(mod, draft=drafts_map.get(mod.path), lang=lang)
        files[target] = content

    if not dry_run:
        for path, content in files.items():
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(content, encoding="utf-8")
    return files
