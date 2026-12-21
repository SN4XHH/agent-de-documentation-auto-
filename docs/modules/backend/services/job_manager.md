# backend.services.job_manager

> **Chemin** : `backend/services/job_manager.py` · **Langage** : `python` · **Couche** : `service` · **LOC** : 240

## Aperçu

Asynchronous background job runner with live WebSocket progress streaming.


**Concepts clés** : layer:service · language:python



## Dépendances

| Cible | Type | Symboles | Portée |
|---|---|---|---|
| `__future__` | `from_import` | annotations | external |
| `asyncio` | `import` | asyncio | external |
| `backend.db.repositories` | `from_import` | DocumentRepository, DriftIssueRepository, ProjectRepository, RunRepository | external |
| `backend.db.session` | `from_import` | get_session_factory | external |
| `docagent.config` | `from_import` | DocAgentConfig, load_config | external |
| `docagent.pipeline` | `from_import` | run_generate | external |
| `pathlib` | `from_import` | Path | external |
| `threading` | `import` | threading | external |
| `typing` | `from_import` | Any | external |





## Symboles



### `_infer_doc_type` (`function`)

```python
def _infer_doc_type(rel_path: str) -> str
```

- **Visibilité** : `protected`
- **Retour** : `str`
- **Source** : `backend/services/job_manager.py#L21-L33`

Classify generated documentation path into a clean document type label.


> Signature : `def _infer_doc_type(rel_path: str) -> str`



| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `rel_path` | `str` | ✅ | `—` | Paramètre `rel_path` (str). |





---

### `JobManager` (`class`)

```python
class JobManager
```

- **Visibilité** : `public`

- **Source** : `backend/services/job_manager.py#L36-L237`

Coordinates background DocAgent runs and pushes progress frames to WS subscribers.


> Signature : `class JobManager`





#### `JobManager.__init__` (`method`)

```python
def __init__() -> None
```

- **Retour** : `None`
Membre `JobManager.__init__`.



#### `JobManager.subscribe` (`method`)

```python
def subscribe(run_id: str, loop: asyncio.AbstractEventLoop) -> asyncio.Queue[dict[str, Any]]
```

- **Retour** : `asyncio.Queue[dict[str, Any]]`
Register an asyncio queue to receive live progress events for `run_id`.


| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `run_id` | `str` | ✅ | `—` | Paramètre `run_id`. |
| `loop` | `asyncio.AbstractEventLoop` | ✅ | `—` | Paramètre `loop`. |



#### `JobManager.unsubscribe` (`method`)

```python
def unsubscribe(run_id: str, queue: asyncio.Queue[dict[str, Any]]) -> None
```

- **Retour** : `None`
Remove a subscriber queue when a WebSocket disconnects.


| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `run_id` | `str` | ✅ | `—` | Paramètre `run_id`. |
| `queue` | `asyncio.Queue[dict[str, Any]]` | ✅ | `—` | Paramètre `queue`. |



#### `JobManager._emit` (`method`)

```python
def _emit(run_id: str, event: dict[str, Any]) -> None
```

- **Retour** : `None`
Membre `JobManager._emit`.


| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `run_id` | `str` | ✅ | `—` | Paramètre `run_id`. |
| `event` | `dict[str, Any]` | ✅ | `—` | Paramètre `event`. |



#### `JobManager.start_generation_job` (`method`)

```python
def start_generation_job(project_id: str, mode: str = 'full', provider_override: str | None = None, model_override: str | None = None, lang_override: str | None = None) -> str
```

- **Retour** : `str`
Create a pending RunORM and execute DocAgent generation in a background thread.


| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `project_id` | `str` | ✅ | `—` | Paramètre `project_id`. |
| `mode` | `str` | ❌ | `'full'` | Paramètre `mode`. |
| `provider_override` | `str | None` | ❌ | `None` | Paramètre `provider_override`. |
| `model_override` | `str | None` | ❌ | `None` | Paramètre `model_override`. |
| `lang_override` | `str | None` | ❌ | `None` | Paramètre `lang_override`. |



#### `JobManager._execute_run` (`method`)

```python
def _execute_run(run_id: str, project_id: str, mode: str, eff_provider: str, eff_model: str | None, eff_lang: str) -> None
```

- **Retour** : `None`
Membre `JobManager._execute_run`.


| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `run_id` | `str` | ✅ | `—` | Paramètre `run_id`. |
| `project_id` | `str` | ✅ | `—` | Paramètre `project_id`. |
| `mode` | `str` | ✅ | `—` | Paramètre `mode`. |
| `eff_provider` | `str` | ✅ | `—` | Paramètre `eff_provider`. |
| `eff_model` | `str | None` | ✅ | `—` | Paramètre `eff_model`. |
| `eff_lang` | `str` | ✅ | `—` | Paramètre `eff_lang`. |



#### `JobManager._push_progress` (`method`)

```python
def _push_progress(run_repo: RunRepository, run_id: str, status: str, progress: int, step: str) -> None
```

- **Retour** : `None`
Membre `JobManager._push_progress`.


| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `run_repo` | `RunRepository` | ✅ | `—` | Paramètre `run_repo`. |
| `run_id` | `str` | ✅ | `—` | Paramètre `run_id`. |
| `status` | `str` | ✅ | `—` | Paramètre `status`. |
| `progress` | `int` | ✅ | `—` | Paramètre `progress`. |
| `step` | `str` | ✅ | `—` | Paramètre `step`. |




---

