"""Base analyzer interface and shared architectural layer heuristics."""

from __future__ import annotations

from abc import ABC, abstractmethod
from pathlib import Path

from docagent.ir.models import Language, LayerKind, ModuleIR
from docagent.scanner.scanner import ScannedFile


def infer_layer(relative_path: str) -> LayerKind:
    """Heuristically classify a module into an architectural layer from its path."""
    lower = relative_path.lower()
    parts = [p for p in lower.split("/") if p]
    stem = Path(lower).stem

    api_tokens = {"api", "routes", "router", "routers", "endpoints", "controllers", "views", "handlers"}
    service_tokens = {"service", "services", "usecase", "usecases", "application", "manager", "managers"}
    data_tokens = {"db", "database", "repo", "repository", "repositories", "dao", "orm", "storage", "cache", "store"}
    domain_tokens = {"model", "models", "schema", "schemas", "domain", "entities", "entity", "dto", "types", "ir"}
    util_tokens = {"util", "utils", "helper", "helpers", "common", "shared", "config", "core", "lib"}

    token_set = set(parts[:-1]) | set(stem.replace("-", "_").split("_"))
    if token_set & api_tokens:
        return LayerKind.API
    if token_set & service_tokens:
        return LayerKind.SERVICE
    if token_set & data_tokens:
        return LayerKind.DATA
    if token_set & domain_tokens:
        return LayerKind.DOMAIN
    if token_set & util_tokens:
        return LayerKind.UTIL
    return LayerKind.UNKNOWN


def module_name_from_path(relative_path: str) -> str:
    """Derive a clean dotted or slash-delimited module name from a relative POSIX path."""
    path_obj = Path(relative_path)
    parts = list(path_obj.with_suffix("").parts)
    if parts and parts[-1] == "__init__":
        parts = parts[:-1]
    return ".".join(parts) if parts else path_obj.stem


class BaseAnalyzer(ABC):
    """Abstract base class for language-specific static code analyzers."""

    language: Language

    @abstractmethod
    def analyze_source(self, source: str, file_info: ScannedFile) -> ModuleIR:
        """Analyze source text for a scanned file and return a ModuleIR."""

    def analyze_file(self, file_info: ScannedFile) -> ModuleIR:
        """Read and analyze a file, guaranteeing error tolerance on malformed inputs."""
        try:
            source = file_info.absolute_path.read_text(encoding="utf-8", errors="replace")
        except OSError as exc:
            return ModuleIR(
                path=file_info.relative_path,
                name=module_name_from_path(file_info.relative_path),
                language=file_info.language,
                sha256=file_info.sha256,
                layer=infer_layer(file_info.relative_path),
                parse_errors=[f"Failed to read file: {exc}"],
                lines_of_code=0,
            )

        try:
            module = self.analyze_source(source, file_info)
        except Exception as exc:  # pragma: no cover - defensive fallback
            module = ModuleIR(
                path=file_info.relative_path,
                name=module_name_from_path(file_info.relative_path),
                language=file_info.language,
                sha256=file_info.sha256,
                layer=infer_layer(file_info.relative_path),
                parse_errors=[f"Unexpected analyzer error: {exc}"],
                lines_of_code=len(source.splitlines()),
            )
        module.sort_deterministic()
        return module
