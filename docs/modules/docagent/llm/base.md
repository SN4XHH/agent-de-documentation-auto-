# docagent.llm.base

> **Chemin** : `docagent/llm/base.py` · **Langage** : `python` · **Couche** : `unknown` · **LOC** : 226

## Aperçu

Abstract LLMProvider interface, rate limiter, structured JSON retry, and cost estimation.


**Concepts clés** : layer:unknown · language:python



## Dépendances

| Cible | Type | Symboles | Portée |
|---|---|---|---|
| `__future__` | `from_import` | annotations | external |
| `abc` | `from_import` | ABC, abstractmethod | external |
| `collections` | `from_import` | deque | external |
| `docagent.ir.models` | `from_import` | ModuleIR, ProjectIR | external |
| `json` | `import` | json | external |
| `pydantic` | `from_import` | BaseModel, ValidationError | external |
| `re` | `import` | re | external |
| `threading` | `import` | threading | external |
| `time` | `import` | time | external |
| `typing` | `from_import` | TypeVar | external |




## Schémas & Modèles


### `CostEstimate` (`pydantic`)


Pre-execution token and cost estimate for LLM documentation generation.



| Champ | Type | Requis | Défaut |
|---|---|---|---|
| `provider` | `str` | ✅ | `—` |
| `model` | `str` | ✅ | `—` |
| `modules_count` | `int` | ✅ | `—` |
| `batches` | `int` | ✅ | `—` |
| `estimated_input_tokens` | `int` | ✅ | `—` |
| `estimated_output_tokens` | `int` | ✅ | `—` |
| `estimated_cost_usd` | `float` | ✅ | `—` |



### `LLMProvider` (`other`)


Abstract base class for DocAgent LLM providers.



| Champ | Type | Requis | Défaut |
|---|---|---|---|
| `provider_name` | `str` | ✅ | `—` |
| `default_model` | `str` | ✅ | `—` |



### `LLMResponse` (`pydantic`)


Metadata and raw content returned by an LLM call.



| Champ | Type | Requis | Défaut |
|---|---|---|---|
| `content` | `str` | ✅ | `—` |
| `input_tokens` | `int` | ❌ | `0` |
| `output_tokens` | `int` | ❌ | `0` |
| `model` | `str` | ✅ | `—` |
| `provider` | `str` | ✅ | `—` |





## Symboles



### `T` (`constant`)

```python
T
```

- **Visibilité** : `public`

- **Source** : `docagent/llm/base.py#L17-L17`

Symbole `T` (constant).


> Signature : `T`






---

### `_JSON_BLOCK_RE` (`constant`)

```python
_JSON_BLOCK_RE
```

- **Visibilité** : `protected`

- **Source** : `docagent/llm/base.py#L19-L19`

Symbole `_JSON_BLOCK_RE` (constant).


> Signature : `_JSON_BLOCK_RE`






---

### `MODEL_PRICING_USD_PER_1M` (`constant`)

```python
MODEL_PRICING_USD_PER_1M: dict[str, tuple[float, float]]
```

- **Visibilité** : `public`
- **Retour** : `dict[str, tuple[float, float]]`
- **Source** : `docagent/llm/base.py#L22-L34`

Symbole `MODEL_PRICING_USD_PER_1M` (constant).


> Signature : `MODEL_PRICING_USD_PER_1M: dict[str, tuple[float, float]]`






---

### `LLMResponse` (`class`)

```python
class LLMResponse(BaseModel)
```

- **Visibilité** : `public`

- **Source** : `docagent/llm/base.py#L37-L44`

Metadata and raw content returned by an LLM call.


> Signature : `class LLMResponse(BaseModel)`





#### `LLMResponse.content` (`property`)

```python
content: str
```

- **Retour** : `str`
Membre `LLMResponse.content`.



#### `LLMResponse.input_tokens` (`property`)

```python
input_tokens: int = 0
```

- **Retour** : `int`
Membre `LLMResponse.input_tokens`.



#### `LLMResponse.output_tokens` (`property`)

```python
output_tokens: int = 0
```

- **Retour** : `int`
Membre `LLMResponse.output_tokens`.



#### `LLMResponse.model` (`property`)

```python
model: str
```

- **Retour** : `str`
Membre `LLMResponse.model`.



#### `LLMResponse.provider` (`property`)

```python
provider: str
```

- **Retour** : `str`
Membre `LLMResponse.provider`.




---

### `CostEstimate` (`class`)

```python
class CostEstimate(BaseModel)
```

- **Visibilité** : `public`

- **Source** : `docagent/llm/base.py#L47-L56`

Pre-execution token and cost estimate for LLM documentation generation.


> Signature : `class CostEstimate(BaseModel)`





#### `CostEstimate.provider` (`property`)

```python
provider: str
```

- **Retour** : `str`
Membre `CostEstimate.provider`.



#### `CostEstimate.model` (`property`)

```python
model: str
```

- **Retour** : `str`
Membre `CostEstimate.model`.



#### `CostEstimate.modules_count` (`property`)

```python
modules_count: int
```

- **Retour** : `int`
Membre `CostEstimate.modules_count`.



#### `CostEstimate.batches` (`property`)

```python
batches: int
```

- **Retour** : `int`
Membre `CostEstimate.batches`.



#### `CostEstimate.estimated_input_tokens` (`property`)

```python
estimated_input_tokens: int
```

- **Retour** : `int`
Membre `CostEstimate.estimated_input_tokens`.



#### `CostEstimate.estimated_output_tokens` (`property`)

```python
estimated_output_tokens: int
```

- **Retour** : `int`
Membre `CostEstimate.estimated_output_tokens`.



#### `CostEstimate.estimated_cost_usd` (`property`)

```python
estimated_cost_usd: float
```

- **Retour** : `float`
Membre `CostEstimate.estimated_cost_usd`.




---

### `StructuredOutputError` (`class`)

```python
class StructuredOutputError(RuntimeError)
```

- **Visibilité** : `public`

- **Source** : `docagent/llm/base.py#L59-L60`

Raised when an LLM fails to return valid Pydantic-conforming JSON after retries.


> Signature : `class StructuredOutputError(RuntimeError)`






---

### `RateLimiter` (`class`)

```python
class RateLimiter
```

- **Visibilité** : `public`

- **Source** : `docagent/llm/base.py#L63-L83`

Thread-safe sliding-window rate limiter (requests per minute).


> Signature : `class RateLimiter`





#### `RateLimiter.__init__` (`method`)

```python
def __init__(requests_per_minute: int = 30) -> None
```

- **Retour** : `None`
Initialize the limiter with a maximum request count per 60-second window.


| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `requests_per_minute` | `int` | ❌ | `30` | Paramètre `requests_per_minute`. |



#### `RateLimiter.acquire` (`method`)

```python
def acquire() -> None
```

- **Retour** : `None`
Block until a request slot is available under the configured RPM.




---

### `estimate_tokens` (`function`)

```python
def estimate_tokens(text: str) -> int
```

- **Visibilité** : `public`
- **Retour** : `int`
- **Source** : `docagent/llm/base.py#L86-L88`

Estimate token count deterministically (~4 characters per token).


> Signature : `def estimate_tokens(text: str) -> int`



| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `text` | `str` | ✅ | `—` | Paramètre `text` (str). |





---

### `extract_json_payload` (`function`)

```python
def extract_json_payload(raw_text: str) -> str
```

- **Visibilité** : `public`
- **Retour** : `str`
- **Source** : `docagent/llm/base.py#L91-L101`

Extract a JSON object string from raw LLM output (stripping Markdown fences if present).


> Signature : `def extract_json_payload(raw_text: str) -> str`



| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `raw_text` | `str` | ✅ | `—` | Paramètre `raw_text` (str). |





---

### `batch_modules_by_tokens` (`function`)

```python
def batch_modules_by_tokens(modules: list[ModuleIR], max_tokens_per_batch: int = 6000) -> list[list[ModuleIR]]
```

- **Visibilité** : `public`
- **Retour** : `list[list[ModuleIR]]`
- **Source** : `docagent/llm/base.py#L104-L125`

Group modules into deterministic batches without exceeding `max_tokens_per_batch`.


> Signature : `def batch_modules_by_tokens(modules: list[ModuleIR], max_tokens_per_batch: int = 6000) -> list[list[ModuleIR]]`



| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `modules` | `list[ModuleIR]` | ✅ | `—` | Paramètre `modules` (list[ModuleIR]). |
| `max_tokens_per_batch` | `int` | ❌ | `6000` | Paramètre `max_tokens_per_batch` (int). |





---

### `estimate_project_cost` (`function`)

```python
def estimate_project_cost(project: ProjectIR, provider: str, model: str, max_tokens_per_batch: int = 6000, modules_to_process: list[ModuleIR] | None = None) -> CostEstimate
```

- **Visibilité** : `public`
- **Retour** : `CostEstimate`
- **Source** : `docagent/llm/base.py#L128-L157`

Compute pre-flight token and USD cost estimate for a ProjectIR.


> Signature : `def estimate_project_cost(project: ProjectIR, provider: str, model: str, max_tokens_per_batch: int = 6000, modules_to_process: list[ModuleIR] | None = None) -> CostEstimate`



| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `project` | `ProjectIR` | ✅ | `—` | Paramètre `project` (ProjectIR). |
| `provider` | `str` | ✅ | `—` | Paramètre `provider` (str). |
| `model` | `str` | ✅ | `—` | Paramètre `model` (str). |
| `max_tokens_per_batch` | `int` | ❌ | `6000` | Paramètre `max_tokens_per_batch` (int). |
| `modules_to_process` | `list[ModuleIR] | None` | ❌ | `None` | Paramètre `modules_to_process` (list[ModuleIR] | None). |





---

### `LLMProvider` (`class`)

```python
class LLMProvider(ABC)
```

- **Visibilité** : `public`

- **Source** : `docagent/llm/base.py#L160-L226`

Abstract base class for DocAgent LLM providers.


> Signature : `class LLMProvider(ABC)`





#### `LLMProvider.provider_name` (`property`)

```python
provider_name: str
```

- **Retour** : `str`
Membre `LLMProvider.provider_name`.



#### `LLMProvider.default_model` (`property`)

```python
default_model: str
```

- **Retour** : `str`
Membre `LLMProvider.default_model`.



#### `LLMProvider.__init__` (`method`)

```python
def __init__(model: str | None = None, temperature: float = 0.0, requests_per_minute: int = 30, max_retries: int = 3, timeout_seconds: float = 60.0) -> None
```

- **Retour** : `None`
Initialize provider configuration and rate limiter.


| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `model` | `str | None` | ❌ | `None` | Paramètre `model`. |
| `temperature` | `float` | ❌ | `0.0` | Paramètre `temperature`. |
| `requests_per_minute` | `int` | ❌ | `30` | Paramètre `requests_per_minute`. |
| `max_retries` | `int` | ❌ | `3` | Paramètre `max_retries`. |
| `timeout_seconds` | `float` | ❌ | `60.0` | Paramètre `timeout_seconds`. |



#### `LLMProvider._complete` (`method`)

```python
def _complete(system_prompt: str, user_prompt: str) -> LLMResponse
```

- **Retour** : `LLMResponse`
Execute a raw completion request against the backing model API.


| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `system_prompt` | `str` | ✅ | `—` | Paramètre `system_prompt`. |
| `user_prompt` | `str` | ✅ | `—` | Paramètre `user_prompt`. |



#### `LLMProvider.generate_text` (`method`)

```python
def generate_text(system_prompt: str, user_prompt: str) -> LLMResponse
```

- **Retour** : `LLMResponse`
Rate-limited deterministic text completion.


| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `system_prompt` | `str` | ✅ | `—` | Paramètre `system_prompt`. |
| `user_prompt` | `str` | ✅ | `—` | Paramètre `user_prompt`. |



#### `LLMProvider.generate_structured` (`method`)

```python
def generate_structured(system_prompt: str, user_prompt: str, response_model: type[T]) -> tuple[T, LLMResponse]
```

- **Retour** : `tuple[T, LLMResponse]`
Request JSON matching `response_model`, retrying with validation feedback on failure.


| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `system_prompt` | `str` | ✅ | `—` | Paramètre `system_prompt`. |
| `user_prompt` | `str` | ✅ | `—` | Paramètre `user_prompt`. |
| `response_model` | `type[T]` | ✅ | `—` | Paramètre `response_model`. |




---

