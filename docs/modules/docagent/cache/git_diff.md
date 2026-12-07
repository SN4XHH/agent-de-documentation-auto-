# docagent.cache.git_diff

> **Chemin** : `docagent/cache/git_diff.py` · **Langage** : `python` · **Couche** : `data` · **LOC** : 79

## Aperçu

GitPython helpers for incremental diff detection since last documented commit.


**Concepts clés** : layer:data · language:python



## Dépendances

| Cible | Type | Symboles | Portée |
|---|---|---|---|
| `__future__` | `from_import` | annotations | external |
| `git` | `from_import` | InvalidGitRepositoryError, NoSuchPathError, Repo | external |
| `pathlib` | `from_import` | Path | external |





## Symboles



### `get_head_commit_sha` (`function`)

```python
def get_head_commit_sha(root: Path) -> str | None
```

- **Visibilité** : `public`
- **Retour** : `str | None`
- **Source** : `docagent/cache/git_diff.py#L10-L20`

Return current HEAD commit SHA if `root` is inside a valid Git repository with commits.


> Signature : `def get_head_commit_sha(root: Path) -> str | None`



| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `root` | `Path` | ✅ | `—` | Paramètre `root` (Path). |





---

### `get_changed_files_since_commit` (`function`)

```python
def get_changed_files_since_commit(root: Path, since_commit: str | None) -> set[str] | None
```

- **Visibilité** : `public`
- **Retour** : `set[str] | None`
- **Source** : `docagent/cache/git_diff.py#L23-L79`

Return relative POSIX paths changed since `since_commit` (plus untracked/dirty files).


> Signature : `def get_changed_files_since_commit(root: Path, since_commit: str | None) -> set[str] | None`



| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `root` | `Path` | ✅ | `—` | Paramètre `root` (Path). |
| `since_commit` | `str | None` | ✅ | `—` | Paramètre `since_commit` (str | None). |





---

