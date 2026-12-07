# tests.test_drift_and_cache

> **Chemin** : `tests/test_drift_and_cache.py` · **Langage** : `python` · **Couche** : `data` · **LOC** : 124

## Aperçu

Tests for SQLite DB, SHA-256 hash cache, Git incremental mode, and drift detection.


**Concepts clés** : layer:data · language:python



## Dépendances

| Cible | Type | Symboles | Portée |
|---|---|---|---|
| `__future__` | `from_import` | annotations | external |
| `docagent.analyzers.registry` | `from_import` | AnalyzerRegistry | external |
| `docagent.cache.database` | `from_import` | DocAgentDatabase | external |
| `docagent.cache.git_diff` | `from_import` | get_changed_files_since_commit, get_head_commit_sha | external |
| `docagent.cache.hash_cache` | `from_import` | HashCache | external |
| `docagent.drift.detector` | `from_import` | DriftCategory, DriftDetector | external |
| `docagent.generators.module_docs` | `from_import` | enrich_modules_with_llm, generate_module_docs | external |
| `docagent.generators.openapi` | `from_import` | generate_api_docs | external |
| `docagent.ir.models` | `from_import` | ProjectIR | external |
| `docagent.llm.providers` | `from_import` | MockLLMProvider | external |
| `docagent.scanner.scanner` | `from_import` | RepositoryScanner | external |
| `git` | `from_import` | Repo | external |
| `pathlib` | `from_import` | Path | external |





## Symboles



### `_analyze_repo` (`function`)

```python
def _analyze_repo(root: Path) -> ProjectIR
```

- **Visibilité** : `protected`
- **Retour** : `ProjectIR`
- **Source** : `tests/test_drift_and_cache.py#L21-L31`

Symbole `_analyze_repo` (function).


> Signature : `def _analyze_repo(root: Path) -> ProjectIR`



| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `root` | `Path` | ✅ | `—` | Paramètre `root` (Path). |





---

### `test_drift_detects_removed_parameter_and_broken_link` (`function`)

```python
def test_drift_detects_removed_parameter_and_broken_link(tmp_path: Path) -> None
```

- **Visibilité** : `public`
- **Retour** : `None`
- **Source** : `tests/test_drift_and_cache.py#L34-L71`

Modifying a function signature (removing a documented param) triggers an error drift.


> Signature : `def test_drift_detects_removed_parameter_and_broken_link(tmp_path: Path) -> None`



| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `tmp_path` | `Path` | ✅ | `—` | Paramètre `tmp_path` (Path). |





---

### `test_sqlite_db_cache_and_git_incremental_skips_unchanged_modules` (`function`)

```python
def test_sqlite_db_cache_and_git_incremental_skips_unchanged_modules(tmp_path: Path) -> None
```

- **Visibilité** : `public`
- **Retour** : `None`
- **Source** : `tests/test_drift_and_cache.py#L74-L124`

Unchanged modules hit SHA-256 SQLite cache and only changed files trigger LLM calls.


> Signature : `def test_sqlite_db_cache_and_git_incremental_skips_unchanged_modules(tmp_path: Path) -> None`



| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `tmp_path` | `Path` | ✅ | `—` | Paramètre `tmp_path` (Path). |





---

