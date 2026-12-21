# Documentation API — DocAgent

Spécification générée automatiquement à partir du code source.


## Vue d'ensemble des endpoints

| Méthode | Chemin | Handler | Auth | Résumé |
|---|---|---|---|---|
| `GET` | `/dashboard` | `get_dashboard` | — | Return global platform KPIs and recent runs. |
| `POST` | `/estimate` | `estimate_cost` | — | Estimate token usage and USD cost before running LLM generation. |
| `GET` | `/eval` | `list_evals` | — | List persisted evaluation runs. |
| `POST` | `/eval/run` | `run_eval` | — | Run benchmark evaluation over `datasets/` and store metrics in `eval_results`. |
| `GET` | `/eval/{eval_id}` | `get_eval` | — | Retrieve a single evaluation result by ID. |
| `GET` | `/health` | `health` | — | Healthcheck endpoint. |
| `GET` | `/jobs/{job_id}` | `get_job` | — | Fetch current job status and metrics. |
| `GET` | `/projects` | `list_projects` | — | List all registered projects. |
| `POST` | `/projects` | `create_project` | — | Register a repository path in the DocAgent platform database. |
| `DELETE` | `/projects/{project_id}` | `delete_project` | — | Delete a project and all cascaded runs, documents, and drift issues. |
| `GET` | `/projects/{project_id}` | `get_project` | — | Fetch a single project by ID. |
| `PATCH` | `/projects/{project_id}` | `update_project` | — | Update project configuration (name, language, provider, model). |
| `POST` | `/projects/{project_id}/ask` | `ask_project_assistant` | — | Answer a developer question strictly grounded in the project's IR/SQLite index. |
| `POST` | `/projects/{project_id}/check` | `check_project_drift` | — | Run DocAgent drift detection on disk and persist issues into `drift_issues`. |
| `GET` | `/projects/{project_id}/diff` | `get_project_diff` | — | Compute proposed documentation diffs using `docagent.pipeline.run_diff`. |
| `GET` | `/projects/{project_id}/doc-versions/{doc_id}` | `get_project_doc_version` | — | Fetch a specific historical version of a project document. |
| `GET` | `/projects/{project_id}/docs` | `list_project_docs` | — | List latest versioned documents stored for a project. |
| `GET` | `/projects/{project_id}/docs/{doc_path}` | `get_project_doc` | — | Fetch a document's latest content and version history. |
| `PUT` | `/projects/{project_id}/docs/{doc_path}` | `update_project_doc` | — | Save a manual edit as a new document version in DB and write to disk. |
| `GET` | `/projects/{project_id}/drift` | `get_project_drift` | — | Retrieve persisted drift issues for a project, optionally filtered by severity. |
| `POST` | `/projects/{project_id}/generate` | `start_generate` | — | Enqueue an asynchronous DocAgent documentation generation job. |
| `GET` | `/projects/{project_id}/health` | `get_project_health` | — | Compute a deterministic 0-100 documentation health score for a project. |
| `GET` | `/projects/{project_id}/openapi` | `get_project_openapi` | — | Return parsed OpenAPI 3.1 JSON for the project. |
| `GET` | `/projects/{project_id}/runs` | `list_project_runs` | — | List recent runs for a project. |
| `GET` | `/providers` | `list_providers` | — | List supported LLM providers and whether server-side credentials are present. |
| `POST` | `/training/evaluate` | `start_lora_evaluation` | — | Launch controlled Base vs LoRA Fine-Tuned evaluation in a separate process. |
| `GET` | `/training/overview` | `get_training_overview` | — | Return preprocessed CodeSearchNet dataset stats, LoRA training status, and eval comparison. |
| `POST` | `/training/seq2seq/evaluate` | `start_seq2seq_evaluation` | — | Launch evaluation of the custom from-scratch Seq2Seq Transformer vs random baseline. |
| `POST` | `/training/seq2seq/start` | `start_seq2seq_training` | — | Launch from-scratch Seq2Seq Transformer training in a separate Python process. |
| `POST` | `/training/start` | `start_lora_training` | — | Launch LoRA fine-tuning in a separate Python process if none is active. |


---

## Détails des endpoints


### `GET /dashboard`

- **Framework** : `fastapi`
- **Handler** : `get_dashboard` (`backend/main.py`)


Return global platform KPIs and recent runs.





#### Exemple de requête

```bash
curl -X GET http://localhost:8000/dashboard
```


#### Réponses & exemple

- **HTTP 200** — Successful response (`DashboardStatsOut`)


```json
{
  "projects_count": 1,
  "runs_count": 1,
  "documents_count": 1,
  "open_drift_errors": 1,
  "health_score": 1,
  "latest_eval": {
    "id": "sample_id",
    "project_id": "sample_project_id",
    "dataset_name": "sample_dataset_name",
    "provider": "sample_provider",
    "model": "sample_model",
    "endpoint_precision": 19.99,
    "endpoint_recall": 19.99,
    "endpoint_f1": 19.99,
    "drift_detection_accuracy": 19.99,
    "rouge_l": 19.99,
    "details_json": "sample_details_json",
    "created_at": "2026-01-15T10:00:00Z"
  },
  "recent_runs": []
}
```

---

### `POST /estimate`

- **Framework** : `fastapi`
- **Handler** : `estimate_cost` (`backend/main.py`)


Estimate token usage and USD cost before running LLM generation.





#### Exemple de requête

```bash
curl -X POST http://localhost:8000/estimate
```


#### Réponses & exemple

- **HTTP 201** — Successful response (`EstimateOut`)
- **HTTP 400** — Error response (400)
- **HTTP 404** — Error response (404)


```json
{
  "provider": "sample_provider",
  "model": "sample_model",
  "modules_count": 19.99,
  "batches": 19.99,
  "estimated_input_tokens": 19.99,
  "estimated_output_tokens": 19.99,
  "estimated_cost_usd": 19.99
}
```

---

### `GET /eval`

- **Framework** : `fastapi`
- **Handler** : `list_evals` (`backend/main.py`)


List persisted evaluation runs.





#### Exemple de requête

```bash
curl -X GET http://localhost:8000/eval
```


#### Réponses & exemple

- **HTTP 200** — Successful response (`EvalResultOut`)


```json
[
  {
    "id": "sample_id",
    "project_id": "sample_project_id",
    "dataset_name": "sample_dataset_name",
    "provider": "sample_provider",
    "model": "sample_model",
    "endpoint_precision": 19.99,
    "endpoint_recall": 19.99,
    "endpoint_f1": 19.99,
    "drift_detection_accuracy": 19.99,
    "rouge_l": 19.99,
    "details_json": "sample_details_json",
    "created_at": "2026-01-15T10:00:00Z"
  }
]
```

---

### `POST /eval/run`

- **Framework** : `fastapi`
- **Handler** : `run_eval` (`backend/main.py`)


Run benchmark evaluation over `datasets/` and store metrics in `eval_results`.





#### Exemple de requête

```bash
curl -X POST http://localhost:8000/eval/run
```


#### Réponses & exemple

- **HTTP 201** — Successful response (`EvalResultOut`)
- **HTTP 400** — Error response (400)


```json
{
  "id": "sample_id",
  "project_id": "sample_project_id",
  "dataset_name": "sample_dataset_name",
  "provider": "sample_provider",
  "model": "sample_model",
  "endpoint_precision": 19.99,
  "endpoint_recall": 19.99,
  "endpoint_f1": 19.99,
  "drift_detection_accuracy": 19.99,
  "rouge_l": 19.99,
  "details_json": "sample_details_json",
  "created_at": "2026-01-15T10:00:00Z"
}
```

---

### `GET /eval/{eval_id}`

- **Framework** : `fastapi`
- **Handler** : `get_eval` (`backend/main.py`)


Retrieve a single evaluation result by ID.



#### Paramètres

| Nom | Emplacement | Type | Requis | Description |
|---|---|---|---|---|
| `eval_id` | `path` | `str` | ✅ | — |




#### Exemple de requête

```bash
curl -X GET http://localhost:8000/eval/1
```


#### Réponses & exemple

- **HTTP 200** — Successful response (`EvalResultOut`)
- **HTTP 404** — Error response (404)


```json
{
  "id": "sample_id",
  "project_id": "sample_project_id",
  "dataset_name": "sample_dataset_name",
  "provider": "sample_provider",
  "model": "sample_model",
  "endpoint_precision": 19.99,
  "endpoint_recall": 19.99,
  "endpoint_f1": 19.99,
  "drift_detection_accuracy": 19.99,
  "rouge_l": 19.99,
  "details_json": "sample_details_json",
  "created_at": "2026-01-15T10:00:00Z"
}
```

---

### `GET /health`

- **Framework** : `fastapi`
- **Handler** : `health` (`backend/main.py`)


Healthcheck endpoint.





#### Exemple de requête

```bash
curl -X GET http://localhost:8000/health
```


#### Réponses & exemple

- **HTTP 200** — Successful response (`dict[str, str]`)


```json
{
  "status": "ok"
}
```

---

### `GET /jobs/{job_id}`

- **Framework** : `fastapi`
- **Handler** : `get_job` (`backend/main.py`)


Fetch current job status and metrics.



#### Paramètres

| Nom | Emplacement | Type | Requis | Description |
|---|---|---|---|---|
| `job_id` | `path` | `str` | ✅ | — |




#### Exemple de requête

```bash
curl -X GET http://localhost:8000/jobs/1
```


#### Réponses & exemple

- **HTTP 200** — Successful response (`JobOut`)
- **HTTP 404** — Error response (404)


```json
{
  "id": "sample_id",
  "project_id": "sample_project_id",
  "mode": "sample_mode",
  "status": "sample_status",
  "provider": "sample_provider",
  "model": "sample_model",
  "progress": 1,
  "current_step": "sample_current_step",
  "modules_processed": 1,
  "cache_hits": 1,
  "llm_calls": 1,
  "tokens_used": 1,
  "estimated_cost_usd": 19.99,
  "error_message": "sample_error_message",
  "started_at": "2026-01-15T10:00:00Z",
  "finished_at": "2026-01-15T10:00:00Z"
}
```

---

### `GET /projects`

- **Framework** : `fastapi`
- **Handler** : `list_projects` (`backend/main.py`)


List all registered projects.





#### Exemple de requête

```bash
curl -X GET http://localhost:8000/projects
```


#### Réponses & exemple

- **HTTP 200** — Successful response (`ProjectOut`)


```json
[
  {
    "id": "sample_id",
    "name": "sample_name",
    "root_path": "sample_root_path",
    "description": "sample_description",
    "language": "sample_language",
    "provider": "sample_provider",
    "model": "sample_model",
    "created_at": "2026-01-15T10:00:00Z",
    "updated_at": "2026-01-15T10:00:00Z"
  }
]
```

---

### `POST /projects`

- **Framework** : `fastapi`
- **Handler** : `create_project` (`backend/main.py`)


Register a repository path in the DocAgent platform database.





#### Exemple de requête

```bash
curl -X POST http://localhost:8000/projects \
  -H "Content-Type: application/json" \
  -d '{"name": "sample_name", "root_path": "sample_root_path", "description": "sample_description", "language": "sample_language", "provider": "sample_provider", "model": "sample_model"}'
```

```json
{
  "name": "sample_name",
  "root_path": "sample_root_path",
  "description": "sample_description",
  "language": "sample_language",
  "provider": "sample_provider",
  "model": "sample_model"
}
```


#### Réponses & exemple

- **HTTP 201** — Successful response (`ProjectOut`)
- **HTTP 400** — Error response (400)
- **HTTP 409** — Error response (409)


```json
{
  "id": "sample_id",
  "name": "sample_name",
  "root_path": "sample_root_path",
  "description": "sample_description",
  "language": "sample_language",
  "provider": "sample_provider",
  "model": "sample_model",
  "created_at": "2026-01-15T10:00:00Z",
  "updated_at": "2026-01-15T10:00:00Z"
}
```

---

### `DELETE /projects/{project_id}`

- **Framework** : `fastapi`
- **Handler** : `delete_project` (`backend/main.py`)


Delete a project and all cascaded runs, documents, and drift issues.



#### Paramètres

| Nom | Emplacement | Type | Requis | Description |
|---|---|---|---|---|
| `project_id` | `path` | `str` | ✅ | — |




#### Exemple de requête

```bash
curl -X DELETE http://localhost:8000/projects/1
```


#### Réponses & exemple

- **HTTP 204** — Successful response
- **HTTP 404** — Error response (404)


```json
{
  "status": "ok"
}
```

---

### `GET /projects/{project_id}`

- **Framework** : `fastapi`
- **Handler** : `get_project` (`backend/main.py`)


Fetch a single project by ID.



#### Paramètres

| Nom | Emplacement | Type | Requis | Description |
|---|---|---|---|---|
| `project_id` | `path` | `str` | ✅ | — |




#### Exemple de requête

```bash
curl -X GET http://localhost:8000/projects/1
```


#### Réponses & exemple

- **HTTP 200** — Successful response (`ProjectOut`)
- **HTTP 404** — Error response (404)


```json
{
  "id": "sample_id",
  "name": "sample_name",
  "root_path": "sample_root_path",
  "description": "sample_description",
  "language": "sample_language",
  "provider": "sample_provider",
  "model": "sample_model",
  "created_at": "2026-01-15T10:00:00Z",
  "updated_at": "2026-01-15T10:00:00Z"
}
```

---

### `PATCH /projects/{project_id}`

- **Framework** : `fastapi`
- **Handler** : `update_project` (`backend/main.py`)


Update project configuration (name, language, provider, model).



#### Paramètres

| Nom | Emplacement | Type | Requis | Description |
|---|---|---|---|---|
| `project_id` | `path` | `str` | ✅ | — |




#### Exemple de requête

```bash
curl -X PATCH http://localhost:8000/projects/1 \
  -H "Content-Type: application/json" \
  -d '{"name": "sample_name", "description": "sample_description", "language": "sample_language", "provider": "sample_provider", "model": "sample_model"}'
```

```json
{
  "name": "sample_name",
  "description": "sample_description",
  "language": "sample_language",
  "provider": "sample_provider",
  "model": "sample_model"
}
```


#### Réponses & exemple

- **HTTP 200** — Successful response (`ProjectOut`)
- **HTTP 404** — Error response (404)


```json
{
  "id": "sample_id",
  "name": "sample_name",
  "root_path": "sample_root_path",
  "description": "sample_description",
  "language": "sample_language",
  "provider": "sample_provider",
  "model": "sample_model",
  "created_at": "2026-01-15T10:00:00Z",
  "updated_at": "2026-01-15T10:00:00Z"
}
```

---

### `POST /projects/{project_id}/ask`

- **Framework** : `fastapi`
- **Handler** : `ask_project_assistant` (`backend/main.py`)


Answer a developer question strictly grounded in the project's IR/SQLite index.



#### Paramètres

| Nom | Emplacement | Type | Requis | Description |
|---|---|---|---|---|
| `project_id` | `path` | `str` | ✅ | — |




#### Exemple de requête

```bash
curl -X POST http://localhost:8000/projects/1/ask
```


#### Réponses & exemple

- **HTTP 201** — Successful response (`AskResponse`)
- **HTTP 404** — Error response (404)


```json
{
  "answer": "sample_answer",
  "cited_modules": [],
  "cited_symbols": [],
  "confidence": "sample_confidence",
  "provider": "sample_provider",
  "model": "sample_model",
  "tokens": 19.99
}
```

---

### `POST /projects/{project_id}/check`

- **Framework** : `fastapi`
- **Handler** : `check_project_drift` (`backend/main.py`)


Run DocAgent drift detection on disk and persist issues into `drift_issues`.



#### Paramètres

| Nom | Emplacement | Type | Requis | Description |
|---|---|---|---|---|
| `project_id` | `path` | `str` | ✅ | — |




#### Exemple de requête

```bash
curl -X POST http://localhost:8000/projects/1/check
```


#### Réponses & exemple

- **HTTP 201** — Successful response (`DriftCheckResponse`)
- **HTTP 404** — Error response (404)


```json
{
  "project_id": "sample_project_id",
  "error_count": 1,
  "warning_count": 1,
  "info_count": 1,
  "issues": []
}
```

---

### `GET /projects/{project_id}/diff`

- **Framework** : `fastapi`
- **Handler** : `get_project_diff` (`backend/main.py`)


Compute proposed documentation diffs using `docagent.pipeline.run_diff`.



#### Paramètres

| Nom | Emplacement | Type | Requis | Description |
|---|---|---|---|---|
| `project_id` | `path` | `str` | ✅ | — |




#### Exemple de requête

```bash
curl -X GET http://localhost:8000/projects/1/diff
```


#### Réponses & exemple

- **HTTP 200** — Successful response (`list[dict[str, str]]`)
- **HTTP 404** — Error response (404)


```json
{
  "status": "ok"
}
```

---

### `GET /projects/{project_id}/doc-versions/{doc_id}`

- **Framework** : `fastapi`
- **Handler** : `get_project_doc_version` (`backend/main.py`)


Fetch a specific historical version of a project document.



#### Paramètres

| Nom | Emplacement | Type | Requis | Description |
|---|---|---|---|---|
| `project_id` | `path` | `str` | ✅ | — |
| `doc_id` | `path` | `str` | ✅ | — |




#### Exemple de requête

```bash
curl -X GET http://localhost:8000/projects/1/doc-versions/1
```


#### Réponses & exemple

- **HTTP 200** — Successful response (`DocumentOut`)
- **HTTP 404** — Error response (404)


```json
{
  "content": "sample_content",
  "versions": []
}
```

---

### `GET /projects/{project_id}/docs`

- **Framework** : `fastapi`
- **Handler** : `list_project_docs` (`backend/main.py`)


List latest versioned documents stored for a project.



#### Paramètres

| Nom | Emplacement | Type | Requis | Description |
|---|---|---|---|---|
| `project_id` | `path` | `str` | ✅ | — |




#### Exemple de requête

```bash
curl -X GET http://localhost:8000/projects/1/docs
```


#### Réponses & exemple

- **HTTP 200** — Successful response (`DocumentSummaryOut`)
- **HTTP 404** — Error response (404)


```json
[
  {
    "id": "sample_id",
    "project_id": "sample_project_id",
    "path": "sample_path",
    "doc_type": "sample_doc_type",
    "version": 1,
    "sha256": "sample_sha256",
    "created_at": "2026-01-15T10:00:00Z"
  }
]
```

---

### `GET /projects/{project_id}/docs/{doc_path}`

- **Framework** : `fastapi`
- **Handler** : `get_project_doc` (`backend/main.py`)


Fetch a document's latest content and version history.



#### Paramètres

| Nom | Emplacement | Type | Requis | Description |
|---|---|---|---|---|
| `project_id` | `path` | `str` | ✅ | — |
| `doc_path` | `path` | `str` | ✅ | — |




#### Exemple de requête

```bash
curl -X GET http://localhost:8000/projects/1/docs/1
```


#### Réponses & exemple

- **HTTP 200** — Successful response (`DocumentOut`)
- **HTTP 404** — Error response (404)


```json
{
  "content": "sample_content",
  "versions": []
}
```

---

### `PUT /projects/{project_id}/docs/{doc_path}`

- **Framework** : `fastapi`
- **Handler** : `update_project_doc` (`backend/main.py`)


Save a manual edit as a new document version in DB and write to disk.



#### Paramètres

| Nom | Emplacement | Type | Requis | Description |
|---|---|---|---|---|
| `project_id` | `path` | `str` | ✅ | — |
| `doc_path` | `path` | `str` | ✅ | — |




#### Exemple de requête

```bash
curl -X PUT http://localhost:8000/projects/1/docs/1 \
  -H "Content-Type: application/json" \
  -d '{"content": "sample_content", "doc_type": "sample_doc_type"}'
```

```json
{
  "content": "sample_content",
  "doc_type": "sample_doc_type"
}
```


#### Réponses & exemple

- **HTTP 200** — Successful response (`DocumentOut`)
- **HTTP 400** — Error response (400)
- **HTTP 404** — Error response (404)


```json
{
  "content": "sample_content",
  "versions": []
}
```

---

### `GET /projects/{project_id}/drift`

- **Framework** : `fastapi`
- **Handler** : `get_project_drift` (`backend/main.py`)


Retrieve persisted drift issues for a project, optionally filtered by severity.



#### Paramètres

| Nom | Emplacement | Type | Requis | Description |
|---|---|---|---|---|
| `project_id` | `path` | `str` | ✅ | — |
| `severity` | `query` | `str | None` | ❌ | — |




#### Exemple de requête

```bash
curl -X GET http://localhost:8000/projects/1/drift
```


#### Réponses & exemple

- **HTTP 200** — Successful response (`DriftIssueOut`)
- **HTTP 404** — Error response (404)


```json
[
  {
    "id": "sample_id",
    "project_id": "sample_project_id",
    "run_id": "sample_run_id",
    "severity": "sample_severity",
    "category": "sample_category",
    "target": "sample_target",
    "doc_file": "sample_doc_file",
    "message": "sample_message",
    "resolved": true,
    "created_at": "2026-01-15T10:00:00Z"
  }
]
```

---

### `POST /projects/{project_id}/generate`

- **Framework** : `fastapi`
- **Handler** : `start_generate` (`backend/main.py`)


Enqueue an asynchronous DocAgent documentation generation job.



#### Paramètres

| Nom | Emplacement | Type | Requis | Description |
|---|---|---|---|---|
| `project_id` | `path` | `str` | ✅ | — |




#### Exemple de requête

```bash
curl -X POST http://localhost:8000/projects/1/generate
```


#### Réponses & exemple

- **HTTP 202** — Successful response (`JobOut`)
- **HTTP 404** — Error response (404)


```json
{
  "id": "sample_id",
  "project_id": "sample_project_id",
  "mode": "sample_mode",
  "status": "sample_status",
  "provider": "sample_provider",
  "model": "sample_model",
  "progress": 1,
  "current_step": "sample_current_step",
  "modules_processed": 1,
  "cache_hits": 1,
  "llm_calls": 1,
  "tokens_used": 1,
  "estimated_cost_usd": 19.99,
  "error_message": "sample_error_message",
  "started_at": "2026-01-15T10:00:00Z",
  "finished_at": "2026-01-15T10:00:00Z"
}
```

---

### `GET /projects/{project_id}/health`

- **Framework** : `fastapi`
- **Handler** : `get_project_health` (`backend/main.py`)


Compute a deterministic 0-100 documentation health score for a project.



#### Paramètres

| Nom | Emplacement | Type | Requis | Description |
|---|---|---|---|---|
| `project_id` | `path` | `str` | ✅ | — |




#### Exemple de requête

```bash
curl -X GET http://localhost:8000/projects/1/health
```


#### Réponses & exemple

- **HTTP 200** — Successful response (`ProjectHealthOut`)
- **HTTP 404** — Error response (404)


```json
{
  "project_id": "sample_project_id",
  "score": 1,
  "documents_count": 1,
  "error_count": 1,
  "warning_count": 1,
  "has_openapi": true,
  "has_architecture": true
}
```

---

### `GET /projects/{project_id}/openapi`

- **Framework** : `fastapi`
- **Handler** : `get_project_openapi` (`backend/main.py`)


Return parsed OpenAPI 3.1 JSON for the project.



#### Paramètres

| Nom | Emplacement | Type | Requis | Description |
|---|---|---|---|---|
| `project_id` | `path` | `str` | ✅ | — |




#### Exemple de requête

```bash
curl -X GET http://localhost:8000/projects/1/openapi
```


#### Réponses & exemple

- **HTTP 200** — Successful response (`dict[str, Any]`)
- **HTTP 404** — Error response (404)


```json
{
  "status": "ok"
}
```

---

### `GET /projects/{project_id}/runs`

- **Framework** : `fastapi`
- **Handler** : `list_project_runs` (`backend/main.py`)


List recent runs for a project.



#### Paramètres

| Nom | Emplacement | Type | Requis | Description |
|---|---|---|---|---|
| `project_id` | `path` | `str` | ✅ | — |




#### Exemple de requête

```bash
curl -X GET http://localhost:8000/projects/1/runs
```


#### Réponses & exemple

- **HTTP 200** — Successful response (`JobOut`)
- **HTTP 404** — Error response (404)


```json
[
  {
    "id": "sample_id",
    "project_id": "sample_project_id",
    "mode": "sample_mode",
    "status": "sample_status",
    "provider": "sample_provider",
    "model": "sample_model",
    "progress": 1,
    "current_step": "sample_current_step",
    "modules_processed": 1,
    "cache_hits": 1,
    "llm_calls": 1,
    "tokens_used": 1,
    "estimated_cost_usd": 19.99,
    "error_message": "sample_error_message",
    "started_at": "2026-01-15T10:00:00Z",
    "finished_at": "2026-01-15T10:00:00Z"
  }
]
```

---

### `GET /providers`

- **Framework** : `fastapi`
- **Handler** : `list_providers` (`backend/main.py`)


List supported LLM providers and whether server-side credentials are present.





#### Exemple de requête

```bash
curl -X GET http://localhost:8000/providers
```


#### Réponses & exemple

- **HTTP 200** — Successful response (`ProviderInfoOut`)


```json
[
  {
    "name": "sample_name",
    "default_model": "sample_default_model",
    "env_var": "sample_env_var",
    "configured": true
  }
]
```

---

### `POST /training/evaluate`

- **Framework** : `fastapi`
- **Handler** : `start_lora_evaluation` (`backend/main.py`)


Launch controlled Base vs LoRA Fine-Tuned evaluation in a separate process.



#### Paramètres

| Nom | Emplacement | Type | Requis | Description |
|---|---|---|---|---|
| `max_samples` | `query` | `int` | ❌ | — |




#### Exemple de requête

```bash
curl -X POST http://localhost:8000/training/evaluate
```


#### Réponses & exemple

- **HTTP 202** — Successful response (`dict[str, Any]`)
- **HTTP 409** — Error response (409)


```json
{
  "status": "ok"
}
```

---

### `GET /training/overview`

- **Framework** : `fastapi`
- **Handler** : `get_training_overview` (`backend/main.py`)


Return preprocessed CodeSearchNet dataset stats, LoRA training status, and eval comparison.





#### Exemple de requête

```bash
curl -X GET http://localhost:8000/training/overview
```


#### Réponses & exemple

- **HTTP 200** — Successful response (`dict[str, Any]`)


```json
{
  "status": "ok"
}
```

---

### `POST /training/seq2seq/evaluate`

- **Framework** : `fastapi`
- **Handler** : `start_seq2seq_evaluation` (`backend/main.py`)


Launch evaluation of the custom from-scratch Seq2Seq Transformer vs random baseline.



#### Paramètres

| Nom | Emplacement | Type | Requis | Description |
|---|---|---|---|---|
| `max_samples` | `query` | `int` | ❌ | — |




#### Exemple de requête

```bash
curl -X POST http://localhost:8000/training/seq2seq/evaluate
```


#### Réponses & exemple

- **HTTP 202** — Successful response (`dict[str, Any]`)
- **HTTP 409** — Error response (409)


```json
{
  "status": "ok"
}
```

---

### `POST /training/seq2seq/start`

- **Framework** : `fastapi`
- **Handler** : `start_seq2seq_training` (`backend/main.py`)


Launch from-scratch Seq2Seq Transformer training in a separate Python process.





#### Exemple de requête

```bash
curl -X POST http://localhost:8000/training/seq2seq/start
```


#### Réponses & exemple

- **HTTP 202** — Successful response (`dict[str, Any]`)
- **HTTP 409** — Error response (409)


```json
{
  "status": "ok"
}
```

---

### `POST /training/start`

- **Framework** : `fastapi`
- **Handler** : `start_lora_training` (`backend/main.py`)


Launch LoRA fine-tuning in a separate Python process if none is active.





#### Exemple de requête

```bash
curl -X POST http://localhost:8000/training/start
```


#### Réponses & exemple

- **HTTP 202** — Successful response (`dict[str, Any]`)
- **HTTP 409** — Error response (409)


```json
{
  "status": "ok"
}
```

---

