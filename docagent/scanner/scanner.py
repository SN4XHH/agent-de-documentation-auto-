"""Repository file scanner respecting .gitignore and .docagentignore."""

from __future__ import annotations

import hashlib
from pathlib import Path

import pathspec
from pydantic import BaseModel

from docagent.config import ScannerConfig
from docagent.ir.models import Language

EXTENSION_LANGUAGE_MAP: dict[str, Language] = {
    ".py": Language.PYTHON,
    ".pyi": Language.PYTHON,
    ".ts": Language.TYPESCRIPT,
    ".tsx": Language.TYPESCRIPT,
    ".js": Language.JAVASCRIPT,
    ".jsx": Language.JAVASCRIPT,
    ".mjs": Language.JAVASCRIPT,
    ".cjs": Language.JAVASCRIPT,
    ".go": Language.GO,
    ".java": Language.JAVA,
}


class ScannedFile(BaseModel):
    """Metadata for a source file discovered by the repository scanner."""

    absolute_path: Path
    relative_path: str
    language: Language
    sha256: str
    size_bytes: int


def compute_sha256(content: bytes) -> str:
    """Compute hexadecimal SHA-256 digest for raw file bytes."""
    return hashlib.sha256(content).hexdigest()


def _is_binary_bytes(sample: bytes) -> bool:
    """Heuristically check whether a byte buffer represents a binary file."""
    return b"\x00" in sample


class RepositoryScanner:
    """Walks a repository deterministically while respecting ignore rules."""

    def __init__(self, root: Path, config: ScannerConfig | None = None) -> None:
        """Initialize the scanner for a repository root."""
        self.root = root.resolve()
        self.config = config or ScannerConfig()
        self._allowed_languages = {
            Language(lang) for lang in self.config.include_languages if lang in {item.value for item in Language}
        }
        self._ignore_spec = self._build_ignore_spec()

    def _load_ignore_patterns(self, filename: str) -> list[str]:
        """Load non-empty ignore lines from a gitignore-style file."""
        file_path = self.root / filename
        if not file_path.is_file():
            return []
        lines: list[str] = []
        for raw_line in file_path.read_text(encoding="utf-8", errors="ignore").splitlines():
            stripped = raw_line.strip()
            if stripped and not stripped.startswith("#"):
                lines.append(stripped)
        return lines

    def _build_ignore_spec(self) -> pathspec.GitIgnoreSpec:
        """Build a combined GitIgnoreSpec from default exclusions and ignore files."""
        patterns: list[str] = []
        for excluded in self.config.exclude_paths:
            clean = excluded.strip("/")
            patterns.append(f"{clean}/")
            patterns.append(clean)

        if self.config.respect_gitignore:
            patterns.extend(self._load_ignore_patterns(".gitignore"))
        if self.config.respect_docagentignore:
            patterns.extend(self._load_ignore_patterns(".docagentignore"))

        return pathspec.GitIgnoreSpec.from_lines(patterns)

    def _is_ignored(self, rel_posix: str, is_dir: bool) -> bool:
        """Check if a relative POSIX path matches configured ignore rules."""
        candidate = f"{rel_posix}/" if is_dir else rel_posix
        return self._ignore_spec.match_file(candidate)

    def scan(self, only_files: set[str] | None = None) -> list[ScannedFile]:
        """Scan the repository and return deterministically sorted source files."""
        results: list[ScannedFile] = []
        max_bytes = self.config.max_file_size_kb * 1024

        for path in sorted(self.root.rglob("*")):
            rel_posix = path.relative_to(self.root).as_posix()

            # Check directory ancestry against ignore patterns first
            parts = path.relative_to(self.root).parts
            skip = False
            for idx in range(len(parts) - (0 if path.is_dir() else 1)):
                dir_rel = "/".join(parts[: idx + 1])
                if self._is_ignored(dir_rel, is_dir=True):
                    skip = True
                    break
            if skip:
                continue

            if not path.is_file():
                continue

            if self._is_ignored(rel_posix, is_dir=False):
                continue

            if only_files is not None and rel_posix not in only_files:
                continue

            language = EXTENSION_LANGUAGE_MAP.get(path.suffix.lower())
            if language is None or language not in self._allowed_languages:
                continue

            size_bytes = path.stat().st_size
            if size_bytes > max_bytes:
                continue

            raw_bytes = path.read_bytes()
            if _is_binary_bytes(raw_bytes[:4096]):
                continue

            results.append(
                ScannedFile(
                    absolute_path=path,
                    relative_path=rel_posix,
                    language=language,
                    sha256=compute_sha256(raw_bytes),
                    size_bytes=size_bytes,
                )
            )

        results.sort(key=lambda item: item.relative_path)
        return results
