# backend.db.repositories

> **Chemin** : `backend/db/repositories.py` · **Langage** : `python` · **Couche** : `data` · **LOC** : 357

## Aperçu

Typed SQLAlchemy 2.0 repositories for DocAgent backend persistence.


**Concepts clés** : layer:data · language:python



## Dépendances

| Cible | Type | Symboles | Portée |
|---|---|---|---|
| `__future__` | `from_import` | annotations | external |
| `backend.db.models` | `from_import` | DocumentORM, DriftIssueORM, EvalResultORM, ProjectORM, RunORM | external |
| `datetime` | `from_import` | UTC, datetime | external |
| `hashlib` | `import` | hashlib | external |
| `sqlalchemy` | `from_import` | func, select | external |
| `sqlalchemy.orm` | `from_import` | Session | external |





## Symboles



### `ProjectRepository` (`class`)

```python
class ProjectRepository
```

- **Visibilité** : `public`

- **Source** : `backend/db/repositories.py#L14-L86`

Typed CRUD repository for `projects`.


> Signature : `class ProjectRepository`





#### `ProjectRepository.__init__` (`method`)

```python
def __init__(session: Session) -> None
```

- **Retour** : `None`
Membre `ProjectRepository.__init__`.


| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `session` | `Session` | ✅ | `—` | Paramètre `session`. |



#### `ProjectRepository.create` (`method`)

```python
def create(name: str, root_path: str, description: str = '', language: str = 'fr', provider: str = 'gemini', model: str | None = None) -> ProjectORM
```

- **Retour** : `ProjectORM`
Create and persist a new ProjectORM.


| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `name` | `str` | ✅ | `—` | Paramètre `name`. |
| `root_path` | `str` | ✅ | `—` | Paramètre `root_path`. |
| `description` | `str` | ❌ | `''` | Paramètre `description`. |
| `language` | `str` | ❌ | `'fr'` | Paramètre `language`. |
| `provider` | `str` | ❌ | `'gemini'` | Paramètre `provider`. |
| `model` | `str | None` | ❌ | `None` | Paramètre `model`. |



#### `ProjectRepository.get` (`method`)

```python
def get(project_id: str) -> ProjectORM | None
```

- **Retour** : `ProjectORM | None`
Fetch a project by primary key.


| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `project_id` | `str` | ✅ | `—` | Paramètre `project_id`. |



#### `ProjectRepository.get_by_root_path` (`method`)

```python
def get_by_root_path(root_path: str) -> ProjectORM | None
```

- **Retour** : `ProjectORM | None`
Fetch a project by its repository root path.


| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `root_path` | `str` | ✅ | `—` | Paramètre `root_path`. |



#### `ProjectRepository.list_all` (`method`)

```python
def list_all() -> list[ProjectORM]
```

- **Retour** : `list[ProjectORM]`
List all registered projects ordered by creation time descending.



#### `ProjectRepository.update_settings` (`method`)

```python
def update_settings(project: ProjectORM, name: str | None = None, description: str | None = None, language: str | None = None, provider: str | None = None, model: str | None = None) -> ProjectORM
```

- **Retour** : `ProjectORM`
Update project metadata or LLM settings.


| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `project` | `ProjectORM` | ✅ | `—` | Paramètre `project`. |
| `name` | `str | None` | ❌ | `None` | Paramètre `name`. |
| `description` | `str | None` | ❌ | `None` | Paramètre `description`. |
| `language` | `str | None` | ❌ | `None` | Paramètre `language`. |
| `provider` | `str | None` | ❌ | `None` | Paramètre `provider`. |
| `model` | `str | None` | ❌ | `None` | Paramètre `model`. |



#### `ProjectRepository.delete` (`method`)

```python
def delete(project: ProjectORM) -> None
```

- **Retour** : `None`
Delete a project and its cascaded runs, documents, and drift issues.


| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `project` | `ProjectORM` | ✅ | `—` | Paramètre `project`. |




---

### `RunRepository` (`class`)

```python
class RunRepository
```

- **Visibilité** : `public`

- **Source** : `backend/db/repositories.py#L89-L176`

Typed repository for `runs`.


> Signature : `class RunRepository`





#### `RunRepository.__init__` (`method`)

```python
def __init__(session: Session) -> None
```

- **Retour** : `None`
Membre `RunRepository.__init__`.


| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `session` | `Session` | ✅ | `—` | Paramètre `session`. |



#### `RunRepository.create` (`method`)

```python
def create(project_id: str, mode: str, provider: str, model: str | None, status: str = 'pending') -> RunORM
```

- **Retour** : `RunORM`
Create a new RunORM.


| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `project_id` | `str` | ✅ | `—` | Paramètre `project_id`. |
| `mode` | `str` | ✅ | `—` | Paramètre `mode`. |
| `provider` | `str` | ✅ | `—` | Paramètre `provider`. |
| `model` | `str | None` | ✅ | `—` | Paramètre `model`. |
| `status` | `str` | ❌ | `'pending'` | Paramètre `status`. |



#### `RunRepository.get` (`method`)

```python
def get(run_id: str) -> RunORM | None
```

- **Retour** : `RunORM | None`
Fetch a run by ID.


| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `run_id` | `str` | ✅ | `—` | Paramètre `run_id`. |



#### `RunRepository.list_by_project` (`method`)

```python
def list_by_project(project_id: str, limit: int = 20) -> list[RunORM]
```

- **Retour** : `list[RunORM]`
Return recent runs for a project.


| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `project_id` | `str` | ✅ | `—` | Paramètre `project_id`. |
| `limit` | `int` | ❌ | `20` | Paramètre `limit`. |



#### `RunRepository.list_recent` (`method`)

```python
def list_recent(limit: int = 20) -> list[RunORM]
```

- **Retour** : `list[RunORM]`
Return recent runs across all projects.


| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `limit` | `int` | ❌ | `20` | Paramètre `limit`. |



#### `RunRepository.update_progress` (`method`)

```python
def update_progress(run_id: str, status: str | None = None, progress: int | None = None, current_step: str | None = None, modules_processed: int | None = None, cache_hits: int | None = None, llm_calls: int | None = None, tokens_used: int | None = None, estimated_cost_usd: float | None = None, error_message: str | None = None, finished: bool = False) -> RunORM | None
```

- **Retour** : `RunORM | None`
Update execution state, metrics, and progress percentage of a run.


| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `run_id` | `str` | ✅ | `—` | Paramètre `run_id`. |
| `status` | `str | None` | ❌ | `None` | Paramètre `status`. |
| `progress` | `int | None` | ❌ | `None` | Paramètre `progress`. |
| `current_step` | `str | None` | ❌ | `None` | Paramètre `current_step`. |
| `modules_processed` | `int | None` | ❌ | `None` | Paramètre `modules_processed`. |
| `cache_hits` | `int | None` | ❌ | `None` | Paramètre `cache_hits`. |
| `llm_calls` | `int | None` | ❌ | `None` | Paramètre `llm_calls`. |
| `tokens_used` | `int | None` | ❌ | `None` | Paramètre `tokens_used`. |
| `estimated_cost_usd` | `float | None` | ❌ | `None` | Paramètre `estimated_cost_usd`. |
| `error_message` | `str | None` | ❌ | `None` | Paramètre `error_message`. |
| `finished` | `bool` | ❌ | `False` | Paramètre `finished`. |




---

### `DocumentRepository` (`class`)

```python
class DocumentRepository
```

- **Visibilité** : `public`

- **Source** : `backend/db/repositories.py#L179-L259`

Typed repository for versioned `documents`.


> Signature : `class DocumentRepository`





#### `DocumentRepository.__init__` (`method`)

```python
def __init__(session: Session) -> None
```

- **Retour** : `None`
Membre `DocumentRepository.__init__`.


| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `session` | `Session` | ✅ | `—` | Paramètre `session`. |



#### `DocumentRepository.save_version` (`method`)

```python
def save_version(project_id: str, path: str, content: str, doc_type: str = 'markdown') -> DocumentORM
```

- **Retour** : `DocumentORM`
Save a new version of `(project_id, path)` if content changed, or return latest.


| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `project_id` | `str` | ✅ | `—` | Paramètre `project_id`. |
| `path` | `str` | ✅ | `—` | Paramètre `path`. |
| `content` | `str` | ✅ | `—` | Paramètre `content`. |
| `doc_type` | `str` | ❌ | `'markdown'` | Paramètre `doc_type`. |



#### `DocumentRepository.get_latest` (`method`)

```python
def get_latest(project_id: str, path: str) -> DocumentORM | None
```

- **Retour** : `DocumentORM | None`
Fetch the latest version of a document by `(project_id, path)`.


| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `project_id` | `str` | ✅ | `—` | Paramètre `project_id`. |
| `path` | `str` | ✅ | `—` | Paramètre `path`. |



#### `DocumentRepository.get_by_id` (`method`)

```python
def get_by_id(doc_id: str) -> DocumentORM | None
```

- **Retour** : `DocumentORM | None`
Fetch a specific historical document version by primary key.


| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `doc_id` | `str` | ✅ | `—` | Paramètre `doc_id`. |



#### `DocumentRepository.list_versions` (`method`)

```python
def list_versions(project_id: str, path: str) -> list[DocumentORM]
```

- **Retour** : `list[DocumentORM]`
List all stored versions of a document ordered newest first.


| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `project_id` | `str` | ✅ | `—` | Paramètre `project_id`. |
| `path` | `str` | ✅ | `—` | Paramètre `path`. |



#### `DocumentRepository.list_latest_by_project` (`method`)

```python
def list_latest_by_project(project_id: str) -> list[DocumentORM]
```

- **Retour** : `list[DocumentORM]`
Return only the latest version of every distinct document path for a project.


| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `project_id` | `str` | ✅ | `—` | Paramètre `project_id`. |




---

### `DriftIssueRepository` (`class`)

```python
class DriftIssueRepository
```

- **Visibilité** : `public`

- **Source** : `backend/db/repositories.py#L262-L309`

Typed repository for `drift_issues`.


> Signature : `class DriftIssueRepository`





#### `DriftIssueRepository.__init__` (`method`)

```python
def __init__(session: Session) -> None
```

- **Retour** : `None`
Membre `DriftIssueRepository.__init__`.


| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `session` | `Session` | ✅ | `—` | Paramètre `session`. |



#### `DriftIssueRepository.replace_for_project` (`method`)

```python
def replace_for_project(project_id: str, issues: list[dict[str, str | None]], run_id: str | None = None) -> list[DriftIssueORM]
```

- **Retour** : `list[DriftIssueORM]`
Replace current drift issues for a project with the latest check results.


| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `project_id` | `str` | ✅ | `—` | Paramètre `project_id`. |
| `issues` | `list[dict[str, str | None]]` | ✅ | `—` | Paramètre `issues`. |
| `run_id` | `str | None` | ❌ | `None` | Paramètre `run_id`. |



#### `DriftIssueRepository.list_by_project` (`method`)

```python
def list_by_project(project_id: str, severity: str | None = None) -> list[DriftIssueORM]
```

- **Retour** : `list[DriftIssueORM]`
List drift issues for a project, optionally filtered by severity.


| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `project_id` | `str` | ✅ | `—` | Paramètre `project_id`. |
| `severity` | `str | None` | ❌ | `None` | Paramètre `severity`. |




---

### `EvalResultRepository` (`class`)

```python
class EvalResultRepository
```

- **Visibilité** : `public`

- **Source** : `backend/db/repositories.py#L312-L357`

Typed repository for `eval_results`.


> Signature : `class EvalResultRepository`





#### `EvalResultRepository.__init__` (`method`)

```python
def __init__(session: Session) -> None
```

- **Retour** : `None`
Membre `EvalResultRepository.__init__`.


| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `session` | `Session` | ✅ | `—` | Paramètre `session`. |



#### `EvalResultRepository.create` (`method`)

```python
def create(dataset_name: str, provider: str, model: str, endpoint_precision: float, endpoint_recall: float, endpoint_f1: float, drift_detection_accuracy: float, rouge_l: float, details_json: str, project_id: str | None = None) -> EvalResultORM
```

- **Retour** : `EvalResultORM`
Persist a benchmark evaluation result.


| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `dataset_name` | `str` | ✅ | `—` | Paramètre `dataset_name`. |
| `provider` | `str` | ✅ | `—` | Paramètre `provider`. |
| `model` | `str` | ✅ | `—` | Paramètre `model`. |
| `endpoint_precision` | `float` | ✅ | `—` | Paramètre `endpoint_precision`. |
| `endpoint_recall` | `float` | ✅ | `—` | Paramètre `endpoint_recall`. |
| `endpoint_f1` | `float` | ✅ | `—` | Paramètre `endpoint_f1`. |
| `drift_detection_accuracy` | `float` | ✅ | `—` | Paramètre `drift_detection_accuracy`. |
| `rouge_l` | `float` | ✅ | `—` | Paramètre `rouge_l`. |
| `details_json` | `str` | ✅ | `—` | Paramètre `details_json`. |
| `project_id` | `str | None` | ❌ | `None` | Paramètre `project_id`. |



#### `EvalResultRepository.get` (`method`)

```python
def get(eval_id: str) -> EvalResultORM | None
```

- **Retour** : `EvalResultORM | None`
Fetch an evaluation record by ID.


| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `eval_id` | `str` | ✅ | `—` | Paramètre `eval_id`. |



#### `EvalResultRepository.list_all` (`method`)

```python
def list_all(limit: int = 50) -> list[EvalResultORM]
```

- **Retour** : `list[EvalResultORM]`
List recent evaluation runs.


| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `limit` | `int` | ❌ | `50` | Paramètre `limit`. |




---

