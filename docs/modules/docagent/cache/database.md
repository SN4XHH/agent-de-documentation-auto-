# docagent.cache.database

> **Chemin** : `docagent/cache/database.py` · **Langage** : `python` · **Couche** : `data` · **LOC** : 530

## Aperçu

SQLite persistence layer for DocAgent (IR index, LLM SHA-256 cache, runs, and drift history).


**Concepts clés** : layer:data · language:python



## Dépendances

| Cible | Type | Symboles | Portée |
|---|---|---|---|
| `__future__` | `from_import` | annotations | external |
| `datetime` | `from_import` | UTC, datetime | external |
| `docagent.ir.models` | `from_import` | ProjectIR | external |
| `docagent.llm.schemas` | `from_import` | ModuleDocDraft | external |
| `json` | `import` | json | external |
| `pathlib` | `from_import` | Path | external |
| `sqlite3` | `import` | sqlite3 | external |
| `typing` | `from_import` | Any | external |





## Symboles



### `SCHEMA_SQL` (`constant`)

```python
SCHEMA_SQL
```

- **Visibilité** : `public`

- **Source** : `docagent/cache/database.py#L14-L113`

Symbole `SCHEMA_SQL` (constant).


> Signature : `SCHEMA_SQL`






---

### `_utc_now` (`function`)

```python
def _utc_now() -> str
```

- **Visibilité** : `protected`
- **Retour** : `str`
- **Source** : `docagent/cache/database.py#L116-L117`

Symbole `_utc_now` (function).


> Signature : `def _utc_now() -> str`






---

### `DocAgentDatabase` (`class`)

```python
class DocAgentDatabase
```

- **Visibilité** : `public`

- **Source** : `docagent/cache/database.py#L120-L530`

Normalized SQLite store backing DocAgent's index, cache, and audit history.


> Signature : `class DocAgentDatabase`





#### `DocAgentDatabase.__init__` (`method`)

```python
def __init__(db_path: Path) -> None
```

- **Retour** : `None`
Open (and initialize if needed) the SQLite database at `db_path`.


| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `db_path` | `Path` | ✅ | `—` | Paramètre `db_path`. |



#### `DocAgentDatabase._connect` (`method`)

```python
def _connect() -> sqlite3.Connection
```

- **Retour** : `sqlite3.Connection`
Membre `DocAgentDatabase._connect`.



#### `DocAgentDatabase._init_schema` (`method`)

```python
def _init_schema() -> None
```

- **Retour** : `None`
Membre `DocAgentDatabase._init_schema`.



#### `DocAgentDatabase.upsert_project_ir` (`method`)

```python
def upsert_project_ir(project: ProjectIR) -> None
```

- **Retour** : `None`
Persist the full ProjectIR snapshot into normalized SQLite tables.


| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `project` | `ProjectIR` | ✅ | `—` | Paramètre `project`. |



#### `DocAgentDatabase.get_tracked_hashes` (`method`)

```python
def get_tracked_hashes() -> dict[str, str]
```

- **Retour** : `dict[str, str]`
Return `{module_path: sha256}` from the database.



#### `DocAgentDatabase.get_cached_module_draft` (`method`)

```python
def get_cached_module_draft(sha256: str, lang: str) -> ModuleDocDraft | None
```

- **Retour** : `ModuleDocDraft | None`
Retrieve a previously cached ModuleDocDraft matching `(sha256, lang)`.


| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `sha256` | `str` | ✅ | `—` | Paramètre `sha256`. |
| `lang` | `str` | ✅ | `—` | Paramètre `lang`. |



#### `DocAgentDatabase.save_module_draft` (`method`)

```python
def save_module_draft(sha256: str, lang: str, provider: str, model: str, draft: ModuleDocDraft) -> None
```

- **Retour** : `None`
Persist a ModuleDocDraft keyed by source SHA-256 and language.


| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `sha256` | `str` | ✅ | `—` | Paramètre `sha256`. |
| `lang` | `str` | ✅ | `—` | Paramètre `lang`. |
| `provider` | `str` | ✅ | `—` | Paramètre `provider`. |
| `model` | `str` | ✅ | `—` | Paramètre `model`. |
| `draft` | `ModuleDocDraft` | ✅ | `—` | Paramètre `draft`. |



#### `DocAgentDatabase.get_last_documented_commit` (`method`)

```python
def get_last_documented_commit() -> str | None
```

- **Retour** : `str | None`
Return the commit SHA recorded by the most recent generation run.



#### `DocAgentDatabase.record_generation_run` (`method`)

```python
def record_generation_run(mode: str, provider: str, model: str, commit_sha: str | None, modules_processed: int, cache_hits: int, llm_calls: int, tokens_used: int) -> int
```

- **Retour** : `int`
Record metadata for a documentation generation run.


| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `mode` | `str` | ✅ | `—` | Paramètre `mode`. |
| `provider` | `str` | ✅ | `—` | Paramètre `provider`. |
| `model` | `str` | ✅ | `—` | Paramètre `model`. |
| `commit_sha` | `str | None` | ✅ | `—` | Paramètre `commit_sha`. |
| `modules_processed` | `int` | ✅ | `—` | Paramètre `modules_processed`. |
| `cache_hits` | `int` | ✅ | `—` | Paramètre `cache_hits`. |
| `llm_calls` | `int` | ✅ | `—` | Paramètre `llm_calls`. |
| `tokens_used` | `int` | ✅ | `—` | Paramètre `tokens_used`. |



#### `DocAgentDatabase.record_drift_run` (`method`)

```python
def record_drift_run(commit_sha: str | None, error_count: int, warning_count: int, info_count: int, report_json: str) -> int
```

- **Retour** : `int`
Record a drift check run and full JSON report.


| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `commit_sha` | `str | None` | ✅ | `—` | Paramètre `commit_sha`. |
| `error_count` | `int` | ✅ | `—` | Paramètre `error_count`. |
| `warning_count` | `int` | ✅ | `—` | Paramètre `warning_count`. |
| `info_count` | `int` | ✅ | `—` | Paramètre `info_count`. |
| `report_json` | `str` | ✅ | `—` | Paramètre `report_json`. |



#### `DocAgentDatabase.get_stats` (`method`)

```python
def get_stats() -> dict[str, Any]
```

- **Retour** : `dict[str, Any]`
Return aggregate statistics and recent history from the SQLite database.



#### `DocAgentDatabase.get_llm_cache_entries` (`method`)

```python
def get_llm_cache_entries(limit: int = 50) -> list[dict[str, Any]]
```

- **Retour** : `list[dict[str, Any]]`
Return cached LLM draft rows ordered most recent first.


| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `limit` | `int` | ❌ | `50` | Paramètre `limit`. |



#### `DocAgentDatabase.get_table_previews` (`method`)

```python
def get_table_previews(limit: int = 25) -> dict[str, list[dict[str, Any]]]
```

- **Retour** : `dict[str, list[dict[str, Any]]]`
Return sample rows from key SQLite tables for UI and CLI inspection.


| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `limit` | `int` | ❌ | `25` | Paramètre `limit`. |



#### `DocAgentDatabase.execute_readonly_sql` (`method`)

```python
def execute_readonly_sql(sql: str, max_rows: int = 100) -> tuple[list[str], list[list[Any]]]
```

- **Retour** : `tuple[list[str], list[list[Any]]]`
Execute a read-only SELECT/PRAGMA/WITH query against `docagent.db`.


| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `sql` | `str` | ✅ | `—` | Paramètre `sql`. |
| `max_rows` | `int` | ❌ | `100` | Paramètre `max_rows`. |



#### `DocAgentDatabase.retrieve_qa_context` (`method`)

```python
def retrieve_qa_context(question: str) -> dict[str, Any]
```

- **Retour** : `dict[str, Any]`
Retrieve relevant modules, symbols, endpoints, and schemas from SQLite for LLM Q&A.


| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `question` | `str` | ✅ | `—` | Paramètre `question`. |




---

