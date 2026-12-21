# backend.schemas

> **Chemin** : `backend/schemas.py` · **Langage** : `python` · **Couche** : `domain` · **LOC** : 261

## Aperçu

Pydantic v2 request and response schemas for the DocAgent FastAPI backend.


**Concepts clés** : layer:domain · language:python



## Dépendances

| Cible | Type | Symboles | Portée |
|---|---|---|---|
| `__future__` | `from_import` | annotations | external |
| `datetime` | `from_import` | datetime | external |
| `pydantic` | `from_import` | BaseModel, ConfigDict, Field | external |
| `typing` | `from_import` | Any, Literal | external |




## Schémas & Modèles


### `AskRequest` (`pydantic`)


Developer question directed to the grounded LLM code assistant.



| Champ | Type | Requis | Défaut |
|---|---|---|---|
| `question` | `str` | ✅ | `Field(min_length=2, max_length=2000)` |
| `provider` | `ProviderLiteral | None` | ❌ | `None` |
| `model` | `str | None` | ❌ | `None` |
| `lang` | `Literal['fr', 'en'] | None` | ❌ | `None` |



### `AskResponse` (`pydantic`)


Grounded LLM answer citing exact IR modules and symbols.



| Champ | Type | Requis | Défaut |
|---|---|---|---|
| `answer` | `str` | ✅ | `—` |
| `cited_modules` | `list[str]` | ✅ | `—` |
| `cited_symbols` | `list[str]` | ✅ | `—` |
| `confidence` | `str` | ✅ | `—` |
| `provider` | `str` | ✅ | `—` |
| `model` | `str` | ✅ | `—` |
| `tokens` | `int` | ✅ | `—` |



### `DashboardStatsOut` (`pydantic`)


Aggregate platform statistics for Dashboard UI.



| Champ | Type | Requis | Défaut |
|---|---|---|---|
| `projects_count` | `int` | ✅ | `—` |
| `runs_count` | `int` | ✅ | `—` |
| `documents_count` | `int` | ✅ | `—` |
| `open_drift_errors` | `int` | ✅ | `—` |
| `health_score` | `int` | ❌ | `100` |
| `latest_eval` | `EvalResultOut | None` | ❌ | `None` |
| `recent_runs` | `list[JobOut]` | ❌ | `Field(default_factory=list)` |



### `DocumentOut` (`other`)


Full document content with version history metadata.



| Champ | Type | Requis | Défaut |
|---|---|---|---|
| `content` | `str` | ✅ | `—` |
| `versions` | `list[DocumentSummaryOut]` | ❌ | `Field(default_factory=list)` |



### `DocumentSummaryOut` (`pydantic`)


Latest version metadata for a documentation file.



| Champ | Type | Requis | Défaut |
|---|---|---|---|
| `id` | `str` | ✅ | `—` |
| `project_id` | `str` | ✅ | `—` |
| `path` | `str` | ✅ | `—` |
| `doc_type` | `str` | ✅ | `—` |
| `version` | `int` | ✅ | `—` |
| `sha256` | `str` | ✅ | `—` |
| `created_at` | `datetime` | ✅ | `—` |



### `DocumentUpdate` (`pydantic`)


Manual edit payload creating a new document version.



| Champ | Type | Requis | Défaut |
|---|---|---|---|
| `content` | `str` | ✅ | `—` |
| `doc_type` | `str` | ❌ | `'markdown'` |



### `DriftCheckResponse` (`pydantic`)


Summary returned after running `docagent` drift check.



| Champ | Type | Requis | Défaut |
|---|---|---|---|
| `project_id` | `str` | ✅ | `—` |
| `error_count` | `int` | ✅ | `—` |
| `warning_count` | `int` | ✅ | `—` |
| `info_count` | `int` | ✅ | `—` |
| `issues` | `list[DriftIssueOut]` | ✅ | `—` |



### `DriftIssueOut` (`pydantic`)


Persisted code-to-documentation drift issue.



| Champ | Type | Requis | Défaut |
|---|---|---|---|
| `id` | `str` | ✅ | `—` |
| `project_id` | `str` | ✅ | `—` |
| `run_id` | `str | None` | ❌ | `—` |
| `severity` | `str` | ✅ | `—` |
| `category` | `str` | ✅ | `—` |
| `target` | `str` | ✅ | `—` |
| `doc_file` | `str | None` | ❌ | `—` |
| `message` | `str` | ✅ | `—` |
| `resolved` | `bool` | ✅ | `—` |
| `created_at` | `datetime` | ✅ | `—` |



### `EstimateOut` (`pydantic`)


Estimated token and USD cost breakdown.



| Champ | Type | Requis | Défaut |
|---|---|---|---|
| `provider` | `str` | ✅ | `—` |
| `model` | `str` | ✅ | `—` |
| `modules_count` | `int` | ✅ | `—` |
| `batches` | `int` | ✅ | `—` |
| `estimated_input_tokens` | `int` | ✅ | `—` |
| `estimated_output_tokens` | `int` | ✅ | `—` |
| `estimated_cost_usd` | `float` | ✅ | `—` |



### `EstimateRequest` (`pydantic`)


Request payload for pre-flight token and cost estimation.



| Champ | Type | Requis | Défaut |
|---|---|---|---|
| `project_id` | `str | None` | ❌ | `None` |
| `root_path` | `str | None` | ❌ | `None` |
| `provider` | `ProviderLiteral` | ❌ | `'gemini'` |
| `model` | `str | None` | ❌ | `None` |



### `EvalResultOut` (`pydantic`)


Evaluation scores persisted in `eval_results`.



| Champ | Type | Requis | Défaut |
|---|---|---|---|
| `id` | `str` | ✅ | `—` |
| `project_id` | `str | None` | ❌ | `—` |
| `dataset_name` | `str` | ✅ | `—` |
| `provider` | `str` | ✅ | `—` |
| `model` | `str` | ✅ | `—` |
| `endpoint_precision` | `float` | ✅ | `—` |
| `endpoint_recall` | `float` | ✅ | `—` |
| `endpoint_f1` | `float` | ✅ | `—` |
| `drift_detection_accuracy` | `float` | ✅ | `—` |
| `rouge_l` | `float` | ✅ | `—` |
| `details_json` | `str` | ✅ | `—` |
| `created_at` | `datetime` | ✅ | `—` |



### `EvalRunRequest` (`pydantic`)


Payload to run evaluation on the benchmark datasets.



| Champ | Type | Requis | Défaut |
|---|---|---|---|
| `datasets_dir` | `str` | ❌ | `'datasets'` |
| `provider` | `ProviderLiteral` | ❌ | `'mock'` |
| `model` | `str | None` | ❌ | `None` |
| `lang` | `Literal['fr', 'en']` | ❌ | `'en'` |
| `project_id` | `str | None` | ❌ | `None` |



### `GenerateRequest` (`pydantic`)


Payload to trigger an asynchronous documentation generation job.



| Champ | Type | Requis | Défaut |
|---|---|---|---|
| `mode` | `Literal['full', 'incremental']` | ❌ | `'full'` |
| `provider` | `ProviderLiteral | None` | ❌ | `None` |
| `model` | `str | None` | ❌ | `None` |
| `lang` | `Literal['fr', 'en'] | None` | ❌ | `None` |



### `JobOut` (`pydantic`)


Asynchronous generation job status and metrics.



| Champ | Type | Requis | Défaut |
|---|---|---|---|
| `id` | `str` | ✅ | `—` |
| `project_id` | `str` | ✅ | `—` |
| `mode` | `str` | ✅ | `—` |
| `status` | `str` | ✅ | `—` |
| `provider` | `str` | ✅ | `—` |
| `model` | `str | None` | ❌ | `—` |
| `progress` | `int` | ✅ | `—` |
| `current_step` | `str` | ✅ | `—` |
| `modules_processed` | `int` | ✅ | `—` |
| `cache_hits` | `int` | ✅ | `—` |
| `llm_calls` | `int` | ✅ | `—` |
| `tokens_used` | `int` | ✅ | `—` |
| `estimated_cost_usd` | `float` | ✅ | `—` |
| `error_message` | `str | None` | ❌ | `—` |
| `started_at` | `datetime` | ✅ | `—` |
| `finished_at` | `datetime | None` | ❌ | `—` |



### `ProjectCreate` (`pydantic`)


Payload to register a repository project.



| Champ | Type | Requis | Défaut |
|---|---|---|---|
| `name` | `str` | ✅ | `Field(min_length=1, max_length=200)` |
| `root_path` | `str` | ✅ | `Field(min_length=1, max_length=1024)` |
| `description` | `str` | ❌ | `''` |
| `language` | `Literal['fr', 'en']` | ❌ | `'fr'` |
| `provider` | `ProviderLiteral` | ❌ | `'gemini'` |
| `model` | `str | None` | ❌ | `None` |



### `ProjectHealthCheckPayload` (`pydantic`)


Optional extra metadata for OpenAPI preview responses.



| Champ | Type | Requis | Défaut |
|---|---|---|---|
| `spec` | `dict[str, Any]` | ✅ | `—` |



### `ProjectHealthOut` (`pydantic`)


Documentation health score breakdown for a single project.



| Champ | Type | Requis | Défaut |
|---|---|---|---|
| `project_id` | `str` | ✅ | `—` |
| `score` | `int` | ✅ | `—` |
| `documents_count` | `int` | ✅ | `—` |
| `error_count` | `int` | ✅ | `—` |
| `warning_count` | `int` | ✅ | `—` |
| `has_openapi` | `bool` | ✅ | `—` |
| `has_architecture` | `bool` | ✅ | `—` |



### `ProjectOut` (`pydantic`)


Serialized project record.



| Champ | Type | Requis | Défaut |
|---|---|---|---|
| `id` | `str` | ✅ | `—` |
| `name` | `str` | ✅ | `—` |
| `root_path` | `str` | ✅ | `—` |
| `description` | `str` | ✅ | `—` |
| `language` | `str` | ✅ | `—` |
| `provider` | `str` | ✅ | `—` |
| `model` | `str | None` | ❌ | `—` |
| `created_at` | `datetime` | ✅ | `—` |
| `updated_at` | `datetime` | ✅ | `—` |



### `ProjectUpdate` (`pydantic`)


Payload to update project settings or LLM defaults.



| Champ | Type | Requis | Défaut |
|---|---|---|---|
| `name` | `str | None` | ❌ | `None` |
| `description` | `str | None` | ❌ | `None` |
| `language` | `Literal['fr', 'en'] | None` | ❌ | `None` |
| `provider` | `ProviderLiteral | None` | ❌ | `None` |
| `model` | `str | None` | ❌ | `None` |



### `ProviderInfoOut` (`pydantic`)


LLM provider availability metadata (never exposing secret API keys).



| Champ | Type | Requis | Défaut |
|---|---|---|---|
| `name` | `str` | ✅ | `—` |
| `default_model` | `str` | ✅ | `—` |
| `env_var` | `str | None` | ❌ | `—` |
| `configured` | `bool` | ✅ | `—` |



### `Seq2SeqTrainRequest` (`pydantic`)


Payload to train the custom from-scratch Seq2Seq Transformer.



| Champ | Type | Requis | Défaut |
|---|---|---|---|
| `max_train_samples` | `int` | ❌ | `Field(default=4096, ge=100, le=200000)` |
| `max_val_samples` | `int` | ❌ | `Field(default=512, ge=32, le=20000)` |
| `epochs` | `int` | ❌ | `Field(default=6, ge=1, le=30)` |



### `TrainingStartRequest` (`pydantic`)


Payload to launch a background LoRA fine-tuning run.



| Champ | Type | Requis | Défaut |
|---|---|---|---|
| `max_train_samples` | `int` | ❌ | `Field(default=128, ge=8, le=50000)` |
| `max_eval_samples` | `int` | ❌ | `Field(default=40, ge=8, le=5000)` |
| `epochs` | `int` | ❌ | `Field(default=1, ge=1, le=5)` |
| `promote` | `bool` | ❌ | `True` |





## Symboles



### `ProjectCreate` (`class`)

```python
class ProjectCreate(BaseModel)
```

- **Visibilité** : `public`

- **Source** : `backend/schemas.py#L13-L21`

Payload to register a repository project.


> Signature : `class ProjectCreate(BaseModel)`





#### `ProjectCreate.name` (`property`)

```python
name: str = Field(min_length=1, max_length=200)
```

- **Retour** : `str`
Membre `ProjectCreate.name`.



#### `ProjectCreate.root_path` (`property`)

```python
root_path: str = Field(min_length=1, max_length=1024)
```

- **Retour** : `str`
Membre `ProjectCreate.root_path`.



#### `ProjectCreate.description` (`property`)

```python
description: str = ''
```

- **Retour** : `str`
Membre `ProjectCreate.description`.



#### `ProjectCreate.language` (`property`)

```python
language: Literal['fr', 'en'] = 'fr'
```

- **Retour** : `Literal['fr', 'en']`
Membre `ProjectCreate.language`.



#### `ProjectCreate.provider` (`property`)

```python
provider: ProviderLiteral = 'gemini'
```

- **Retour** : `ProviderLiteral`
Membre `ProjectCreate.provider`.



#### `ProjectCreate.model` (`property`)

```python
model: str | None = None
```

- **Retour** : `str | None`
Membre `ProjectCreate.model`.




---

### `ProjectUpdate` (`class`)

```python
class ProjectUpdate(BaseModel)
```

- **Visibilité** : `public`

- **Source** : `backend/schemas.py#L24-L31`

Payload to update project settings or LLM defaults.


> Signature : `class ProjectUpdate(BaseModel)`





#### `ProjectUpdate.name` (`property`)

```python
name: str | None = None
```

- **Retour** : `str | None`
Membre `ProjectUpdate.name`.



#### `ProjectUpdate.description` (`property`)

```python
description: str | None = None
```

- **Retour** : `str | None`
Membre `ProjectUpdate.description`.



#### `ProjectUpdate.language` (`property`)

```python
language: Literal['fr', 'en'] | None = None
```

- **Retour** : `Literal['fr', 'en'] | None`
Membre `ProjectUpdate.language`.



#### `ProjectUpdate.provider` (`property`)

```python
provider: ProviderLiteral | None = None
```

- **Retour** : `ProviderLiteral | None`
Membre `ProjectUpdate.provider`.



#### `ProjectUpdate.model` (`property`)

```python
model: str | None = None
```

- **Retour** : `str | None`
Membre `ProjectUpdate.model`.




---

### `ProjectOut` (`class`)

```python
class ProjectOut(BaseModel)
```

- **Visibilité** : `public`

- **Source** : `backend/schemas.py#L34-L47`

Serialized project record.


> Signature : `class ProjectOut(BaseModel)`





#### `ProjectOut.id` (`property`)

```python
id: str
```

- **Retour** : `str`
Membre `ProjectOut.id`.



#### `ProjectOut.name` (`property`)

```python
name: str
```

- **Retour** : `str`
Membre `ProjectOut.name`.



#### `ProjectOut.root_path` (`property`)

```python
root_path: str
```

- **Retour** : `str`
Membre `ProjectOut.root_path`.



#### `ProjectOut.description` (`property`)

```python
description: str
```

- **Retour** : `str`
Membre `ProjectOut.description`.



#### `ProjectOut.language` (`property`)

```python
language: str
```

- **Retour** : `str`
Membre `ProjectOut.language`.



#### `ProjectOut.provider` (`property`)

```python
provider: str
```

- **Retour** : `str`
Membre `ProjectOut.provider`.



#### `ProjectOut.model` (`property`)

```python
model: str | None
```

- **Retour** : `str | None`
Membre `ProjectOut.model`.



#### `ProjectOut.created_at` (`property`)

```python
created_at: datetime
```

- **Retour** : `datetime`
Membre `ProjectOut.created_at`.



#### `ProjectOut.updated_at` (`property`)

```python
updated_at: datetime
```

- **Retour** : `datetime`
Membre `ProjectOut.updated_at`.




---

### `GenerateRequest` (`class`)

```python
class GenerateRequest(BaseModel)
```

- **Visibilité** : `public`

- **Source** : `backend/schemas.py#L50-L56`

Payload to trigger an asynchronous documentation generation job.


> Signature : `class GenerateRequest(BaseModel)`





#### `GenerateRequest.mode` (`property`)

```python
mode: Literal['full', 'incremental'] = 'full'
```

- **Retour** : `Literal['full', 'incremental']`
Membre `GenerateRequest.mode`.



#### `GenerateRequest.provider` (`property`)

```python
provider: ProviderLiteral | None = None
```

- **Retour** : `ProviderLiteral | None`
Membre `GenerateRequest.provider`.



#### `GenerateRequest.model` (`property`)

```python
model: str | None = None
```

- **Retour** : `str | None`
Membre `GenerateRequest.model`.



#### `GenerateRequest.lang` (`property`)

```python
lang: Literal['fr', 'en'] | None = None
```

- **Retour** : `Literal['fr', 'en'] | None`
Membre `GenerateRequest.lang`.




---

### `JobOut` (`class`)

```python
class JobOut(BaseModel)
```

- **Visibilité** : `public`

- **Source** : `backend/schemas.py#L59-L79`

Asynchronous generation job status and metrics.


> Signature : `class JobOut(BaseModel)`





#### `JobOut.id` (`property`)

```python
id: str
```

- **Retour** : `str`
Membre `JobOut.id`.



#### `JobOut.project_id` (`property`)

```python
project_id: str
```

- **Retour** : `str`
Membre `JobOut.project_id`.



#### `JobOut.mode` (`property`)

```python
mode: str
```

- **Retour** : `str`
Membre `JobOut.mode`.



#### `JobOut.status` (`property`)

```python
status: str
```

- **Retour** : `str`
Membre `JobOut.status`.



#### `JobOut.provider` (`property`)

```python
provider: str
```

- **Retour** : `str`
Membre `JobOut.provider`.



#### `JobOut.model` (`property`)

```python
model: str | None
```

- **Retour** : `str | None`
Membre `JobOut.model`.



#### `JobOut.progress` (`property`)

```python
progress: int
```

- **Retour** : `int`
Membre `JobOut.progress`.



#### `JobOut.current_step` (`property`)

```python
current_step: str
```

- **Retour** : `str`
Membre `JobOut.current_step`.



#### `JobOut.modules_processed` (`property`)

```python
modules_processed: int
```

- **Retour** : `int`
Membre `JobOut.modules_processed`.



#### `JobOut.cache_hits` (`property`)

```python
cache_hits: int
```

- **Retour** : `int`
Membre `JobOut.cache_hits`.



#### `JobOut.llm_calls` (`property`)

```python
llm_calls: int
```

- **Retour** : `int`
Membre `JobOut.llm_calls`.



#### `JobOut.tokens_used` (`property`)

```python
tokens_used: int
```

- **Retour** : `int`
Membre `JobOut.tokens_used`.



#### `JobOut.estimated_cost_usd` (`property`)

```python
estimated_cost_usd: float
```

- **Retour** : `float`
Membre `JobOut.estimated_cost_usd`.



#### `JobOut.error_message` (`property`)

```python
error_message: str | None
```

- **Retour** : `str | None`
Membre `JobOut.error_message`.



#### `JobOut.started_at` (`property`)

```python
started_at: datetime
```

- **Retour** : `datetime`
Membre `JobOut.started_at`.



#### `JobOut.finished_at` (`property`)

```python
finished_at: datetime | None
```

- **Retour** : `datetime | None`
Membre `JobOut.finished_at`.




---

### `DocumentSummaryOut` (`class`)

```python
class DocumentSummaryOut(BaseModel)
```

- **Visibilité** : `public`

- **Source** : `backend/schemas.py#L82-L93`

Latest version metadata for a documentation file.


> Signature : `class DocumentSummaryOut(BaseModel)`





#### `DocumentSummaryOut.id` (`property`)

```python
id: str
```

- **Retour** : `str`
Membre `DocumentSummaryOut.id`.



#### `DocumentSummaryOut.project_id` (`property`)

```python
project_id: str
```

- **Retour** : `str`
Membre `DocumentSummaryOut.project_id`.



#### `DocumentSummaryOut.path` (`property`)

```python
path: str
```

- **Retour** : `str`
Membre `DocumentSummaryOut.path`.



#### `DocumentSummaryOut.doc_type` (`property`)

```python
doc_type: str
```

- **Retour** : `str`
Membre `DocumentSummaryOut.doc_type`.



#### `DocumentSummaryOut.version` (`property`)

```python
version: int
```

- **Retour** : `int`
Membre `DocumentSummaryOut.version`.



#### `DocumentSummaryOut.sha256` (`property`)

```python
sha256: str
```

- **Retour** : `str`
Membre `DocumentSummaryOut.sha256`.



#### `DocumentSummaryOut.created_at` (`property`)

```python
created_at: datetime
```

- **Retour** : `datetime`
Membre `DocumentSummaryOut.created_at`.




---

### `DocumentOut` (`class`)

```python
class DocumentOut(DocumentSummaryOut)
```

- **Visibilité** : `public`

- **Source** : `backend/schemas.py#L96-L100`

Full document content with version history metadata.


> Signature : `class DocumentOut(DocumentSummaryOut)`





#### `DocumentOut.content` (`property`)

```python
content: str
```

- **Retour** : `str`
Membre `DocumentOut.content`.



#### `DocumentOut.versions` (`property`)

```python
versions: list[DocumentSummaryOut] = Field(default_factory=list)
```

- **Retour** : `list[DocumentSummaryOut]`
Membre `DocumentOut.versions`.




---

### `DocumentUpdate` (`class`)

```python
class DocumentUpdate(BaseModel)
```

- **Visibilité** : `public`

- **Source** : `backend/schemas.py#L103-L107`

Manual edit payload creating a new document version.


> Signature : `class DocumentUpdate(BaseModel)`





#### `DocumentUpdate.content` (`property`)

```python
content: str
```

- **Retour** : `str`
Membre `DocumentUpdate.content`.



#### `DocumentUpdate.doc_type` (`property`)

```python
doc_type: str = 'markdown'
```

- **Retour** : `str`
Membre `DocumentUpdate.doc_type`.




---

### `DriftIssueOut` (`class`)

```python
class DriftIssueOut(BaseModel)
```

- **Visibilité** : `public`

- **Source** : `backend/schemas.py#L110-L124`

Persisted code-to-documentation drift issue.


> Signature : `class DriftIssueOut(BaseModel)`





#### `DriftIssueOut.id` (`property`)

```python
id: str
```

- **Retour** : `str`
Membre `DriftIssueOut.id`.



#### `DriftIssueOut.project_id` (`property`)

```python
project_id: str
```

- **Retour** : `str`
Membre `DriftIssueOut.project_id`.



#### `DriftIssueOut.run_id` (`property`)

```python
run_id: str | None
```

- **Retour** : `str | None`
Membre `DriftIssueOut.run_id`.



#### `DriftIssueOut.severity` (`property`)

```python
severity: str
```

- **Retour** : `str`
Membre `DriftIssueOut.severity`.



#### `DriftIssueOut.category` (`property`)

```python
category: str
```

- **Retour** : `str`
Membre `DriftIssueOut.category`.



#### `DriftIssueOut.target` (`property`)

```python
target: str
```

- **Retour** : `str`
Membre `DriftIssueOut.target`.



#### `DriftIssueOut.doc_file` (`property`)

```python
doc_file: str | None
```

- **Retour** : `str | None`
Membre `DriftIssueOut.doc_file`.



#### `DriftIssueOut.message` (`property`)

```python
message: str
```

- **Retour** : `str`
Membre `DriftIssueOut.message`.



#### `DriftIssueOut.resolved` (`property`)

```python
resolved: bool
```

- **Retour** : `bool`
Membre `DriftIssueOut.resolved`.



#### `DriftIssueOut.created_at` (`property`)

```python
created_at: datetime
```

- **Retour** : `datetime`
Membre `DriftIssueOut.created_at`.




---

### `DriftCheckResponse` (`class`)

```python
class DriftCheckResponse(BaseModel)
```

- **Visibilité** : `public`

- **Source** : `backend/schemas.py#L127-L134`

Summary returned after running `docagent` drift check.


> Signature : `class DriftCheckResponse(BaseModel)`





#### `DriftCheckResponse.project_id` (`property`)

```python
project_id: str
```

- **Retour** : `str`
Membre `DriftCheckResponse.project_id`.



#### `DriftCheckResponse.error_count` (`property`)

```python
error_count: int
```

- **Retour** : `int`
Membre `DriftCheckResponse.error_count`.



#### `DriftCheckResponse.warning_count` (`property`)

```python
warning_count: int
```

- **Retour** : `int`
Membre `DriftCheckResponse.warning_count`.



#### `DriftCheckResponse.info_count` (`property`)

```python
info_count: int
```

- **Retour** : `int`
Membre `DriftCheckResponse.info_count`.



#### `DriftCheckResponse.issues` (`property`)

```python
issues: list[DriftIssueOut]
```

- **Retour** : `list[DriftIssueOut]`
Membre `DriftCheckResponse.issues`.




---

### `EstimateRequest` (`class`)

```python
class EstimateRequest(BaseModel)
```

- **Visibilité** : `public`

- **Source** : `backend/schemas.py#L137-L143`

Request payload for pre-flight token and cost estimation.


> Signature : `class EstimateRequest(BaseModel)`





#### `EstimateRequest.project_id` (`property`)

```python
project_id: str | None = None
```

- **Retour** : `str | None`
Membre `EstimateRequest.project_id`.



#### `EstimateRequest.root_path` (`property`)

```python
root_path: str | None = None
```

- **Retour** : `str | None`
Membre `EstimateRequest.root_path`.



#### `EstimateRequest.provider` (`property`)

```python
provider: ProviderLiteral = 'gemini'
```

- **Retour** : `ProviderLiteral`
Membre `EstimateRequest.provider`.



#### `EstimateRequest.model` (`property`)

```python
model: str | None = None
```

- **Retour** : `str | None`
Membre `EstimateRequest.model`.




---

### `EstimateOut` (`class`)

```python
class EstimateOut(BaseModel)
```

- **Visibilité** : `public`

- **Source** : `backend/schemas.py#L146-L155`

Estimated token and USD cost breakdown.


> Signature : `class EstimateOut(BaseModel)`





#### `EstimateOut.provider` (`property`)

```python
provider: str
```

- **Retour** : `str`
Membre `EstimateOut.provider`.



#### `EstimateOut.model` (`property`)

```python
model: str
```

- **Retour** : `str`
Membre `EstimateOut.model`.



#### `EstimateOut.modules_count` (`property`)

```python
modules_count: int
```

- **Retour** : `int`
Membre `EstimateOut.modules_count`.



#### `EstimateOut.batches` (`property`)

```python
batches: int
```

- **Retour** : `int`
Membre `EstimateOut.batches`.



#### `EstimateOut.estimated_input_tokens` (`property`)

```python
estimated_input_tokens: int
```

- **Retour** : `int`
Membre `EstimateOut.estimated_input_tokens`.



#### `EstimateOut.estimated_output_tokens` (`property`)

```python
estimated_output_tokens: int
```

- **Retour** : `int`
Membre `EstimateOut.estimated_output_tokens`.



#### `EstimateOut.estimated_cost_usd` (`property`)

```python
estimated_cost_usd: float
```

- **Retour** : `float`
Membre `EstimateOut.estimated_cost_usd`.




---

### `EvalRunRequest` (`class`)

```python
class EvalRunRequest(BaseModel)
```

- **Visibilité** : `public`

- **Source** : `backend/schemas.py#L158-L165`

Payload to run evaluation on the benchmark datasets.


> Signature : `class EvalRunRequest(BaseModel)`





#### `EvalRunRequest.datasets_dir` (`property`)

```python
datasets_dir: str = 'datasets'
```

- **Retour** : `str`
Membre `EvalRunRequest.datasets_dir`.



#### `EvalRunRequest.provider` (`property`)

```python
provider: ProviderLiteral = 'mock'
```

- **Retour** : `ProviderLiteral`
Membre `EvalRunRequest.provider`.



#### `EvalRunRequest.model` (`property`)

```python
model: str | None = None
```

- **Retour** : `str | None`
Membre `EvalRunRequest.model`.



#### `EvalRunRequest.lang` (`property`)

```python
lang: Literal['fr', 'en'] = 'en'
```

- **Retour** : `Literal['fr', 'en']`
Membre `EvalRunRequest.lang`.



#### `EvalRunRequest.project_id` (`property`)

```python
project_id: str | None = None
```

- **Retour** : `str | None`
Membre `EvalRunRequest.project_id`.




---

### `EvalResultOut` (`class`)

```python
class EvalResultOut(BaseModel)
```

- **Visibilité** : `public`

- **Source** : `backend/schemas.py#L168-L184`

Evaluation scores persisted in `eval_results`.


> Signature : `class EvalResultOut(BaseModel)`





#### `EvalResultOut.id` (`property`)

```python
id: str
```

- **Retour** : `str`
Membre `EvalResultOut.id`.



#### `EvalResultOut.project_id` (`property`)

```python
project_id: str | None
```

- **Retour** : `str | None`
Membre `EvalResultOut.project_id`.



#### `EvalResultOut.dataset_name` (`property`)

```python
dataset_name: str
```

- **Retour** : `str`
Membre `EvalResultOut.dataset_name`.



#### `EvalResultOut.provider` (`property`)

```python
provider: str
```

- **Retour** : `str`
Membre `EvalResultOut.provider`.



#### `EvalResultOut.model` (`property`)

```python
model: str
```

- **Retour** : `str`
Membre `EvalResultOut.model`.



#### `EvalResultOut.endpoint_precision` (`property`)

```python
endpoint_precision: float
```

- **Retour** : `float`
Membre `EvalResultOut.endpoint_precision`.



#### `EvalResultOut.endpoint_recall` (`property`)

```python
endpoint_recall: float
```

- **Retour** : `float`
Membre `EvalResultOut.endpoint_recall`.



#### `EvalResultOut.endpoint_f1` (`property`)

```python
endpoint_f1: float
```

- **Retour** : `float`
Membre `EvalResultOut.endpoint_f1`.



#### `EvalResultOut.drift_detection_accuracy` (`property`)

```python
drift_detection_accuracy: float
```

- **Retour** : `float`
Membre `EvalResultOut.drift_detection_accuracy`.



#### `EvalResultOut.rouge_l` (`property`)

```python
rouge_l: float
```

- **Retour** : `float`
Membre `EvalResultOut.rouge_l`.



#### `EvalResultOut.details_json` (`property`)

```python
details_json: str
```

- **Retour** : `str`
Membre `EvalResultOut.details_json`.



#### `EvalResultOut.created_at` (`property`)

```python
created_at: datetime
```

- **Retour** : `datetime`
Membre `EvalResultOut.created_at`.




---

### `ProviderInfoOut` (`class`)

```python
class ProviderInfoOut(BaseModel)
```

- **Visibilité** : `public`

- **Source** : `backend/schemas.py#L187-L193`

LLM provider availability metadata (never exposing secret API keys).


> Signature : `class ProviderInfoOut(BaseModel)`





#### `ProviderInfoOut.name` (`property`)

```python
name: str
```

- **Retour** : `str`
Membre `ProviderInfoOut.name`.



#### `ProviderInfoOut.default_model` (`property`)

```python
default_model: str
```

- **Retour** : `str`
Membre `ProviderInfoOut.default_model`.



#### `ProviderInfoOut.env_var` (`property`)

```python
env_var: str | None
```

- **Retour** : `str | None`
Membre `ProviderInfoOut.env_var`.



#### `ProviderInfoOut.configured` (`property`)

```python
configured: bool
```

- **Retour** : `bool`
Membre `ProviderInfoOut.configured`.




---

### `DashboardStatsOut` (`class`)

```python
class DashboardStatsOut(BaseModel)
```

- **Visibilité** : `public`

- **Source** : `backend/schemas.py#L196-L205`

Aggregate platform statistics for Dashboard UI.


> Signature : `class DashboardStatsOut(BaseModel)`





#### `DashboardStatsOut.projects_count` (`property`)

```python
projects_count: int
```

- **Retour** : `int`
Membre `DashboardStatsOut.projects_count`.



#### `DashboardStatsOut.runs_count` (`property`)

```python
runs_count: int
```

- **Retour** : `int`
Membre `DashboardStatsOut.runs_count`.



#### `DashboardStatsOut.documents_count` (`property`)

```python
documents_count: int
```

- **Retour** : `int`
Membre `DashboardStatsOut.documents_count`.



#### `DashboardStatsOut.open_drift_errors` (`property`)

```python
open_drift_errors: int
```

- **Retour** : `int`
Membre `DashboardStatsOut.open_drift_errors`.



#### `DashboardStatsOut.health_score` (`property`)

```python
health_score: int = 100
```

- **Retour** : `int`
Membre `DashboardStatsOut.health_score`.



#### `DashboardStatsOut.latest_eval` (`property`)

```python
latest_eval: EvalResultOut | None = None
```

- **Retour** : `EvalResultOut | None`
Membre `DashboardStatsOut.latest_eval`.



#### `DashboardStatsOut.recent_runs` (`property`)

```python
recent_runs: list[JobOut] = Field(default_factory=list)
```

- **Retour** : `list[JobOut]`
Membre `DashboardStatsOut.recent_runs`.




---

### `AskRequest` (`class`)

```python
class AskRequest(BaseModel)
```

- **Visibilité** : `public`

- **Source** : `backend/schemas.py#L208-L214`

Developer question directed to the grounded LLM code assistant.


> Signature : `class AskRequest(BaseModel)`





#### `AskRequest.question` (`property`)

```python
question: str = Field(min_length=2, max_length=2000)
```

- **Retour** : `str`
Membre `AskRequest.question`.



#### `AskRequest.provider` (`property`)

```python
provider: ProviderLiteral | None = None
```

- **Retour** : `ProviderLiteral | None`
Membre `AskRequest.provider`.



#### `AskRequest.model` (`property`)

```python
model: str | None = None
```

- **Retour** : `str | None`
Membre `AskRequest.model`.



#### `AskRequest.lang` (`property`)

```python
lang: Literal['fr', 'en'] | None = None
```

- **Retour** : `Literal['fr', 'en'] | None`
Membre `AskRequest.lang`.




---

### `TrainingStartRequest` (`class`)

```python
class TrainingStartRequest(BaseModel)
```

- **Visibilité** : `public`

- **Source** : `backend/schemas.py#L217-L223`

Payload to launch a background LoRA fine-tuning run.


> Signature : `class TrainingStartRequest(BaseModel)`





#### `TrainingStartRequest.max_train_samples` (`property`)

```python
max_train_samples: int = Field(default=128, ge=8, le=50000)
```

- **Retour** : `int`
Membre `TrainingStartRequest.max_train_samples`.



#### `TrainingStartRequest.max_eval_samples` (`property`)

```python
max_eval_samples: int = Field(default=40, ge=8, le=5000)
```

- **Retour** : `int`
Membre `TrainingStartRequest.max_eval_samples`.



#### `TrainingStartRequest.epochs` (`property`)

```python
epochs: int = Field(default=1, ge=1, le=5)
```

- **Retour** : `int`
Membre `TrainingStartRequest.epochs`.



#### `TrainingStartRequest.promote` (`property`)

```python
promote: bool = True
```

- **Retour** : `bool`
Membre `TrainingStartRequest.promote`.




---

### `Seq2SeqTrainRequest` (`class`)

```python
class Seq2SeqTrainRequest(BaseModel)
```

- **Visibilité** : `public`

- **Source** : `backend/schemas.py#L226-L231`

Payload to train the custom from-scratch Seq2Seq Transformer.


> Signature : `class Seq2SeqTrainRequest(BaseModel)`





#### `Seq2SeqTrainRequest.max_train_samples` (`property`)

```python
max_train_samples: int = Field(default=4096, ge=100, le=200000)
```

- **Retour** : `int`
Membre `Seq2SeqTrainRequest.max_train_samples`.



#### `Seq2SeqTrainRequest.max_val_samples` (`property`)

```python
max_val_samples: int = Field(default=512, ge=32, le=20000)
```

- **Retour** : `int`
Membre `Seq2SeqTrainRequest.max_val_samples`.



#### `Seq2SeqTrainRequest.epochs` (`property`)

```python
epochs: int = Field(default=6, ge=1, le=30)
```

- **Retour** : `int`
Membre `Seq2SeqTrainRequest.epochs`.




---

### `AskResponse` (`class`)

```python
class AskResponse(BaseModel)
```

- **Visibilité** : `public`

- **Source** : `backend/schemas.py#L234-L243`

Grounded LLM answer citing exact IR modules and symbols.


> Signature : `class AskResponse(BaseModel)`





#### `AskResponse.answer` (`property`)

```python
answer: str
```

- **Retour** : `str`
Membre `AskResponse.answer`.



#### `AskResponse.cited_modules` (`property`)

```python
cited_modules: list[str]
```

- **Retour** : `list[str]`
Membre `AskResponse.cited_modules`.



#### `AskResponse.cited_symbols` (`property`)

```python
cited_symbols: list[str]
```

- **Retour** : `list[str]`
Membre `AskResponse.cited_symbols`.



#### `AskResponse.confidence` (`property`)

```python
confidence: str
```

- **Retour** : `str`
Membre `AskResponse.confidence`.



#### `AskResponse.provider` (`property`)

```python
provider: str
```

- **Retour** : `str`
Membre `AskResponse.provider`.



#### `AskResponse.model` (`property`)

```python
model: str
```

- **Retour** : `str`
Membre `AskResponse.model`.



#### `AskResponse.tokens` (`property`)

```python
tokens: int
```

- **Retour** : `int`
Membre `AskResponse.tokens`.




---

### `ProjectHealthOut` (`class`)

```python
class ProjectHealthOut(BaseModel)
```

- **Visibilité** : `public`

- **Source** : `backend/schemas.py#L246-L255`

Documentation health score breakdown for a single project.


> Signature : `class ProjectHealthOut(BaseModel)`





#### `ProjectHealthOut.project_id` (`property`)

```python
project_id: str
```

- **Retour** : `str`
Membre `ProjectHealthOut.project_id`.



#### `ProjectHealthOut.score` (`property`)

```python
score: int
```

- **Retour** : `int`
Membre `ProjectHealthOut.score`.



#### `ProjectHealthOut.documents_count` (`property`)

```python
documents_count: int
```

- **Retour** : `int`
Membre `ProjectHealthOut.documents_count`.



#### `ProjectHealthOut.error_count` (`property`)

```python
error_count: int
```

- **Retour** : `int`
Membre `ProjectHealthOut.error_count`.



#### `ProjectHealthOut.warning_count` (`property`)

```python
warning_count: int
```

- **Retour** : `int`
Membre `ProjectHealthOut.warning_count`.



#### `ProjectHealthOut.has_openapi` (`property`)

```python
has_openapi: bool
```

- **Retour** : `bool`
Membre `ProjectHealthOut.has_openapi`.



#### `ProjectHealthOut.has_architecture` (`property`)

```python
has_architecture: bool
```

- **Retour** : `bool`
Membre `ProjectHealthOut.has_architecture`.




---

### `ProjectHealthCheckPayload` (`class`)

```python
class ProjectHealthCheckPayload(BaseModel)
```

- **Visibilité** : `public`

- **Source** : `backend/schemas.py#L258-L261`

Optional extra metadata for OpenAPI preview responses.


> Signature : `class ProjectHealthCheckPayload(BaseModel)`





#### `ProjectHealthCheckPayload.spec` (`property`)

```python
spec: dict[str, Any]
```

- **Retour** : `dict[str, Any]`
Membre `ProjectHealthCheckPayload.spec`.




---

