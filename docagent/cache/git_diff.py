"""GitPython helpers for incremental diff detection since last documented commit."""

from __future__ import annotations

from pathlib import Path

from git import InvalidGitRepositoryError, NoSuchPathError, Repo


def get_head_commit_sha(root: Path) -> str | None:
    """Return current HEAD commit SHA if `root` is inside a valid Git repository with commits."""
    try:
        repo = Repo(root, search_parent_directories=True)
        if repo.head.is_detached:
            return str(repo.head.commit.hexsha)
        if repo.head.is_valid():
            return str(repo.head.commit.hexsha)
        return None
    except (InvalidGitRepositoryError, NoSuchPathError, ValueError):
        return None


def get_changed_files_since_commit(root: Path, since_commit: str | None) -> set[str] | None:
    """Return relative POSIX paths changed since `since_commit` (plus untracked/dirty files).

    Returns `None` when no baseline commit exists or repository is not a git repo,
    signaling callers to rely on full scan or hash comparison.
    """
    try:
        repo = Repo(root, search_parent_directories=True)
        if not repo.head.is_valid():
            return None
        repo_root = Path(repo.working_tree_dir or root).resolve()
        resolved_root = root.resolve()

        changed: set[str] = set()

        def _normalize(git_rel: str) -> str | None:
            abs_p = (repo_root / git_rel).resolve()
            try:
                return abs_p.relative_to(resolved_root).as_posix()
            except ValueError:
                return None

        if since_commit:
            try:
                base_commit = repo.commit(since_commit)
                for diff_item in base_commit.diff(repo.head.commit):
                    for candidate in (diff_item.a_path, diff_item.b_path):
                        if candidate:
                            norm = _normalize(candidate)
                            if norm:
                                changed.add(norm)
            except Exception:
                return None
        else:
            return None

        # Also include working tree staged, unstaged, and untracked changes
        for diff_item in repo.index.diff(None):
            for candidate in (diff_item.a_path, diff_item.b_path):
                if candidate:
                    norm = _normalize(candidate)
                    if norm:
                        changed.add(norm)
        for diff_item in repo.head.commit.diff():
            for candidate in (diff_item.a_path, diff_item.b_path):
                if candidate:
                    norm = _normalize(candidate)
                    if norm:
                        changed.add(norm)
        for untracked in repo.untracked_files:
            norm = _normalize(untracked)
            if norm:
                changed.add(norm)

        return changed
    except (InvalidGitRepositoryError, NoSuchPathError, ValueError):
        return None
