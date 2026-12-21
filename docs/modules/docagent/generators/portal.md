# docagent.generators.portal

> **Chemin** : `docagent/generators/portal.py` · **Langage** : `python` · **Couche** : `unknown` · **LOC** : 293

## Aperçu

Professional interactive HTML documentation portal generator & live HTTP API server.


**Concepts clés** : layer:unknown · language:python



## Dépendances

| Cible | Type | Symboles | Portée |
|---|---|---|---|
| `__future__` | `from_import` | annotations | external |
| `docagent.cache.database` | `from_import` | SCHEMA_SQL, DocAgentDatabase | external |
| `docagent.config` | `from_import` | load_config | external |
| `docagent.drift.detector` | `from_import` | DriftReport | external |
| `docagent.generators.architecture` | `from_import` | build_component_mermaid, build_er_mermaid, build_sequence_mermaid, resolve_internal_dependencies | external |
| `docagent.ir.models` | `from_import` | ProjectIR | external |
| `docagent.llm.base` | `from_import` | CostEstimate | external |
| `docagent.llm.dataset` | `from_import` | DatasetSample, list_versioned_prompts | external |
| `docagent.llm.prompt_loader` | `from_import` | load_prompt | external |
| `docagent.llm.providers` | `from_import` | create_provider | external |
| `docagent.llm.schemas` | `from_import` | QAAnswerDraft | external |
| `functools` | `import` | functools | external |
| `http.server` | `from_import` | SimpleHTTPRequestHandler, ThreadingHTTPServer | external |
| `jinja2` | `from_import` | Environment, FileSystemLoader | external |
| `json` | `import` | json | external |
| `pathlib` | `from_import` | Path | external |
| `typing` | `from_import` | Any | external |





## Symboles



### `_TEMPLATE_DIR` (`constant`)

```python
_TEMPLATE_DIR
```

- **Visibilité** : `protected`

- **Source** : `docagent/generators/portal.py#L29-L29`

Symbole `_TEMPLATE_DIR` (constant).


> Signature : `_TEMPLATE_DIR`






---

### `generate_portal_html` (`function`)

```python
def generate_portal_html(project: ProjectIR, drift_report: DriftReport, db_stats: dict[str, Any], output_path: Path, lang: str = 'fr', dry_run: bool = False, llm_info: dict[str, Any] | None = None, cost_estimate: CostEstimate | None = None, table_previews: dict[str, list[dict[str, Any]]] | None = None, llm_drafts: list[dict[str, Any]] | None = None, dataset_samples: list[DatasetSample] | None = None) -> str
```

- **Visibilité** : `public`
- **Retour** : `str`
- **Source** : `docagent/generators/portal.py#L32-L121`

Render a self-contained professional HTML documentation portal (`docs/index.html`).


> Signature : `def generate_portal_html(project: ProjectIR, drift_report: DriftReport, db_stats: dict[str, Any], output_path: Path, lang: str = 'fr', dry_run: bool = False, llm_info: dict[str, Any] | None = None, cost_estimate: CostEstimate | None = None, table_previews: dict[str, list[dict[str, Any]]] | None = None, llm_drafts: list[dict[str, Any]] | None = None, dataset_samples: list[DatasetSample] | None = None) -> str`



| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `project` | `ProjectIR` | ✅ | `—` | Paramètre `project` (ProjectIR). |
| `drift_report` | `DriftReport` | ✅ | `—` | Paramètre `drift_report` (DriftReport). |
| `db_stats` | `dict[str, Any]` | ✅ | `—` | Paramètre `db_stats` (dict[str, Any]). |
| `output_path` | `Path` | ✅ | `—` | Paramètre `output_path` (Path). |
| `lang` | `str` | ❌ | `'fr'` | Paramètre `lang` (str). |
| `dry_run` | `bool` | ❌ | `False` | Paramètre `dry_run` (bool). |
| `llm_info` | `dict[str, Any] | None` | ❌ | `None` | Paramètre `llm_info` (dict[str, Any] | None). |
| `cost_estimate` | `CostEstimate | None` | ❌ | `None` | Paramètre `cost_estimate` (CostEstimate | None). |
| `table_previews` | `dict[str, list[dict[str, Any]]] | None` | ❌ | `None` | Paramètre `table_previews` (dict[str, list[dict[str, Any]]] | None). |
| `llm_drafts` | `list[dict[str, Any]] | None` | ❌ | `None` | Paramètre `llm_drafts` (list[dict[str, Any]] | None). |
| `dataset_samples` | `list[DatasetSample] | None` | ❌ | `None` | Paramètre `dataset_samples` (list[DatasetSample] | None). |





---

### `handle_portal_get` (`function`)

```python
def handle_portal_get(path: str, db_path: Path) -> tuple[int, dict[str, Any]] | None
```

- **Visibilité** : `public`
- **Retour** : `tuple[int, dict[str, Any]] | None`
- **Source** : `docagent/generators/portal.py#L124-L144`

Handle JSON API GET routes for the DocAgent portal, returning `(status, payload)` or `None`.


> Signature : `def handle_portal_get(path: str, db_path: Path) -> tuple[int, dict[str, Any]] | None`



| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `path` | `str` | ✅ | `—` | Paramètre `path` (str). |
| `db_path` | `Path` | ✅ | `—` | Paramètre `db_path` (Path). |





---

### `handle_portal_post` (`function`)

```python
def handle_portal_post(path: str, body: dict[str, Any], db_path: Path, project_root: Path) -> tuple[int, dict[str, Any]]
```

- **Visibilité** : `public`
- **Retour** : `tuple[int, dict[str, Any]]`
- **Source** : `docagent/generators/portal.py#L147-L232`

Handle JSON API POST routes (`/api/sql`, `/api/ask`, `/api/run/generate`, `/api/run/check`).


> Signature : `def handle_portal_post(path: str, body: dict[str, Any], db_path: Path, project_root: Path) -> tuple[int, dict[str, Any]]`



| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `path` | `str` | ✅ | `—` | Paramètre `path` (str). |
| `body` | `dict[str, Any]` | ✅ | `—` | Paramètre `body` (dict[str, Any]). |
| `db_path` | `Path` | ✅ | `—` | Paramètre `db_path` (Path). |
| `project_root` | `Path` | ✅ | `—` | Paramètre `project_root` (Path). |





---

### `create_portal_server` (`function`)

```python
def create_portal_server(docs_dir: Path, db_path: Path, host: str = '127.0.0.1', port: int = 8765, root: Path | None = None) -> ThreadingHTTPServer
```

- **Visibilité** : `public`
- **Retour** : `ThreadingHTTPServer`
- **Source** : `docagent/generators/portal.py#L235-L293`

Create a live HTTP server serving `docs/` plus SQLite, LLM Q&A, and pipeline run APIs.


> Signature : `def create_portal_server(docs_dir: Path, db_path: Path, host: str = '127.0.0.1', port: int = 8765, root: Path | None = None) -> ThreadingHTTPServer`



| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `docs_dir` | `Path` | ✅ | `—` | Paramètre `docs_dir` (Path). |
| `db_path` | `Path` | ✅ | `—` | Paramètre `db_path` (Path). |
| `host` | `str` | ❌ | `'127.0.0.1'` | Paramètre `host` (str). |
| `port` | `int` | ❌ | `8765` | Paramètre `port` (int). |
| `root` | `Path | None` | ❌ | `None` | Paramètre `root` (Path | None). |





---

