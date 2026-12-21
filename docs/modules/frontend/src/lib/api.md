# frontend.src.lib.api

> **Chemin** : `frontend/src/lib/api.ts` · **Langage** : `typescript` · **Couche** : `api` · **LOC** : 246

## Aperçu

Module `frontend/src/lib/api.ts` (typescript) appartenant à la couche `api`. Expose 14 symbole(s) analysé(s) statiquement.


**Concepts clés** : layer:api · language:typescript





## Schémas & Modèles


### `AskResponse` (`ts_interface`)




| Champ | Type | Requis | Défaut |
|---|---|---|---|
| `answer` | `string` | ✅ | `—` |
| `cited_modules` | `string[]` | ✅ | `—` |
| `cited_symbols` | `string[]` | ✅ | `—` |
| `confidence` | `string` | ✅ | `—` |
| `provider` | `string` | ✅ | `—` |
| `model` | `string` | ✅ | `—` |
| `tokens` | `number` | ✅ | `—` |



### `DashboardStats` (`ts_interface`)




| Champ | Type | Requis | Défaut |
|---|---|---|---|
| `projects_count` | `number` | ✅ | `—` |
| `runs_count` | `number` | ✅ | `—` |
| `documents_count` | `number` | ✅ | `—` |
| `open_drift_errors` | `number` | ✅ | `—` |
| `health_score` | `number` | ✅ | `—` |
| `latest_eval` | `EvalResult | null` | ✅ | `—` |
| `recent_runs` | `Job[]` | ✅ | `—` |



### `DocumentDetail` (`ts_interface`)




| Champ | Type | Requis | Défaut |
|---|---|---|---|
| `content` | `string` | ✅ | `—` |
| `versions` | `DocumentSummary[]` | ✅ | `—` |



### `DocumentSummary` (`ts_interface`)




| Champ | Type | Requis | Défaut |
|---|---|---|---|
| `id` | `string` | ✅ | `—` |
| `project_id` | `string` | ✅ | `—` |
| `path` | `string` | ✅ | `—` |
| `doc_type` | `string` | ✅ | `—` |
| `version` | `number` | ✅ | `—` |
| `sha256` | `string` | ✅ | `—` |
| `created_at` | `string` | ✅ | `—` |



### `DriftIssue` (`ts_interface`)




| Champ | Type | Requis | Défaut |
|---|---|---|---|
| `id` | `string` | ✅ | `—` |
| `project_id` | `string` | ✅ | `—` |
| `run_id` | `string | null` | ✅ | `—` |
| `severity` | `"error" | "warning" | "info"` | ✅ | `—` |
| `category` | `string` | ✅ | `—` |
| `target` | `string` | ✅ | `—` |
| `doc_file` | `string | null` | ✅ | `—` |
| `message` | `string` | ✅ | `—` |
| `resolved` | `boolean` | ✅ | `—` |
| `created_at` | `string` | ✅ | `—` |



### `EstimateOut` (`ts_interface`)




| Champ | Type | Requis | Défaut |
|---|---|---|---|
| `provider` | `string` | ✅ | `—` |
| `model` | `string` | ✅ | `—` |
| `modules_count` | `number` | ✅ | `—` |
| `batches` | `number` | ✅ | `—` |
| `estimated_input_tokens` | `number` | ✅ | `—` |
| `estimated_output_tokens` | `number` | ✅ | `—` |
| `estimated_cost_usd` | `number` | ✅ | `—` |



### `EvalResult` (`ts_interface`)




| Champ | Type | Requis | Défaut |
|---|---|---|---|
| `id` | `string` | ✅ | `—` |
| `project_id` | `string | null` | ✅ | `—` |
| `dataset_name` | `string` | ✅ | `—` |
| `provider` | `string` | ✅ | `—` |
| `model` | `string` | ✅ | `—` |
| `endpoint_precision` | `number` | ✅ | `—` |
| `endpoint_recall` | `number` | ✅ | `—` |
| `endpoint_f1` | `number` | ✅ | `—` |
| `drift_detection_accuracy` | `number` | ✅ | `—` |
| `rouge_l` | `number` | ✅ | `—` |
| `details_json` | `string` | ✅ | `—` |
| `created_at` | `string` | ✅ | `—` |



### `Job` (`ts_interface`)




| Champ | Type | Requis | Défaut |
|---|---|---|---|
| `id` | `string` | ✅ | `—` |
| `project_id` | `string` | ✅ | `—` |
| `mode` | `string` | ✅ | `—` |
| `status` | `string` | ✅ | `—` |
| `provider` | `string` | ✅ | `—` |
| `model` | `string | null` | ✅ | `—` |
| `progress` | `number` | ✅ | `—` |
| `current_step` | `string` | ✅ | `—` |
| `modules_processed` | `number` | ✅ | `—` |
| `cache_hits` | `number` | ✅ | `—` |
| `llm_calls` | `number` | ✅ | `—` |
| `tokens_used` | `number` | ✅ | `—` |
| `estimated_cost_usd` | `number` | ✅ | `—` |
| `error_message` | `string | null` | ✅ | `—` |
| `started_at` | `string` | ✅ | `—` |
| `finished_at` | `string | null` | ✅ | `—` |



### `Project` (`ts_interface`)




| Champ | Type | Requis | Défaut |
|---|---|---|---|
| `id` | `string` | ✅ | `—` |
| `name` | `string` | ✅ | `—` |
| `root_path` | `string` | ✅ | `—` |
| `description` | `string` | ✅ | `—` |
| `language` | `"fr" | "en"` | ✅ | `—` |
| `provider` | `"gemini" | "openai" | "anthropic" | "ollama" | "seq2seq" | "finetuned" | "mock"` | ✅ | `—` |
| `model` | `string | null` | ✅ | `—` |
| `created_at` | `string` | ✅ | `—` |
| `updated_at` | `string` | ✅ | `—` |



### `ProjectHealth` (`ts_interface`)




| Champ | Type | Requis | Défaut |
|---|---|---|---|
| `project_id` | `string` | ✅ | `—` |
| `score` | `number` | ✅ | `—` |
| `documents_count` | `number` | ✅ | `—` |
| `error_count` | `number` | ✅ | `—` |
| `warning_count` | `number` | ✅ | `—` |
| `has_openapi` | `boolean` | ✅ | `—` |
| `has_architecture` | `boolean` | ✅ | `—` |



### `ProviderInfo` (`ts_interface`)




| Champ | Type | Requis | Défaut |
|---|---|---|---|
| `name` | `string` | ✅ | `—` |
| `default_model` | `string` | ✅ | `—` |
| `env_var` | `string | null` | ✅ | `—` |
| `configured` | `boolean` | ✅ | `—` |



### `TrainingOverview` (`ts_interface`)




| Champ | Type | Requis | Défaut |
|---|---|---|---|
| `running` | `boolean` | ✅ | `—` |
| `adapter_available` | `boolean` | ✅ | `—` |
| `model_card` | `Record<string, unknown> | null` | ✅ | `—` |
| `dataset_stats` | `Record<string, unknown> | null` | ✅ | `—` |
| `status` | `Record<string, unknown> | null` | ✅ | `—` |
| `training_summary` | `Record<string, unknown> | null` | ✅ | `—` |
| `lora_evaluation` | `Record<string, unknown> | null` | ✅ | `—` |
| `seq2seq_available` | `boolean` | ❌ | `—` |
| `seq2seq_model_card` | `Record<string, unknown> | null` | ❌ | `—` |
| `seq2seq_status` | `Record<string, unknown> | null` | ❌ | `—` |
| `seq2seq_training_summary` | `Record<string, unknown> | null` | ❌ | `—` |
| `seq2seq_evaluation` | `Record<string, unknown> | null` | ❌ | `—` |





## Symboles



### `Project` (`interface`)

```typescript
interface Project
```

- **Visibilité** : `public`

- **Source** : `frontend/src/lib/api.ts#L1-L11`

Symbole `Project` (interface).


> Signature : `interface Project`






---

### `Job` (`interface`)

```typescript
interface Job
```

- **Visibilité** : `public`

- **Source** : `frontend/src/lib/api.ts#L13-L30`

Symbole `Job` (interface).


> Signature : `interface Job`






---

### `DocumentSummary` (`interface`)

```typescript
interface DocumentSummary
```

- **Visibilité** : `public`

- **Source** : `frontend/src/lib/api.ts#L32-L40`

Symbole `DocumentSummary` (interface).


> Signature : `interface DocumentSummary`






---

### `DocumentDetail` (`interface`)

```typescript
interface DocumentDetail
```

- **Visibilité** : `public`

- **Source** : `frontend/src/lib/api.ts#L42-L45`

Symbole `DocumentDetail` (interface).


> Signature : `interface DocumentDetail`






---

### `DriftIssue` (`interface`)

```typescript
interface DriftIssue
```

- **Visibilité** : `public`

- **Source** : `frontend/src/lib/api.ts#L47-L58`

Symbole `DriftIssue` (interface).


> Signature : `interface DriftIssue`






---

### `EvalResult` (`interface`)

```typescript
interface EvalResult
```

- **Visibilité** : `public`

- **Source** : `frontend/src/lib/api.ts#L60-L73`

Symbole `EvalResult` (interface).


> Signature : `interface EvalResult`






---

### `ProviderInfo` (`interface`)

```typescript
interface ProviderInfo
```

- **Visibilité** : `public`

- **Source** : `frontend/src/lib/api.ts#L75-L80`

Symbole `ProviderInfo` (interface).


> Signature : `interface ProviderInfo`






---

### `EstimateOut` (`interface`)

```typescript
interface EstimateOut
```

- **Visibilité** : `public`

- **Source** : `frontend/src/lib/api.ts#L82-L90`

Symbole `EstimateOut` (interface).


> Signature : `interface EstimateOut`






---

### `DashboardStats` (`interface`)

```typescript
interface DashboardStats
```

- **Visibilité** : `public`

- **Source** : `frontend/src/lib/api.ts#L92-L100`

Symbole `DashboardStats` (interface).


> Signature : `interface DashboardStats`






---

### `ProjectHealth` (`interface`)

```typescript
interface ProjectHealth
```

- **Visibilité** : `public`

- **Source** : `frontend/src/lib/api.ts#L102-L110`

Symbole `ProjectHealth` (interface).


> Signature : `interface ProjectHealth`






---

### `AskResponse` (`interface`)

```typescript
interface AskResponse
```

- **Visibilité** : `public`

- **Source** : `frontend/src/lib/api.ts#L112-L120`

Symbole `AskResponse` (interface).


> Signature : `interface AskResponse`






---

### `TrainingOverview` (`interface`)

```typescript
interface TrainingOverview
```

- **Visibilité** : `public`

- **Source** : `frontend/src/lib/api.ts#L122-L135`

Symbole `TrainingOverview` (interface).


> Signature : `interface TrainingOverview`






---

### `request` (`function`)

```typescript
async function request(path: string, init: RequestInit): Promise<T>
```

- **Visibilité** : `internal`
- **Retour** : `Promise<T>`
- **Source** : `frontend/src/lib/api.ts#L139-L158`

Symbole `request` (function).


> Signature : `async function request(path: string, init: RequestInit): Promise<T>`



| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `path` | `string` | ✅ | `—` | Paramètre `path` (string). |
| `init` | `RequestInit` | ❌ | `—` | Paramètre `init` (RequestInit). |





---

### `openJobWebSocket` (`function`)

```typescript
function openJobWebSocket(jobId: string, onEvent: (data: Partial<Job> & { run_id?: string }) => void, onError: () => void): WebSocket
```

- **Visibilité** : `public`
- **Retour** : `WebSocket`
- **Source** : `frontend/src/lib/api.ts#L223-L246`

Symbole `openJobWebSocket` (function).


> Signature : `function openJobWebSocket(jobId: string, onEvent: (data: Partial<Job> & { run_id?: string }) => void, onError: () => void): WebSocket`



| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `jobId` | `string` | ✅ | `—` | Paramètre `jobId` (string). |
| `onEvent` | `(data: Partial<Job> & { run_id?: string }) => void` | ❌ | `—` | Paramètre `onEvent` ((data: Partial<Job> & { run_id?: string }) => void). |
| `onError` | `() => void` | ❌ | `—` | Paramètre `onError` (() => void). |





---

