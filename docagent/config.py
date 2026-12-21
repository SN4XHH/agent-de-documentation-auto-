"""Configuration loading and Pydantic validation for DocAgent."""

from __future__ import annotations

import os
from pathlib import Path
from typing import Literal

import yaml
from pydantic import BaseModel, Field

ProviderName = Literal["gemini", "openai", "anthropic", "ollama", "finetuned", "seq2seq", "mock"]
LanguageCode = Literal["fr", "en"]


class ProjectConfig(BaseModel):
    """Project-level metadata settings."""

    name: str = "My Project"
    description: str = ""
    version: str = "0.1.0"
    entry_points: list[str] = Field(default_factory=list)


class ScannerConfig(BaseModel):
    """Source tree traversal settings."""

    include_languages: list[str] = Field(default_factory=lambda: ["python", "typescript", "javascript", "go", "java"])
    exclude_paths: list[str] = Field(
        default_factory=lambda: [
            ".git",
            ".venv",
            "venv",
            "node_modules",
            "__pycache__",
            "dist",
            "build",
            "target",
        ]
    )
    max_file_size_kb: int = Field(default=512, ge=1)
    respect_gitignore: bool = True
    respect_docagentignore: bool = True


class LLMConfig(BaseModel):
    """LLM provider, batching, retry, and rate-limiting settings."""

    provider: ProviderName = "gemini"
    model: str | None = None
    temperature: float = Field(default=0.0, ge=0.0, le=1.0)
    max_tokens_per_batch: int = Field(default=6000, ge=500)
    max_retries: int = Field(default=3, ge=1, le=10)
    requests_per_minute: int = Field(default=30, ge=1)
    timeout_seconds: float = Field(default=60.0, ge=1.0)
    enabled: bool = True


class OutputConfig(BaseModel):
    """Generated artifacts and documentation directory settings."""

    docs_dir: str = "docs"
    modules_dir: str = "docs/modules"
    api_dir: str = "docs/api"
    architecture_file: str = "docs/ARCHITECTURE.md"
    readme_file: str = "README.md"
    portal_file: str = "docs/index.html"
    cache_dir: str = "docs/.docagent"
    database_file: str = "docs/.docagent/docagent.db"
    dataset_file: str = "docs/.docagent/dataset.jsonl"
    drift_report_file: str = "docs/.docagent/drift-report.json"


class DriftConfig(BaseModel):
    """Drift detection thresholds and severity rules."""

    fail_on_error: bool = True
    fail_on_warning: bool = False
    check_undocumented_symbols: bool = True
    check_parameters: bool = True
    check_types: bool = True
    check_endpoints: bool = True
    check_broken_links: bool = True


class DocAgentConfig(BaseModel):
    """Root validated configuration loaded from docagent.yaml."""

    language: LanguageCode = "fr"
    project: ProjectConfig = Field(default_factory=ProjectConfig)
    scanner: ScannerConfig = Field(default_factory=ScannerConfig)
    llm: LLMConfig = Field(default_factory=LLMConfig)
    output: OutputConfig = Field(default_factory=OutputConfig)
    drift: DriftConfig = Field(default_factory=DriftConfig)


DEFAULT_CONFIG_FILENAME = "docagent.yaml"


def load_config(
    config_path: Path | None = None,
    root: Path | None = None,
) -> DocAgentConfig:
    """Load and validate docagent.yaml, applying environment variable overrides."""
    base_dir = root or Path.cwd()
    target = config_path if config_path is not None else base_dir / DEFAULT_CONFIG_FILENAME

    raw_data: dict[str, object] = {}
    if target.exists():
        content = target.read_text(encoding="utf-8")
        loaded = yaml.safe_load(content)
        if isinstance(loaded, dict):
            raw_data = loaded

    raw_proj = raw_data.get("project")
    if not isinstance(raw_proj, dict):
        raw_data["project"] = {"name": base_dir.name}
    else:
        proj_dict = {str(k): v for k, v in raw_proj.items()}
        proj_dict.setdefault("name", base_dir.name)
        raw_data["project"] = proj_dict

    config = DocAgentConfig.model_validate(raw_data)

    env_provider = os.getenv("DOCAGENT_PROVIDER")
    if env_provider in ("gemini", "openai", "anthropic", "ollama", "mock"):
        config.llm.provider = env_provider  # type: ignore[assignment]

    env_model = os.getenv("DOCAGENT_MODEL")
    if env_model:
        config.llm.model = env_model

    env_lang = os.getenv("DOCAGENT_LANG")
    if env_lang in ("fr", "en"):
        config.language = env_lang  # type: ignore[assignment]

    return config


def render_default_config_yaml(project_name: str = "My Project") -> str:
    """Return a clean, thoroughly commented default docagent.yaml string."""
    return f"""# Configuration DocAgent
# Documentation : https://github.com/docagent/docagent

# Langue de génération de la documentation (fr | en)
language: fr

project:
  name: "{project_name}"
  description: "Documentation générée automatiquement par DocAgent"
  version: "0.1.0"
  # Points d'entrée principaux pour l'analyse de flux dans ARCHITECTURE.md
  entry_points: []

scanner:
  # Langages analysés (python, typescript, javascript, go, java)
  include_languages:
    - python
    - typescript
    - javascript
    - go
    - java
  # Répertoires exclus du scan en plus de .gitignore et .docagentignore
  exclude_paths:
    - .git
    - .venv
    - venv
    - node_modules
    - __pycache__
    - dist
    - build
    - target
  # Taille maximale d'un fichier analysé (en Ko)
  max_file_size_kb: 512
  respect_gitignore: true
  respect_docagentignore: true

llm:
  # Fournisseur LLM : gemini (défaut) | openai | anthropic | ollama | mock
  provider: gemini
  # Modèle optionnel (laisse vide pour utiliser le modèle par défaut du fournisseur)
  model: null
  # Température à 0 pour une sortie déterministe
  temperature: 0.0
  # Plafond de tokens par lot (regroupement par module)
  max_tokens_per_batch: 6000
  # Nombre de tentatives si la sortie JSON structurée est invalide
  max_retries: 3
  # Limitation de débit (requêtes/minute)
  requests_per_minute: 30
  timeout_seconds: 60.0
  enabled: true

output:
  docs_dir: docs
  modules_dir: docs/modules
  api_dir: docs/api
  architecture_file: docs/ARCHITECTURE.md
  readme_file: README.md
  portal_file: docs/index.html
  cache_dir: docs/.docagent
  database_file: docs/.docagent/docagent.db
  drift_report_file: docs/.docagent/drift-report.json

drift:
  # Code de sortie 1 en CI si des écarts de niveau error sont détectés
  fail_on_error: true
  fail_on_warning: false
  check_undocumented_symbols: true
  check_parameters: true
  check_types: true
  check_endpoints: true
  check_broken_links: true
"""
