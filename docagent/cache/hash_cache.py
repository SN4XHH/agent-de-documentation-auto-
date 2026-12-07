"""SHA-256 file hash cache manager backed by SQLite and JSON metadata."""

from __future__ import annotations

import json
from pathlib import Path

from docagent.cache.database import DocAgentDatabase
from docagent.ir.models import ModuleIR
from docagent.llm.schemas import ModuleDocDraft
from docagent.scanner.scanner import ScannedFile


class HashCache:
    """Tracks source file SHA-256 hashes and cached LLM module drafts."""

    def __init__(self, cache_dir: Path, db: DocAgentDatabase) -> None:
        """Initialize HashCache with its directory and backing SQLite database."""
        self.cache_dir = cache_dir
        self.cache_dir.mkdir(parents=True, exist_ok=True)
        self.manifest_path = self.cache_dir / "cache.json"
        self.db = db
        self._hashes = self._load_hashes()

    def _load_hashes(self) -> dict[str, str]:
        """Load known hashes from cache.json or fall back to SQLite modules table."""
        if self.manifest_path.is_file():
            try:
                data = json.loads(self.manifest_path.read_text(encoding="utf-8"))
                if isinstance(data, dict) and isinstance(data.get("files"), dict):
                    return {str(k): str(v) for k, v in data["files"].items()}
            except Exception:
                pass
        return self.db.get_tracked_hashes()

    def save_manifest(self, modules: list[ModuleIR], commit_sha: str | None) -> None:
        """Persist deterministic SHA-256 manifest to `docs/.docagent/cache.json`."""
        self._hashes = {m.path: m.sha256 for m in sorted(modules, key=lambda x: x.path)}
        payload = {
            "commit_sha": commit_sha,
            "files": self._hashes,
        }
        self.manifest_path.write_text(
            json.dumps(payload, indent=2, ensure_ascii=False, sort_keys=False),
            encoding="utf-8",
        )

    def is_unchanged(self, file_info: ScannedFile, lang: str) -> bool:
        """Return True when file hash matches AND a cached LLM draft exists for `lang`."""
        prev_hash = self._hashes.get(file_info.relative_path)
        if prev_hash != file_info.sha256:
            return False
        return self.db.get_cached_module_draft(file_info.sha256, lang) is not None

    def get_draft(self, sha256: str, lang: str) -> ModuleDocDraft | None:
        """Return a cached ModuleDocDraft by SHA-256 and language."""
        return self.db.get_cached_module_draft(sha256, lang)

    def put_draft(
        self,
        sha256: str,
        lang: str,
        provider: str,
        model: str,
        draft: ModuleDocDraft,
    ) -> None:
        """Store a ModuleDocDraft in the SHA-256 cache."""
        self.db.save_module_draft(sha256, lang, provider, model, draft)
