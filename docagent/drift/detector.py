"""Code-to-documentation drift detector producing structured JSON and Rich reports."""

from __future__ import annotations

import re
from datetime import UTC, datetime
from enum import StrEnum
from pathlib import Path
from typing import Literal

import yaml
from pydantic import BaseModel, Field

from docagent.config import DriftConfig, OutputConfig
from docagent.generators.module_docs import module_doc_relative_path
from docagent.ir.models import ProjectIR, SymbolIR, Visibility

DriftSeverity = Literal["error", "warning", "info"]


class DriftCategory(StrEnum):
    """Supported drift issue categories."""

    UNDOCUMENTED_SYMBOL = "undocumented_symbol"
    MISSING_MODULE_DOC = "missing_module_doc"
    STALE_PARAMETER = "stale_parameter"
    MISSING_PARAMETER = "missing_parameter"
    TYPE_MISMATCH = "type_mismatch"
    MISSING_ENDPOINT = "missing_endpoint"
    STALE_ENDPOINT = "stale_endpoint"
    BROKEN_LINK = "broken_link"
    MISSING_DOCSTRING = "missing_docstring"


class DriftIssue(BaseModel):
    """Single detected discrepancy between source code IR and generated/manual documentation."""

    severity: DriftSeverity
    category: DriftCategory
    target: str
    doc_file: str | None = None
    message: str


class DriftReport(BaseModel):
    """Complete deterministic drift report written to `docs/.docagent/drift-report.json`."""

    project_name: str
    generated_at: str
    error_count: int = 0
    warning_count: int = 0
    info_count: int = 0
    issues: list[DriftIssue] = Field(default_factory=list)

    def has_failure(self, fail_on_error: bool = True, fail_on_warning: bool = False) -> bool:
        """Return True when the report should fail CI (`docagent check` exit code 1)."""
        if fail_on_error and self.error_count > 0:
            return True
        return fail_on_warning and self.warning_count > 0


_SYM_HEADING_RE = re.compile(r"^#{3,4}\s+`([^`]+)`(?:\s+\(`[^`]+`\))?\s*$")
_PARAM_ROW_RE = re.compile(r"^\|\s*`([^`]+)`\s*\|\s*`([^`]*)`\s*\|")
_RETURNS_RE = re.compile(r"^-\s+\*\*(?:Retour|Returns)\*\*\s*:\s*`([^`]+)`")
_MD_LINK_RE = re.compile(r"\[[^\]]+\]\(([^)]+)\)")


def _parse_documented_symbols(markdown: str) -> dict[str, tuple[dict[str, str], str | None]]:
    """Parse symbol sections, their parameter tables, and return types from module Markdown."""
    parsed: dict[str, tuple[dict[str, str], str | None]] = {}
    current_sym: str | None = None
    current_params: dict[str, str] = {}
    current_return: str | None = None
    in_param_table = False

    def _flush() -> None:
        if current_sym is not None:
            parsed[current_sym] = (dict(current_params), current_return)

    for raw_line in markdown.splitlines():
        line = raw_line.strip()
        heading = _SYM_HEADING_RE.match(line)
        if heading:
            _flush()
            current_sym = heading.group(1)
            current_params = {}
            current_return = None
            in_param_table = False
            continue

        if current_sym is None:
            continue

        ret_match = _RETURNS_RE.match(line)
        if ret_match:
            current_return = ret_match.group(1).strip()
            continue

        if line.startswith("| Paramètre |") or line.startswith("| Parameter |"):
            in_param_table = True
            continue
        if in_param_table:
            if line.startswith("|---"):
                continue
            if not line.startswith("|"):
                in_param_table = False
                continue
            row_match = _PARAM_ROW_RE.match(line)
            if row_match:
                pname = row_match.group(1).strip()
                ptype = row_match.group(2).strip()
                current_params[pname] = ptype

    _flush()
    return parsed


def _flatten_symbols(symbols: list[SymbolIR]) -> list[SymbolIR]:
    """Flatten top-level and nested symbols deterministically."""
    result: list[SymbolIR] = []
    for sym in symbols:
        result.append(sym)
        result.extend(_flatten_symbols(sym.children))
    return result


class DriftDetector:
    """Detects synchronization drift between `ProjectIR` and on-disk documentation."""

    def __init__(
        self,
        root: Path,
        output_config: OutputConfig | None = None,
        drift_config: DriftConfig | None = None,
    ) -> None:
        """Initialize the drift detector for a repository root."""
        self.root = root.resolve()
        self.output_config = output_config or OutputConfig()
        self.drift_config = drift_config or DriftConfig()

    def detect(self, project: ProjectIR, write_report: bool = True) -> DriftReport:
        """Analyze code vs documentation drift and optionally persist JSON report."""
        issues: list[DriftIssue] = []

        self._check_modules(project, issues)
        if self.drift_config.check_endpoints:
            self._check_openapi(project, issues)
        if self.drift_config.check_broken_links:
            self._check_broken_links(issues)

        issues.sort(key=lambda i: (i.severity, i.category.value, i.target, i.message))
        report = DriftReport(
            project_name=project.project_name,
            generated_at=datetime.now(UTC).isoformat(),
            error_count=sum(1 for i in issues if i.severity == "error"),
            warning_count=sum(1 for i in issues if i.severity == "warning"),
            info_count=sum(1 for i in issues if i.severity == "info"),
            issues=issues,
        )

        if write_report:
            report_path = self.root / self.output_config.drift_report_file
            report_path.parent.mkdir(parents=True, exist_ok=True)
            report_path.write_text(report.model_dump_json(indent=2), encoding="utf-8")

        return report

    def _check_modules(self, project: ProjectIR, issues: list[DriftIssue]) -> None:
        """Check module Markdown coverage, symbols, parameters, and types."""
        modules_dir = self.root / self.output_config.modules_dir

        for mod in project.modules:
            rel_md = module_doc_relative_path(mod.path)
            doc_path = modules_dir / rel_md
            doc_rel_display = f"{self.output_config.modules_dir}/{rel_md}"

            if not doc_path.is_file():
                if self.drift_config.check_undocumented_symbols:
                    issues.append(
                        DriftIssue(
                            severity="warning",
                            category=DriftCategory.MISSING_MODULE_DOC,
                            target=mod.path,
                            doc_file=doc_rel_display,
                            message=f"Module '{mod.path}' has no generated documentation file '{doc_rel_display}'.",
                        )
                    )
                continue

            doc_text = doc_path.read_text(encoding="utf-8")
            documented = _parse_documented_symbols(doc_text)

            for sym in _flatten_symbols(mod.symbols):
                if sym.visibility != Visibility.PUBLIC:
                    continue

                if not sym.docstring:
                    issues.append(
                        DriftIssue(
                            severity="info",
                            category=DriftCategory.MISSING_DOCSTRING,
                            target=sym.id,
                            doc_file=doc_rel_display,
                            message=f"Public symbol '{sym.qualified_name}' has no inline docstring.",
                        )
                    )

                if sym.qualified_name not in documented:
                    if self.drift_config.check_undocumented_symbols:
                        issues.append(
                            DriftIssue(
                                severity="warning",
                                category=DriftCategory.UNDOCUMENTED_SYMBOL,
                                target=sym.id,
                                doc_file=doc_rel_display,
                                message=f"Public symbol '{sym.qualified_name}' is missing from '{doc_rel_display}'.",
                            )
                        )
                    continue

                doc_params, doc_return = documented[sym.qualified_name]
                actual_params = {p.name: p for p in sym.parameters}

                if self.drift_config.check_parameters:
                    for doc_pname in sorted(doc_params):
                        if doc_pname not in actual_params:
                            issues.append(
                                DriftIssue(
                                    severity="error",
                                    category=DriftCategory.STALE_PARAMETER,
                                    target=f"{sym.id}({doc_pname})",
                                    doc_file=doc_rel_display,
                                    message=(
                                        f"Documented parameter '{doc_pname}' on '{sym.qualified_name}' "
                                        f"no longer exists in code."
                                    ),
                                )
                            )
                    for actual_pname in sorted(actual_params):
                        if actual_pname not in doc_params:
                            issues.append(
                                DriftIssue(
                                    severity="error",
                                    category=DriftCategory.MISSING_PARAMETER,
                                    target=f"{sym.id}({actual_pname})",
                                    doc_file=doc_rel_display,
                                    message=(
                                        f"Parameter '{actual_pname}' on '{sym.qualified_name}' "
                                        f"is missing from '{doc_rel_display}'."
                                    ),
                                )
                            )

                if self.drift_config.check_types:
                    for pname, actual_p in actual_params.items():
                        if pname in doc_params and actual_p.type_annotation:
                            doc_t = doc_params[pname]
                            if doc_t and doc_t != "Any" and doc_t != actual_p.type_annotation:
                                issues.append(
                                    DriftIssue(
                                        severity="error",
                                        category=DriftCategory.TYPE_MISMATCH,
                                        target=f"{sym.id}({pname})",
                                        doc_file=doc_rel_display,
                                        message=(
                                            f"Parameter '{pname}' on '{sym.qualified_name}' has documented "
                                            f"type '{doc_t}' vs actual '{actual_p.type_annotation}'."
                                        ),
                                    )
                                )
                    if doc_return and sym.return_type and doc_return != sym.return_type:
                        issues.append(
                            DriftIssue(
                                severity="error",
                                category=DriftCategory.TYPE_MISMATCH,
                                target=sym.id,
                                doc_file=doc_rel_display,
                                message=(
                                    f"Return type on '{sym.qualified_name}' documented as '{doc_return}' "
                                    f"vs actual '{sym.return_type}'."
                                ),
                            )
                        )

    def _check_openapi(self, project: ProjectIR, issues: list[DriftIssue]) -> None:
        """Compare ProjectIR.endpoints against `docs/api/openapi.yaml`."""
        spec_path = self.root / self.output_config.api_dir / "openapi.yaml"
        spec_rel = f"{self.output_config.api_dir}/openapi.yaml"

        if not spec_path.is_file():
            for ep in project.endpoints:
                issues.append(
                    DriftIssue(
                        severity="error",
                        category=DriftCategory.MISSING_ENDPOINT,
                        target=ep.id,
                        doc_file=spec_rel,
                        message=f"Endpoint '{ep.id}' exists in code but '{spec_rel}' is missing.",
                    )
                )
            return

        loaded = yaml.safe_load(spec_path.read_text(encoding="utf-8"))
        paths_obj = loaded.get("paths", {}) if isinstance(loaded, dict) else {}
        spec_endpoints: set[str] = set()
        if isinstance(paths_obj, dict):
            for path_key, methods_obj in paths_obj.items():
                if isinstance(methods_obj, dict):
                    for method_key in methods_obj:
                        if method_key.lower() in {"get", "post", "put", "patch", "delete", "options", "head"}:
                            spec_endpoints.add(f"{method_key.upper()} {path_key}")

        code_endpoints = {ep.id for ep in project.endpoints}
        for ep_id in sorted(code_endpoints - spec_endpoints):
            issues.append(
                DriftIssue(
                    severity="error",
                    category=DriftCategory.MISSING_ENDPOINT,
                    target=ep_id,
                    doc_file=spec_rel,
                    message=f"Endpoint '{ep_id}' is present in code but absent from '{spec_rel}'.",
                )
            )
        for ep_id in sorted(spec_endpoints - code_endpoints):
            issues.append(
                DriftIssue(
                    severity="error",
                    category=DriftCategory.STALE_ENDPOINT,
                    target=ep_id,
                    doc_file=spec_rel,
                    message=f"Endpoint '{ep_id}' is documented in '{spec_rel}' but absent from code.",
                )
            )

    def _check_broken_links(self, issues: list[DriftIssue]) -> None:
        """Verify relative Markdown links across README.md and docs/**/*.md."""
        md_files: list[Path] = []
        readme = self.root / self.output_config.readme_file
        if readme.is_file():
            md_files.append(readme)
        docs_dir = self.root / self.output_config.docs_dir
        if docs_dir.is_dir():
            md_files.extend(sorted(docs_dir.rglob("*.md")))

        for md_file in md_files:
            text = md_file.read_text(encoding="utf-8", errors="ignore")
            rel_source = md_file.relative_to(self.root).as_posix()
            # Strip fenced code blocks before scanning for markdown links
            cleaned = re.sub(r"```.*?```", "", text, flags=re.DOTALL)
            for match in _MD_LINK_RE.finditer(cleaned):
                raw_target = match.group(1).strip().split()[0]
                if not raw_target or raw_target.startswith(("http://", "https://", "mailto:", "#")):
                    continue
                file_part = raw_target.split("#", 1)[0]
                if not file_part:
                    continue
                resolved = (md_file.parent / file_part).resolve()
                if not resolved.exists():
                    issues.append(
                        DriftIssue(
                            severity="error",
                            category=DriftCategory.BROKEN_LINK,
                            target=raw_target,
                            doc_file=rel_source,
                            message=f"Broken internal link '({raw_target})' in '{rel_source}'.",
                        )
                    )
