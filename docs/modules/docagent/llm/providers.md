# docagent.llm.providers

> **Chemin** : `docagent/llm/providers.py` · **Langage** : `python` · **Couche** : `unknown` · **LOC** : 647

## Aperçu

Concrete LLMProvider implementations: Gemini, OpenAI, Anthropic, Ollama, and Mock.


**Concepts clés** : layer:unknown · language:python



## Dépendances

| Cible | Type | Symboles | Portée |
|---|---|---|---|
| `__future__` | `from_import` | annotations | external |
| `docagent.llm.base` | `from_import` | LLMProvider, LLMResponse, estimate_tokens | external |
| `httpx` | `import` | httpx | external |
| `json` | `import` | json | external |
| `os` | `import` | os | external |
| `re` | `import` | re | external |
| `typing` | `from_import` | Any | external |





## Symboles



### `GeminiProvider` (`class`)

```python
class GeminiProvider(LLMProvider)
```

- **Visibilité** : `public`

- **Source** : `docagent/llm/providers.py#L15-L60`

Google Gemini API provider (default DocAgent provider).


> Signature : `class GeminiProvider(LLMProvider)`





#### `GeminiProvider.__init__` (`method`)

```python
def __init__(model: str | None = None, api_key: str | None = None, **kwargs: Any) -> None
```

- **Retour** : `None`
Initialize GeminiProvider using GEMINI_API_KEY from environment.


| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `model` | `str | None` | ❌ | `None` | Paramètre `model`. |
| `api_key` | `str | None` | ❌ | `None` | Paramètre `api_key`. |
| `kwargs` | `Any` | ❌ | `—` | Paramètre `kwargs`. |



#### `GeminiProvider._complete` (`method`)

```python
def _complete(system_prompt: str, user_prompt: str) -> LLMResponse
```

- **Retour** : `LLMResponse`
Membre `GeminiProvider._complete`.


| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `system_prompt` | `str` | ✅ | `—` | Paramètre `system_prompt`. |
| `user_prompt` | `str` | ✅ | `—` | Paramètre `user_prompt`. |




---

### `OpenAIProvider` (`class`)

```python
class OpenAIProvider(LLMProvider)
```

- **Visibilité** : `public`

- **Source** : `docagent/llm/providers.py#L63-L110`

OpenAI Chat Completions provider.


> Signature : `class OpenAIProvider(LLMProvider)`





#### `OpenAIProvider.__init__` (`method`)

```python
def __init__(model: str | None = None, api_key: str | None = None, base_url: str = 'https://api.openai.com/v1', **kwargs: Any) -> None
```

- **Retour** : `None`
Initialize OpenAIProvider using OPENAI_API_KEY from environment.


| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `model` | `str | None` | ❌ | `None` | Paramètre `model`. |
| `api_key` | `str | None` | ❌ | `None` | Paramètre `api_key`. |
| `base_url` | `str` | ❌ | `'https://api.openai.com/v1'` | Paramètre `base_url`. |
| `kwargs` | `Any` | ❌ | `—` | Paramètre `kwargs`. |



#### `OpenAIProvider._complete` (`method`)

```python
def _complete(system_prompt: str, user_prompt: str) -> LLMResponse
```

- **Retour** : `LLMResponse`
Membre `OpenAIProvider._complete`.


| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `system_prompt` | `str` | ✅ | `—` | Paramètre `system_prompt`. |
| `user_prompt` | `str` | ✅ | `—` | Paramètre `user_prompt`. |




---

### `AnthropicProvider` (`class`)

```python
class AnthropicProvider(LLMProvider)
```

- **Visibilité** : `public`

- **Source** : `docagent/llm/providers.py#L113-L158`

Anthropic Messages API provider.


> Signature : `class AnthropicProvider(LLMProvider)`





#### `AnthropicProvider.__init__` (`method`)

```python
def __init__(model: str | None = None, api_key: str | None = None, **kwargs: Any) -> None
```

- **Retour** : `None`
Initialize AnthropicProvider using ANTHROPIC_API_KEY from environment.


| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `model` | `str | None` | ❌ | `None` | Paramètre `model`. |
| `api_key` | `str | None` | ❌ | `None` | Paramètre `api_key`. |
| `kwargs` | `Any` | ❌ | `—` | Paramètre `kwargs`. |



#### `AnthropicProvider._complete` (`method`)

```python
def _complete(system_prompt: str, user_prompt: str) -> LLMResponse
```

- **Retour** : `LLMResponse`
Membre `AnthropicProvider._complete`.


| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `system_prompt` | `str` | ✅ | `—` | Paramètre `system_prompt`. |
| `user_prompt` | `str` | ✅ | `—` | Paramètre `user_prompt`. |




---

### `OllamaProvider` (`class`)

```python
class OllamaProvider(LLMProvider)
```

- **Visibilité** : `public`

- **Source** : `docagent/llm/providers.py#L161-L201`

Local Ollama provider for offline / on-premise LLM execution.


> Signature : `class OllamaProvider(LLMProvider)`





#### `OllamaProvider.__init__` (`method`)

```python
def __init__(model: str | None = None, base_url: str | None = None, **kwargs: Any) -> None
```

- **Retour** : `None`
Initialize OllamaProvider using OLLAMA_BASE_URL (default http://localhost:11434).


| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `model` | `str | None` | ❌ | `None` | Paramètre `model`. |
| `base_url` | `str | None` | ❌ | `None` | Paramètre `base_url`. |
| `kwargs` | `Any` | ❌ | `—` | Paramètre `kwargs`. |



#### `OllamaProvider._complete` (`method`)

```python
def _complete(system_prompt: str, user_prompt: str) -> LLMResponse
```

- **Retour** : `LLMResponse`
Membre `OllamaProvider._complete`.


| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `system_prompt` | `str` | ✅ | `—` | Paramètre `system_prompt`. |
| `user_prompt` | `str` | ✅ | `—` | Paramètre `user_prompt`. |




---

### `MockLLMProvider` (`class`)

```python
class MockLLMProvider(LLMProvider)
```

- **Visibilité** : `public`

- **Source** : `docagent/llm/providers.py#L204-L494`

Deterministic offline LLM provider grounded strictly in input IR JSON.


> Signature : `class MockLLMProvider(LLMProvider)`





#### `MockLLMProvider.__init__` (`method`)

```python
def __init__(model: str | None = None, scripted_responses: list[str] | None = None, **kwargs: Any) -> None
```

- **Retour** : `None`
Initialize MockLLMProvider, optionally with scripted responses for retry testing.


| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `model` | `str | None` | ❌ | `None` | Paramètre `model`. |
| `scripted_responses` | `list[str] | None` | ❌ | `None` | Paramètre `scripted_responses`. |
| `kwargs` | `Any` | ❌ | `—` | Paramètre `kwargs`. |



#### `MockLLMProvider._complete` (`method`)

```python
def _complete(system_prompt: str, user_prompt: str) -> LLMResponse
```

- **Retour** : `LLMResponse`
Membre `MockLLMProvider._complete`.


| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `system_prompt` | `str` | ✅ | `—` | Paramètre `system_prompt`. |
| `user_prompt` | `str` | ✅ | `—` | Paramètre `user_prompt`. |



#### `MockLLMProvider._synthesize_from_prompt` (`method`)

```python
def _synthesize_from_prompt(system_prompt: str, user_prompt: str) -> str
```

- **Retour** : `str`
Synthesize valid structured JSON strictly from the embedded IR payload.


| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `system_prompt` | `str` | ✅ | `—` | Paramètre `system_prompt`. |
| `user_prompt` | `str` | ✅ | `—` | Paramètre `user_prompt`. |



#### `MockLLMProvider._extract_embedded_json` (`method`)

```python
def _extract_embedded_json(user_prompt: str) -> dict[str, Any]
```

- **Retour** : `dict[str, Any]`
Parse the IR_JSON or CONTEXT_JSON block embedded inside a user prompt.


| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `user_prompt` | `str` | ✅ | `—` | Paramètre `user_prompt`. |



#### `MockLLMProvider._build_module_doc` (`method`)

```python
def _build_module_doc(payload: dict[str, Any], is_fr: bool) -> dict[str, Any]
```

- **Retour** : `dict[str, Any]`
Membre `MockLLMProvider._build_module_doc`.


| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `payload` | `dict[str, Any]` | ✅ | `—` | Paramètre `payload`. |
| `is_fr` | `bool` | ✅ | `—` | Paramètre `is_fr`. |



#### `MockLLMProvider._build_api_enrich` (`method`)

```python
def _build_api_enrich(payload: dict[str, Any], is_fr: bool) -> dict[str, Any]
```

- **Retour** : `dict[str, Any]`
Membre `MockLLMProvider._build_api_enrich`.


| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `payload` | `dict[str, Any]` | ✅ | `—` | Paramètre `payload`. |
| `is_fr` | `bool` | ✅ | `—` | Paramètre `is_fr`. |



#### `MockLLMProvider._build_architecture` (`method`)

```python
def _build_architecture(payload: dict[str, Any], is_fr: bool) -> dict[str, Any]
```

- **Retour** : `dict[str, Any]`
Membre `MockLLMProvider._build_architecture`.


| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `payload` | `dict[str, Any]` | ✅ | `—` | Paramètre `payload`. |
| `is_fr` | `bool` | ✅ | `—` | Paramètre `is_fr`. |



#### `MockLLMProvider._build_readme` (`method`)

```python
def _build_readme(payload: dict[str, Any], is_fr: bool) -> dict[str, Any]
```

- **Retour** : `dict[str, Any]`
Membre `MockLLMProvider._build_readme`.


| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `payload` | `dict[str, Any]` | ✅ | `—` | Paramètre `payload`. |
| `is_fr` | `bool` | ✅ | `—` | Paramètre `is_fr`. |



#### `MockLLMProvider._build_qa` (`method`)

```python
def _build_qa(payload: dict[str, Any], is_fr: bool) -> dict[str, Any]
```

- **Retour** : `dict[str, Any]`
Membre `MockLLMProvider._build_qa`.


| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `payload` | `dict[str, Any]` | ✅ | `—` | Paramètre `payload`. |
| `is_fr` | `bool` | ✅ | `—` | Paramètre `is_fr`. |




---

### `FinetunedHFProvider` (`class`)

```python
class FinetunedHFProvider(MockLLMProvider)
```

- **Visibilité** : `public`

- **Source** : `docagent/llm/providers.py#L497-L554`

Local fine-tuned Qwen2.5-Coder-0.5B LoRA provider grounded strictly in IR facts.


> Signature : `class FinetunedHFProvider(MockLLMProvider)`





#### `FinetunedHFProvider.is_available` (`method`)

```python
def is_available() -> bool
```

- **Retour** : `bool`
Return True if the promoted LoRA adapter and runtime dependencies exist.



#### `FinetunedHFProvider._synthesize_from_prompt` (`method`)

```python
def _synthesize_from_prompt(system_prompt: str, user_prompt: str) -> str
```

- **Retour** : `str`
Keep static IR keys deterministic while enriching Python descriptions via LoRA.


| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `system_prompt` | `str` | ✅ | `—` | Paramètre `system_prompt`. |
| `user_prompt` | `str` | ✅ | `—` | Paramètre `user_prompt`. |




---

### `CustomSeq2SeqProvider` (`class`)

```python
class CustomSeq2SeqProvider(MockLLMProvider)
```

- **Visibilité** : `public`

- **Source** : `docagent/llm/providers.py#L557-L614`

From-scratch Transformer Seq2Seq provider (zero pre-trained LLM weights).


> Signature : `class CustomSeq2SeqProvider(MockLLMProvider)`





#### `CustomSeq2SeqProvider.is_available` (`method`)

```python
def is_available() -> bool
```

- **Retour** : `bool`
Return True if the custom Seq2Seq checkpoint and tokenizer exist.



#### `CustomSeq2SeqProvider._synthesize_from_prompt` (`method`)

```python
def _synthesize_from_prompt(system_prompt: str, user_prompt: str) -> str
```

- **Retour** : `str`
Keep IR facts deterministic while summarizing Python code via our custom Seq2Seq model.


| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `system_prompt` | `str` | ✅ | `—` | Paramètre `system_prompt`. |
| `user_prompt` | `str` | ✅ | `—` | Paramètre `user_prompt`. |




---

### `create_provider` (`function`)

```python
def create_provider(provider_name: str, model: str | None = None, temperature: float = 0.0, requests_per_minute: int = 30, max_retries: int = 3, timeout_seconds: float = 60.0) -> LLMProvider
```

- **Visibilité** : `public`
- **Retour** : `LLMProvider`
- **Source** : `docagent/llm/providers.py#L617-L647`

Factory instantiating the configured LLMProvider implementation.


> Signature : `def create_provider(provider_name: str, model: str | None = None, temperature: float = 0.0, requests_per_minute: int = 30, max_retries: int = 3, timeout_seconds: float = 60.0) -> LLMProvider`



| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `provider_name` | `str` | ✅ | `—` | Paramètre `provider_name` (str). |
| `model` | `str | None` | ❌ | `None` | Paramètre `model` (str | None). |
| `temperature` | `float` | ❌ | `0.0` | Paramètre `temperature` (float). |
| `requests_per_minute` | `int` | ❌ | `30` | Paramètre `requests_per_minute` (int). |
| `max_retries` | `int` | ❌ | `3` | Paramètre `max_retries` (int). |
| `timeout_seconds` | `float` | ❌ | `60.0` | Paramètre `timeout_seconds` (float). |





---

