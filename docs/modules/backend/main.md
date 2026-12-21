# backend.main

> **Chemin** : `backend/main.py` · **Langage** : `python` · **Couche** : `unknown` · **LOC** : 816

## Aperçu

FastAPI backend application exposing DocAgent persistence, jobs, WebSocket streaming, and evals.


**Concepts clés** : layer:unknown · language:python



## Dépendances

| Cible | Type | Symboles | Portée |
|---|---|---|---|
| `__future__` | `from_import` | annotations | external |
| `asyncio` | `import` | asyncio | external |
| `backend.db.models` | `from_import` | Base | external |
| `backend.db.repositories` | `from_import` | DocumentRepository, DriftIssueRepository, EvalResultRepository, ProjectRepository, RunRepository | external |
| `backend.db.session` | `from_import` | get_db, get_engine, get_session_factory | external |
| `backend.schemas` | `from_import` | AskRequest, AskResponse, DashboardStatsOut, DocumentOut, DocumentSummaryOut, DocumentUpdate, DriftCheckResponse, DriftIssueOut, EstimateOut, EstimateRequest, EvalResultOut, EvalRunRequest, GenerateRequest, JobOut, ProjectCreate, ProjectHealthOut, ProjectOut, ProjectUpdate, ProviderInfoOut, Seq2SeqTrainRequest, TrainingStartRequest | external |
| `backend.services.eval_service` | `from_import` | run_benchmark_evaluation | external |
| `backend.services.job_manager` | `from_import` | job_manager | external |
| `collections.abc` | `from_import` | AsyncIterator | external |
| `contextlib` | `from_import` | asynccontextmanager | external |
| `difflib` | `import` | difflib | external |
| `docagent.cache.database` | `from_import` | DocAgentDatabase | external |
| `docagent.config` | `from_import` | DocAgentConfig, load_config | external |
| `docagent.llm.base` | `from_import` | estimate_project_cost | external |
| `docagent.llm.local_hf` | `from_import` | LocalFinetunedService | external |
| `docagent.llm.local_seq2seq` | `from_import` | LocalSeq2SeqService | external |
| `docagent.llm.prompt_loader` | `from_import` | load_prompt | external |
| `docagent.llm.providers` | `from_import` | create_provider | external |
| `docagent.llm.schemas` | `from_import` | QAAnswerDraft | external |
| `docagent.pipeline` | `from_import` | build_project_ir, run_check, run_diff | external |
| `fastapi` | `from_import` | Depends, FastAPI, HTTPException, WebSocket, WebSocketDisconnect | external |
| `fastapi.middleware.cors` | `from_import` | CORSMiddleware | external |
| `json` | `import` | json | external |
| `os` | `import` | os | external |
| `pathlib` | `from_import` | Path | external |
| `sqlalchemy.orm` | `from_import` | Session | external |
| `subprocess` | `import` | subprocess | external |
| `sys` | `import` | sys | external |
| `typing` | `from_import` | Any | external |
| `yaml` | `import` | yaml | external |





## Symboles



### `_lifespan` (`function`)

```python
async def _lifespan(_app: FastAPI) -> AsyncIterator[None]
```

- **Visibilité** : `protected`
- **Retour** : `AsyncIterator[None]`
- **Source** : `backend/main.py#L67-L71`

Ensure database tables exist on startup.


> Signature : `async def _lifespan(_app: FastAPI) -> AsyncIterator[None]`



| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `_app` | `FastAPI` | ✅ | `—` | Paramètre `_app` (FastAPI). |





---

### `health` (`function`)

```python
def health() -> dict[str, str]
```

- **Visibilité** : `public`
- **Retour** : `dict[str, str]`
- **Source** : `backend/main.py#L91-L93`

Healthcheck endpoint.


> Signature : `def health() -> dict[str, str]`






---

### `list_providers` (`function`)

```python
def list_providers() -> list[ProviderInfoOut]
```

- **Visibilité** : `public`
- **Retour** : `list[ProviderInfoOut]`
- **Source** : `backend/main.py#L97-L126`

List supported LLM providers and whether server-side credentials are present.


> Signature : `def list_providers() -> list[ProviderInfoOut]`






---

### `get_dashboard` (`function`)

```python
def get_dashboard(db: Session = Depends(get_db)) -> DashboardStatsOut
```

- **Visibilité** : `public`
- **Retour** : `DashboardStatsOut`
- **Source** : `backend/main.py#L130-L150`

Return global platform KPIs and recent runs.


> Signature : `def get_dashboard(db: Session = Depends(get_db)) -> DashboardStatsOut`



| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `db` | `Session` | ❌ | `Depends(get_db)` | Paramètre `db` (Session). |





---

### `create_project` (`function`)

```python
def create_project(payload: ProjectCreate, db: Session = Depends(get_db)) -> ProjectOut
```

- **Visibilité** : `public`
- **Retour** : `ProjectOut`
- **Source** : `backend/main.py#L154-L173`

Register a repository path in the DocAgent platform database.


> Signature : `def create_project(payload: ProjectCreate, db: Session = Depends(get_db)) -> ProjectOut`



| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `payload` | `ProjectCreate` | ✅ | `—` | Paramètre `payload` (ProjectCreate). |
| `db` | `Session` | ❌ | `Depends(get_db)` | Paramètre `db` (Session). |





---

### `list_projects` (`function`)

```python
def list_projects(db: Session = Depends(get_db)) -> list[ProjectOut]
```

- **Visibilité** : `public`
- **Retour** : `list[ProjectOut]`
- **Source** : `backend/main.py#L177-L179`

List all registered projects.


> Signature : `def list_projects(db: Session = Depends(get_db)) -> list[ProjectOut]`



| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `db` | `Session` | ❌ | `Depends(get_db)` | Paramètre `db` (Session). |





---

### `get_project` (`function`)

```python
def get_project(project_id: str, db: Session = Depends(get_db)) -> ProjectOut
```

- **Visibilité** : `public`
- **Retour** : `ProjectOut`
- **Source** : `backend/main.py#L183-L188`

Fetch a single project by ID.


> Signature : `def get_project(project_id: str, db: Session = Depends(get_db)) -> ProjectOut`



| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `project_id` | `str` | ✅ | `—` | Paramètre `project_id` (str). |
| `db` | `Session` | ❌ | `Depends(get_db)` | Paramètre `db` (Session). |





---

### `update_project` (`function`)

```python
def update_project(project_id: str, payload: ProjectUpdate, db: Session = Depends(get_db)) -> ProjectOut
```

- **Visibilité** : `public`
- **Retour** : `ProjectOut`
- **Source** : `backend/main.py#L192-L206`

Update project configuration (name, language, provider, model).


> Signature : `def update_project(project_id: str, payload: ProjectUpdate, db: Session = Depends(get_db)) -> ProjectOut`



| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `project_id` | `str` | ✅ | `—` | Paramètre `project_id` (str). |
| `payload` | `ProjectUpdate` | ✅ | `—` | Paramètre `payload` (ProjectUpdate). |
| `db` | `Session` | ❌ | `Depends(get_db)` | Paramètre `db` (Session). |





---

### `delete_project` (`function`)

```python
def delete_project(project_id: str, db: Session = Depends(get_db)) -> None
```

- **Visibilité** : `public`
- **Retour** : `None`
- **Source** : `backend/main.py#L210-L216`

Delete a project and all cascaded runs, documents, and drift issues.


> Signature : `def delete_project(project_id: str, db: Session = Depends(get_db)) -> None`



| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `project_id` | `str` | ✅ | `—` | Paramètre `project_id` (str). |
| `db` | `Session` | ❌ | `Depends(get_db)` | Paramètre `db` (Session). |





---

### `start_generate` (`function`)

```python
def start_generate(project_id: str, payload: GenerateRequest, db: Session = Depends(get_db)) -> JobOut
```

- **Visibilité** : `public`
- **Retour** : `JobOut`
- **Source** : `backend/main.py#L220-L239`

Enqueue an asynchronous DocAgent documentation generation job.


> Signature : `def start_generate(project_id: str, payload: GenerateRequest, db: Session = Depends(get_db)) -> JobOut`



| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `project_id` | `str` | ✅ | `—` | Paramètre `project_id` (str). |
| `payload` | `GenerateRequest` | ✅ | `—` | Paramètre `payload` (GenerateRequest). |
| `db` | `Session` | ❌ | `Depends(get_db)` | Paramètre `db` (Session). |





---

### `list_project_runs` (`function`)

```python
def list_project_runs(project_id: str, db: Session = Depends(get_db)) -> list[JobOut]
```

- **Visibilité** : `public`
- **Retour** : `list[JobOut]`
- **Source** : `backend/main.py#L243-L248`

List recent runs for a project.


> Signature : `def list_project_runs(project_id: str, db: Session = Depends(get_db)) -> list[JobOut]`



| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `project_id` | `str` | ✅ | `—` | Paramètre `project_id` (str). |
| `db` | `Session` | ❌ | `Depends(get_db)` | Paramètre `db` (Session). |





---

### `get_job` (`function`)

```python
def get_job(job_id: str, db: Session = Depends(get_db)) -> JobOut
```

- **Visibilité** : `public`
- **Retour** : `JobOut`
- **Source** : `backend/main.py#L252-L257`

Fetch current job status and metrics.


> Signature : `def get_job(job_id: str, db: Session = Depends(get_db)) -> JobOut`



| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `job_id` | `str` | ✅ | `—` | Paramètre `job_id` (str). |
| `db` | `Session` | ❌ | `Depends(get_db)` | Paramètre `db` (Session). |





---

### `stream_job` (`function`)

```python
async def stream_job(websocket: WebSocket, job_id: str) -> None
```

- **Visibilité** : `public`
- **Retour** : `None`
- **Source** : `backend/main.py#L261-L323`

Stream real-time progress events for an asynchronous generation job.


> Signature : `async def stream_job(websocket: WebSocket, job_id: str) -> None`



| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `websocket` | `WebSocket` | ✅ | `—` | Paramètre `websocket` (WebSocket). |
| `job_id` | `str` | ✅ | `—` | Paramètre `job_id` (str). |





---

### `list_project_docs` (`function`)

```python
def list_project_docs(project_id: str, db: Session = Depends(get_db)) -> list[DocumentSummaryOut]
```

- **Visibilité** : `public`
- **Retour** : `list[DocumentSummaryOut]`
- **Source** : `backend/main.py#L327-L332`

List latest versioned documents stored for a project.


> Signature : `def list_project_docs(project_id: str, db: Session = Depends(get_db)) -> list[DocumentSummaryOut]`



| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `project_id` | `str` | ✅ | `—` | Paramètre `project_id` (str). |
| `db` | `Session` | ❌ | `Depends(get_db)` | Paramètre `db` (Session). |





---

### `get_project_doc_version` (`function`)

```python
def get_project_doc_version(project_id: str, doc_id: str, db: Session = Depends(get_db)) -> DocumentOut
```

- **Visibilité** : `public`
- **Retour** : `DocumentOut`
- **Source** : `backend/main.py#L336-L355`

Fetch a specific historical version of a project document.


> Signature : `def get_project_doc_version(project_id: str, doc_id: str, db: Session = Depends(get_db)) -> DocumentOut`



| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `project_id` | `str` | ✅ | `—` | Paramètre `project_id` (str). |
| `doc_id` | `str` | ✅ | `—` | Paramètre `doc_id` (str). |
| `db` | `Session` | ❌ | `Depends(get_db)` | Paramètre `db` (Session). |





---

### `get_project_doc` (`function`)

```python
def get_project_doc(project_id: str, doc_path: str, db: Session = Depends(get_db)) -> DocumentOut
```

- **Visibilité** : `public`
- **Retour** : `DocumentOut`
- **Source** : `backend/main.py#L359-L385`

Fetch a document's latest content and version history.


> Signature : `def get_project_doc(project_id: str, doc_path: str, db: Session = Depends(get_db)) -> DocumentOut`



| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `project_id` | `str` | ✅ | `—` | Paramètre `project_id` (str). |
| `doc_path` | `str` | ✅ | `—` | Paramètre `doc_path` (str). |
| `db` | `Session` | ❌ | `Depends(get_db)` | Paramètre `db` (Session). |





---

### `update_project_doc` (`function`)

```python
def update_project_doc(project_id: str, doc_path: str, payload: DocumentUpdate, db: Session = Depends(get_db)) -> DocumentOut
```

- **Visibilité** : `public`
- **Retour** : `DocumentOut`
- **Source** : `backend/main.py#L389-L421`

Save a manual edit as a new document version in DB and write to disk.


> Signature : `def update_project_doc(project_id: str, doc_path: str, payload: DocumentUpdate, db: Session = Depends(get_db)) -> DocumentOut`



| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `project_id` | `str` | ✅ | `—` | Paramètre `project_id` (str). |
| `doc_path` | `str` | ✅ | `—` | Paramètre `doc_path` (str). |
| `payload` | `DocumentUpdate` | ✅ | `—` | Paramètre `payload` (DocumentUpdate). |
| `db` | `Session` | ❌ | `Depends(get_db)` | Paramètre `db` (Session). |





---

### `get_project_openapi` (`function`)

```python
def get_project_openapi(project_id: str, db: Session = Depends(get_db)) -> dict[str, Any]
```

- **Visibilité** : `public`
- **Retour** : `dict[str, Any]`
- **Source** : `backend/main.py#L425-L440`

Return parsed OpenAPI 3.1 JSON for the project.


> Signature : `def get_project_openapi(project_id: str, db: Session = Depends(get_db)) -> dict[str, Any]`



| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `project_id` | `str` | ✅ | `—` | Paramètre `project_id` (str). |
| `db` | `Session` | ❌ | `Depends(get_db)` | Paramètre `db` (Session). |





---

### `get_project_diff` (`function`)

```python
def get_project_diff(project_id: str, db: Session = Depends(get_db)) -> list[dict[str, str]]
```

- **Visibilité** : `public`
- **Retour** : `list[dict[str, str]]`
- **Source** : `backend/main.py#L444-L469`

Compute proposed documentation diffs using `docagent.pipeline.run_diff`.


> Signature : `def get_project_diff(project_id: str, db: Session = Depends(get_db)) -> list[dict[str, str]]`



| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `project_id` | `str` | ✅ | `—` | Paramètre `project_id` (str). |
| `db` | `Session` | ❌ | `Depends(get_db)` | Paramètre `db` (Session). |





---

### `check_project_drift` (`function`)

```python
def check_project_drift(project_id: str, db: Session = Depends(get_db)) -> DriftCheckResponse
```

- **Visibilité** : `public`
- **Retour** : `DriftCheckResponse`
- **Source** : `backend/main.py#L473-L504`

Run DocAgent drift detection on disk and persist issues into `drift_issues`.


> Signature : `def check_project_drift(project_id: str, db: Session = Depends(get_db)) -> DriftCheckResponse`



| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `project_id` | `str` | ✅ | `—` | Paramètre `project_id` (str). |
| `db` | `Session` | ❌ | `Depends(get_db)` | Paramètre `db` (Session). |





---

### `get_project_drift` (`function`)

```python
def get_project_drift(project_id: str, severity: str | None = None, db: Session = Depends(get_db)) -> list[DriftIssueOut]
```

- **Visibilité** : `public`
- **Retour** : `list[DriftIssueOut]`
- **Source** : `backend/main.py#L508-L517`

Retrieve persisted drift issues for a project, optionally filtered by severity.


> Signature : `def get_project_drift(project_id: str, severity: str | None = None, db: Session = Depends(get_db)) -> list[DriftIssueOut]`



| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `project_id` | `str` | ✅ | `—` | Paramètre `project_id` (str). |
| `severity` | `str | None` | ❌ | `None` | Paramètre `severity` (str | None). |
| `db` | `Session` | ❌ | `Depends(get_db)` | Paramètre `db` (Session). |





---

### `estimate_cost` (`function`)

```python
def estimate_cost(payload: EstimateRequest, db: Session = Depends(get_db)) -> EstimateOut
```

- **Visibilité** : `public`
- **Retour** : `EstimateOut`
- **Source** : `backend/main.py#L521-L551`

Estimate token usage and USD cost before running LLM generation.


> Signature : `def estimate_cost(payload: EstimateRequest, db: Session = Depends(get_db)) -> EstimateOut`



| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `payload` | `EstimateRequest` | ✅ | `—` | Paramètre `payload` (EstimateRequest). |
| `db` | `Session` | ❌ | `Depends(get_db)` | Paramètre `db` (Session). |





---

### `run_eval` (`function`)

```python
def run_eval(payload: EvalRunRequest, db: Session = Depends(get_db)) -> EvalResultOut
```

- **Visibilité** : `public`
- **Retour** : `EvalResultOut`
- **Source** : `backend/main.py#L555-L579`

Run benchmark evaluation over `datasets/` and store metrics in `eval_results`.


> Signature : `def run_eval(payload: EvalRunRequest, db: Session = Depends(get_db)) -> EvalResultOut`



| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `payload` | `EvalRunRequest` | ✅ | `—` | Paramètre `payload` (EvalRunRequest). |
| `db` | `Session` | ❌ | `Depends(get_db)` | Paramètre `db` (Session). |





---

### `list_evals` (`function`)

```python
def list_evals(db: Session = Depends(get_db)) -> list[EvalResultOut]
```

- **Visibilité** : `public`
- **Retour** : `list[EvalResultOut]`
- **Source** : `backend/main.py#L583-L585`

List persisted evaluation runs.


> Signature : `def list_evals(db: Session = Depends(get_db)) -> list[EvalResultOut]`



| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `db` | `Session` | ❌ | `Depends(get_db)` | Paramètre `db` (Session). |





---

### `get_eval` (`function`)

```python
def get_eval(eval_id: str, db: Session = Depends(get_db)) -> EvalResultOut
```

- **Visibilité** : `public`
- **Retour** : `EvalResultOut`
- **Source** : `backend/main.py#L589-L594`

Retrieve a single evaluation result by ID.


> Signature : `def get_eval(eval_id: str, db: Session = Depends(get_db)) -> EvalResultOut`



| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `eval_id` | `str` | ✅ | `—` | Paramètre `eval_id` (str). |
| `db` | `Session` | ❌ | `Depends(get_db)` | Paramètre `db` (Session). |





---

### `get_project_health` (`function`)

```python
def get_project_health(project_id: str, db: Session = Depends(get_db)) -> ProjectHealthOut
```

- **Visibilité** : `public`
- **Retour** : `ProjectHealthOut`
- **Source** : `backend/main.py#L598-L629`

Compute a deterministic 0-100 documentation health score for a project.


> Signature : `def get_project_health(project_id: str, db: Session = Depends(get_db)) -> ProjectHealthOut`



| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `project_id` | `str` | ✅ | `—` | Paramètre `project_id` (str). |
| `db` | `Session` | ❌ | `Depends(get_db)` | Paramètre `db` (Session). |





---

### `ask_project_assistant` (`function`)

```python
def ask_project_assistant(project_id: str, payload: AskRequest, db: Session = Depends(get_db)) -> AskResponse
```

- **Visibilité** : `public`
- **Retour** : `AskResponse`
- **Source** : `backend/main.py#L633-L701`

Answer a developer question strictly grounded in the project's IR/SQLite index.


> Signature : `def ask_project_assistant(project_id: str, payload: AskRequest, db: Session = Depends(get_db)) -> AskResponse`



| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `project_id` | `str` | ✅ | `—` | Paramètre `project_id` (str). |
| `payload` | `AskRequest` | ✅ | `—` | Paramètre `payload` (AskRequest). |
| `db` | `Session` | ❌ | `Depends(get_db)` | Paramètre `db` (Session). |





---

### `_ACTIVE_TRAINING_PROC` (`constant`)

```python
_ACTIVE_TRAINING_PROC: subprocess.Popen[bytes] | None
```

- **Visibilité** : `protected`
- **Retour** : `subprocess.Popen[bytes] | None`
- **Source** : `backend/main.py#L704-L704`

Symbole `_ACTIVE_TRAINING_PROC` (constant).


> Signature : `_ACTIVE_TRAINING_PROC: subprocess.Popen[bytes] | None`






---

### `_read_json_file` (`function`)

```python
def _read_json_file(path: Path) -> dict[str, Any] | None
```

- **Visibilité** : `protected`
- **Retour** : `dict[str, Any] | None`
- **Source** : `backend/main.py#L707-L714`

Symbole `_read_json_file` (function).


> Signature : `def _read_json_file(path: Path) -> dict[str, Any] | None`



| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `path` | `Path` | ✅ | `—` | Paramètre `path` (Path). |





---

### `get_training_overview` (`function`)

```python
def get_training_overview() -> dict[str, Any]
```

- **Visibilité** : `public`
- **Retour** : `dict[str, Any]`
- **Source** : `backend/main.py#L718-L740`

Return preprocessed CodeSearchNet dataset stats, LoRA training status, and eval comparison.


> Signature : `def get_training_overview() -> dict[str, Any]`






---

### `start_lora_training` (`function`)

```python
def start_lora_training(payload: TrainingStartRequest) -> dict[str, Any]
```

- **Visibilité** : `public`
- **Retour** : `dict[str, Any]`
- **Source** : `backend/main.py#L744-L764`

Launch LoRA fine-tuning in a separate Python process if none is active.


> Signature : `def start_lora_training(payload: TrainingStartRequest) -> dict[str, Any]`



| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `payload` | `TrainingStartRequest` | ✅ | `—` | Paramètre `payload` (TrainingStartRequest). |





---

### `start_lora_evaluation` (`function`)

```python
def start_lora_evaluation(max_samples: int = 50) -> dict[str, Any]
```

- **Visibilité** : `public`
- **Retour** : `dict[str, Any]`
- **Source** : `backend/main.py#L768-L776`

Launch controlled Base vs LoRA Fine-Tuned evaluation in a separate process.


> Signature : `def start_lora_evaluation(max_samples: int = 50) -> dict[str, Any]`



| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `max_samples` | `int` | ❌ | `50` | Paramètre `max_samples` (int). |





---

### `start_seq2seq_training` (`function`)

```python
def start_seq2seq_training(payload: Seq2SeqTrainRequest) -> dict[str, Any]
```

- **Visibilité** : `public`
- **Retour** : `dict[str, Any]`
- **Source** : `backend/main.py#L780-L798`

Launch from-scratch Seq2Seq Transformer training in a separate Python process.


> Signature : `def start_seq2seq_training(payload: Seq2SeqTrainRequest) -> dict[str, Any]`



| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `payload` | `Seq2SeqTrainRequest` | ✅ | `—` | Paramètre `payload` (Seq2SeqTrainRequest). |





---

### `start_seq2seq_evaluation` (`function`)

```python
def start_seq2seq_evaluation(max_samples: int = 100) -> dict[str, Any]
```

- **Visibilité** : `public`
- **Retour** : `dict[str, Any]`
- **Source** : `backend/main.py#L802-L816`

Launch evaluation of the custom from-scratch Seq2Seq Transformer vs random baseline.


> Signature : `def start_seq2seq_evaluation(max_samples: int = 100) -> dict[str, Any]`



| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `max_samples` | `int` | ❌ | `100` | Paramètre `max_samples` (int). |





---

