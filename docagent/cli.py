"""Typer CLI entrypoint with Rich terminal interface for DocAgent."""

from __future__ import annotations

import difflib
import json
import webbrowser
from dataclasses import dataclass
from pathlib import Path
from typing import Annotated

import typer
from dotenv import load_dotenv
from rich.console import Console
from rich.panel import Panel
from rich.syntax import Syntax
from rich.table import Table

from docagent.cache.database import DocAgentDatabase
from docagent.config import (
    DEFAULT_CONFIG_FILENAME,
    DocAgentConfig,
    LanguageCode,
    ProviderName,
    load_config,
    render_default_config_yaml,
)
from docagent.drift.detector import DriftReport
from docagent.generators.portal import create_portal_server
from docagent.pipeline import run_check, run_diff, run_generate

load_dotenv()

app = typer.Typer(
    name="docagent",
    help="DocAgent — Agent CLI autonome de maintenance documentaire (IR statique + LLM + OpenAPI + Drift).",
    no_args_is_help=True,
    rich_markup_mode="rich",
)
console = Console()


@dataclass
class CLIState:
    """Global CLI overrides shared across subcommands."""

    dry_run: bool = False
    verbose: bool = False
    provider: ProviderName | None = None
    model: str | None = None
    lang: LanguageCode | None = None
    root: Path = Path(".")


def _load_effective_config(
    state: CLIState,
    provider: ProviderName | None = None,
    model: str | None = None,
    lang: LanguageCode | None = None,
) -> DocAgentConfig:
    """Load `docagent.yaml` and apply global or command-level CLI overrides."""
    config = load_config(root=state.root)
    eff_provider = provider or state.provider
    eff_model = model or state.model
    eff_lang = lang or state.lang
    if eff_provider is not None:
        config.llm.provider = eff_provider
    if eff_model is not None:
        config.llm.model = eff_model
    if eff_lang is not None:
        config.language = eff_lang
    return config


def _render_drift_table(report: DriftReport) -> None:
    """Render a colored Rich summary table of drift issues."""
    summary_color = "red" if report.error_count else ("yellow" if report.warning_count else "green")
    console.print(
        Panel(
            f"[bold]Errors:[/bold] {report.error_count}  ·  "
            f"[bold]Warnings:[/bold] {report.warning_count}  ·  "
            f"[bold]Info:[/bold] {report.info_count}",
            title=f"Drift Report — {report.project_name}",
            border_style=summary_color,
        )
    )
    if not report.issues:
        console.print("[green]Aucun écart détecté entre le code et la documentation.[/green]")
        return

    table = Table(show_header=True, header_style="bold cyan")
    table.add_column("Severity", width=10)
    table.add_column("Category", width=22)
    table.add_column("Target", width=32)
    table.add_column("Message")

    style_map = {"error": "bold red", "warning": "yellow", "info": "cyan"}
    for issue in report.issues:
        sev_style = style_map.get(issue.severity, "white")
        table.add_row(
            f"[{sev_style}]{issue.severity.upper()}[/{sev_style}]",
            issue.category.value,
            issue.target,
            issue.message,
        )
    console.print(table)


@app.callback()
def main(
    ctx: typer.Context,
    dry_run: Annotated[bool, typer.Option("--dry-run", help="Simuler sans écrire sur disque.")] = False,
    verbose: Annotated[bool, typer.Option("--verbose", "-v", help="Afficher les détails d'exécution.")] = False,
    provider: Annotated[
        ProviderName | None, typer.Option("--provider", help="Fournisseur LLM (gemini, openai, anthropic, ollama, mock).")
    ] = None,
    model: Annotated[str | None, typer.Option("--model", help="Nom du modèle LLM à utiliser.")] = None,
    lang: Annotated[LanguageCode | None, typer.Option("--lang", help="Langue de génération (fr|en).")] = None,
    root: Annotated[Path, typer.Option("--root", help="Répertoire racine du projet cible.")] = Path("."),
) -> None:
    """Configure les options globales de DocAgent."""
    ctx.obj = CLIState(
        dry_run=dry_run,
        verbose=verbose,
        provider=provider,
        model=model,
        lang=lang,
        root=root.resolve(),
    )


@app.command()
def init(
    ctx: typer.Context,
    force: Annotated[bool, typer.Option("--force", help="Écraser un docagent.yaml existant.")] = False,
) -> None:
    """Génère `docagent.yaml` avec des valeurs par défaut commentées."""
    state: CLIState = ctx.obj or CLIState(root=Path.cwd())
    target = state.root / DEFAULT_CONFIG_FILENAME
    if target.exists() and not force:
        console.print(f"[yellow]{DEFAULT_CONFIG_FILENAME} existe déjà (utilisez --force pour écraser).[/yellow]")
        raise typer.Exit(code=0)

    content = render_default_config_yaml(project_name=state.root.name)
    if state.dry_run:
        console.print(Panel(Syntax(content, "yaml", theme="monokai"), title=f"[dry-run] {target}"))
        return

    target.write_text(content, encoding="utf-8")
    console.print(f"[green]Créé :[/green] {target}")


@app.command()
def generate(
    ctx: typer.Context,
    full: Annotated[bool, typer.Option("--full", help="Régénération complète.")] = False,
    incremental: Annotated[
        bool, typer.Option("--incremental", help="Seulement les fichiers modifiés depuis le dernier commit documenté.")
    ] = False,
    estimate: Annotated[
        bool, typer.Option("--estimate", help="Afficher l'estimation de coût/tokens avant exécution.")
    ] = False,
    dry_run: Annotated[bool, typer.Option("--dry-run", help="Simuler sans écrire sur disque.")] = False,
    provider: Annotated[ProviderName | None, typer.Option("--provider", help="Fournisseur LLM.")] = None,
    model: Annotated[str | None, typer.Option("--model", help="Modèle LLM.")] = None,
    lang: Annotated[LanguageCode | None, typer.Option("--lang", help="Langue (fr|en).")] = None,
) -> None:
    """Analyse le code et génère/met à jour toute la documentation."""
    state: CLIState = ctx.obj or CLIState(root=Path.cwd())
    eff_dry_run = dry_run or state.dry_run
    use_incremental = incremental and not full
    config = _load_effective_config(state, provider=provider, model=model, lang=lang)

    if estimate:
        est_res = run_generate(
            state.root,
            config,
            incremental=use_incremental,
            dry_run=True,
            estimate_only=True,
        )
        assert est_res.cost_estimate is not None
        est = est_res.cost_estimate
        est_table = Table(title="Estimation LLM avant exécution", header_style="bold magenta")
        est_table.add_column("Paramètre")
        est_table.add_column("Valeur")
        est_table.add_row("Provider / Model", f"{est.provider} / {est.model}")
        est_table.add_row("Modules à traiter (hors cache)", str(est.modules_count))
        est_table.add_row("Cache hits SHA-256", str(est_res.cache_hits))
        est_table.add_row("Lots (batches)", str(est.batches))
        est_table.add_row("Tokens estimés (in / out)", f"{est.estimated_input_tokens} / {est.estimated_output_tokens}")
        est_table.add_row("Coût estimé (USD)", f"${est.estimated_cost_usd:.6f}")
        console.print(est_table)
        if eff_dry_run:
            return

    with console.status("[bold cyan]Analyse statique et génération de la documentation...[/bold cyan]"):
        result = run_generate(
            state.root,
            config,
            incremental=use_incremental,
            dry_run=eff_dry_run,
            estimate_only=False,
        )

    summary = Table(title=f"DocAgent — {result.project.project_name}", header_style="bold green")
    summary.add_column("Métrique")
    summary.add_column("Valeur")
    summary.add_row("Mode", "incremental" if use_incremental else "full")
    summary.add_row("Modules analysés", str(len(result.project.modules)))
    summary.add_row("Endpoints API détectés", str(len(result.project.endpoints)))
    summary.add_row("Schémas extraits", str(len(result.project.schemas)))
    summary.add_row("Cache hits SHA-256", str(result.cache_hits))
    summary.add_row("Appels LLM effectués", str(result.llm_calls))
    summary.add_row("Tokens consommés", str(result.tokens_used))
    summary.add_row("Fichiers générés", str(len(result.generated_files)))
    summary.add_row("Base SQLite", str(state.root / config.output.database_file))
    console.print(summary)

    if state.verbose:
        for path in sorted(result.generated_files):
            console.print(f"  [dim]{'[dry-run] ' if eff_dry_run else ''}→ {path}[/dim]")


@app.command()
def check(
    ctx: typer.Context,
    provider: Annotated[ProviderName | None, typer.Option("--provider", help="Fournisseur LLM.")] = None,
    lang: Annotated[LanguageCode | None, typer.Option("--lang", help="Langue (fr|en).")] = None,
) -> None:
    """Détecte les écarts code ↔ documentation sans rien écrire (exit 1 si écart critique)."""
    state: CLIState = ctx.obj or CLIState(root=Path.cwd())
    config = _load_effective_config(state, provider=provider, lang=lang)
    report = run_check(state.root, config)
    _render_drift_table(report)
    if report.has_failure(
        fail_on_error=config.drift.fail_on_error,
        fail_on_warning=config.drift.fail_on_warning,
    ):
        raise typer.Exit(code=1)


@app.command()
def diff(
    ctx: typer.Context,
    provider: Annotated[ProviderName | None, typer.Option("--provider", help="Fournisseur LLM.")] = None,
    model: Annotated[str | None, typer.Option("--model", help="Modèle LLM.")] = None,
    lang: Annotated[LanguageCode | None, typer.Option("--lang", help="Langue (fr|en).")] = None,
) -> None:
    """Affiche les changements de documentation proposés avant de les écrire."""
    state: CLIState = ctx.obj or CLIState(root=Path.cwd())
    config = _load_effective_config(state, provider=provider, model=model, lang=lang)
    diffs = run_diff(state.root, config)

    if not diffs:
        console.print("[green]Aucune modification documentaire proposée : tout est à jour.[/green]")
        return

    for path, (old_txt, new_txt) in diffs.items():
        rel = path.relative_to(state.root).as_posix() if path.is_relative_to(state.root) else str(path)
        udiff = "".join(
            difflib.unified_diff(
                old_txt.splitlines(keepends=True),
                new_txt.splitlines(keepends=True),
                fromfile=f"a/{rel}",
                tofile=f"b/{rel}",
            )
        )
        console.print(Panel(Syntax(udiff, "diff", theme="monokai"), title=rel))


@app.command()
def db(
    ctx: typer.Context,
    preview: Annotated[bool, typer.Option("--preview", help="Afficher un aperçu des lignes de chaque table.")] = False,
) -> None:
    """Affiche les statistiques de la base SQLite et l'historique des exécutions."""
    state: CLIState = ctx.obj or CLIState(root=Path.cwd())
    config = _load_effective_config(state)
    db_path = state.root / config.output.database_file
    if not db_path.is_file():
        console.print(f"[yellow]Base SQLite introuvable : {db_path}. Lancez `docagent generate` d'abord.[/yellow]")
        raise typer.Exit(code=1)

    database = DocAgentDatabase(db_path)
    stats = database.get_stats()
    tbl = Table(title=f"Base SQLite DocAgent ({db_path.name})", header_style="bold cyan")
    tbl.add_column("Table")
    tbl.add_column("Lignes", justify="right")
    for name, count in stats["counts"].items():
        tbl.add_row(name, str(count))
    console.print(tbl)

    if preview:
        previews = database.get_table_previews(limit=5)
        for tname, rows in previews.items():
            if not rows:
                continue
            ptbl = Table(title=f"Aperçu `{tname}` (top {len(rows)})", header_style="bold magenta")
            for col in rows[0]:
                ptbl.add_column(str(col))
            for row in rows:
                ptbl.add_row(*(str(v) for v in row.values()))
            console.print(ptbl)


@app.command()
def dataset(ctx: typer.Context) -> None:
    """Affiche un aperçu du dataset JSONL (IR -> JSON structuré) généré pour l'entraînement/éval LLM."""
    state: CLIState = ctx.obj or CLIState(root=Path.cwd())
    config = _load_effective_config(state)
    dataset_path = state.root / config.output.dataset_file
    if not dataset_path.is_file():
        console.print(f"[yellow]Dataset introuvable : {dataset_path}. Lancez `docagent generate` d'abord.[/yellow]")
        raise typer.Exit(code=1)

    lines = [line for line in dataset_path.read_text(encoding="utf-8").splitlines() if line.strip()]
    tbl = Table(title=f"Dataset LLM JSONL ({len(lines)} exemples)", header_style="bold green")
    tbl.add_column("ID")
    tbl.add_column("Task")
    tbl.add_column("Provider / Model")
    tbl.add_column("SHA-256")
    for raw in lines[:10]:
        item = json.loads(raw)
        tbl.add_row(
            str(item.get("id", "")),
            str(item.get("task", "")),
            f"{item.get('provider', '')} / {item.get('model', '')}",
            str(item.get("sha256", ""))[:12],
        )
    console.print(tbl)
    console.print(f"[dim]Fichier complet : {dataset_path}[/dim]")


@app.command()
def ui(
    ctx: typer.Context,
    port: Annotated[int, typer.Option("--port", help="Port HTTP local.")] = 8765,
    no_browser: Annotated[bool, typer.Option("--no-browser", help="Ne pas ouvrir automatiquement le navigateur.")] = False,
) -> None:
    """Lance le portail Web interactif de documentation (`docs/index.html`)."""
    state: CLIState = ctx.obj or CLIState(root=Path.cwd())
    config = _load_effective_config(state)
    docs_dir = state.root / config.output.docs_dir
    portal_file = state.root / config.output.portal_file
    if not portal_file.is_file():
        console.print("[yellow]Portail absent — génération en cours...[/yellow]")
        run_generate(state.root, config, dry_run=False)

    db_path = state.root / config.output.database_file
    server = create_portal_server(docs_dir=docs_dir, db_path=db_path, port=port, root=state.root)
    url = f"http://127.0.0.1:{port}/index.html"
    console.print(
        Panel(
            f"Portail DocAgent disponible sur [link={url}]{url}[/link]\nCtrl+C pour arrêter.",
            title="DocAgent Web UI",
            border_style="cyan",
        )
    )
    if not no_browser:
        webbrowser.open(url)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        server.shutdown()
        console.print("[dim]Serveur arrêté.[/dim]")


if __name__ == "__main__":
    app()
