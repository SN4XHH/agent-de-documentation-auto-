# docagent.llm.schemas

> **Chemin** : `docagent/llm/schemas.py` · **Langage** : `python` · **Couche** : `domain` · **LOC** : 67

## Aperçu

Pydantic v2 structured output models required from LLM responses.


**Concepts clés** : layer:domain · language:python



## Dépendances

| Cible | Type | Symboles | Portée |
|---|---|---|---|
| `__future__` | `from_import` | annotations | external |
| `pydantic` | `from_import` | BaseModel, Field | external |




## Schémas & Modèles


### `ApiEndpointEnrichment` (`pydantic`)


Natural-language enrichment for a single HTTP endpoint.



| Champ | Type | Requis | Défaut |
|---|---|---|---|
| `endpoint_id` | `str` | ✅ | `Field(description="Exact EndpointIR.id (e.g. 'GET /users')")` |
| `summary` | `str` | ✅ | `—` |
| `description` | `str` | ✅ | `—` |



### `ApiEnrichDraft` (`pydantic`)


Structured LLM output for enriching API endpoints.



| Champ | Type | Requis | Défaut |
|---|---|---|---|
| `endpoints` | `list[ApiEndpointEnrichment]` | ❌ | `Field(default_factory=list)` |



### `ArchitectureDraft` (`pydantic`)


Structured LLM output for architectural narrative and conventions.



| Champ | Type | Requis | Défaut |
|---|---|---|---|
| `executive_summary` | `str` | ✅ | `—` |
| `layer_responsibilities` | `dict[str, str]` | ❌ | `Field(default_factory=dict)` |
| `request_flow_explanation` | `str` | ✅ | `—` |
| `conventions_and_decisions` | `list[str]` | ❌ | `Field(default_factory=list)` |



### `ModuleDocDraft` (`pydantic`)


Structured LLM output for documenting a single module.



| Champ | Type | Requis | Défaut |
|---|---|---|---|
| `module_path` | `str` | ✅ | `Field(description='Exact ModuleIR.path from input IR')` |
| `overview` | `str` | ✅ | `Field(description='Clear architectural role and responsibilities')` |
| `key_concepts` | `list[str]` | ❌ | `Field(default_factory=list)` |
| `symbols` | `list[SymbolDocDraft]` | ❌ | `Field(default_factory=list)` |



### `QAAnswerDraft` (`pydantic`)


Structured LLM answer grounded in indexed SQLite/IR facts.



| Champ | Type | Requis | Défaut |
|---|---|---|---|
| `answer` | `str` | ✅ | `—` |
| `cited_modules` | `list[str]` | ❌ | `Field(default_factory=list)` |
| `cited_symbols` | `list[str]` | ❌ | `Field(default_factory=list)` |
| `confidence` | `str` | ❌ | `'high'` |



### `ReadmeDraft` (`pydantic`)


Structured LLM output for README sections.



| Champ | Type | Requis | Défaut |
|---|---|---|---|
| `presentation` | `str` | ✅ | `—` |
| `installation` | `str` | ✅ | `—` |
| `utilisation` | `str` | ✅ | `—` |
| `contribution` | `str` | ✅ | `—` |



### `SymbolDocDraft` (`pydantic`)


Natural-language documentation drafted by an LLM for a single symbol.



| Champ | Type | Requis | Défaut |
|---|---|---|---|
| `symbol_id` | `str` | ✅ | `Field(description='Exact SymbolIR.id from input IR')` |
| `summary` | `str` | ✅ | `Field(description='Concise 1-2 sentence technical summary')` |
| `usage_notes` | `str` | ❌ | `Field(default='', description='Practical usage or edge-case notes')` |
| `parameter_notes` | `dict[str, str]` | ❌ | `Field(default_factory=dict, description='Descriptions keyed ONLY by existing parameter names')` |





## Symboles



### `SymbolDocDraft` (`class`)

```python
class SymbolDocDraft(BaseModel)
```

- **Visibilité** : `public`

- **Source** : `docagent/llm/schemas.py#L8-L17`

Natural-language documentation drafted by an LLM for a single symbol.


> Signature : `class SymbolDocDraft(BaseModel)`





#### `SymbolDocDraft.symbol_id` (`property`)

```python
symbol_id: str = Field(description='Exact SymbolIR.id from input IR')
```

- **Retour** : `str`
Membre `SymbolDocDraft.symbol_id`.



#### `SymbolDocDraft.summary` (`property`)

```python
summary: str = Field(description='Concise 1-2 sentence technical summary')
```

- **Retour** : `str`
Membre `SymbolDocDraft.summary`.



#### `SymbolDocDraft.usage_notes` (`property`)

```python
usage_notes: str = Field(default='', description='Practical usage or edge-case notes')
```

- **Retour** : `str`
Membre `SymbolDocDraft.usage_notes`.



#### `SymbolDocDraft.parameter_notes` (`property`)

```python
parameter_notes: dict[str, str] = Field(default_factory=dict, description='Descriptions keyed ONLY by existing parameter names')
```

- **Retour** : `dict[str, str]`
Membre `SymbolDocDraft.parameter_notes`.




---

### `ModuleDocDraft` (`class`)

```python
class ModuleDocDraft(BaseModel)
```

- **Visibilité** : `public`

- **Source** : `docagent/llm/schemas.py#L20-L26`

Structured LLM output for documenting a single module.


> Signature : `class ModuleDocDraft(BaseModel)`





#### `ModuleDocDraft.module_path` (`property`)

```python
module_path: str = Field(description='Exact ModuleIR.path from input IR')
```

- **Retour** : `str`
Membre `ModuleDocDraft.module_path`.



#### `ModuleDocDraft.overview` (`property`)

```python
overview: str = Field(description='Clear architectural role and responsibilities')
```

- **Retour** : `str`
Membre `ModuleDocDraft.overview`.



#### `ModuleDocDraft.key_concepts` (`property`)

```python
key_concepts: list[str] = Field(default_factory=list)
```

- **Retour** : `list[str]`
Membre `ModuleDocDraft.key_concepts`.



#### `ModuleDocDraft.symbols` (`property`)

```python
symbols: list[SymbolDocDraft] = Field(default_factory=list)
```

- **Retour** : `list[SymbolDocDraft]`
Membre `ModuleDocDraft.symbols`.




---

### `ApiEndpointEnrichment` (`class`)

```python
class ApiEndpointEnrichment(BaseModel)
```

- **Visibilité** : `public`

- **Source** : `docagent/llm/schemas.py#L29-L34`

Natural-language enrichment for a single HTTP endpoint.


> Signature : `class ApiEndpointEnrichment(BaseModel)`





#### `ApiEndpointEnrichment.endpoint_id` (`property`)

```python
endpoint_id: str = Field(description="Exact EndpointIR.id (e.g. 'GET /users')")
```

- **Retour** : `str`
Membre `ApiEndpointEnrichment.endpoint_id`.



#### `ApiEndpointEnrichment.summary` (`property`)

```python
summary: str
```

- **Retour** : `str`
Membre `ApiEndpointEnrichment.summary`.



#### `ApiEndpointEnrichment.description` (`property`)

```python
description: str
```

- **Retour** : `str`
Membre `ApiEndpointEnrichment.description`.




---

### `ApiEnrichDraft` (`class`)

```python
class ApiEnrichDraft(BaseModel)
```

- **Visibilité** : `public`

- **Source** : `docagent/llm/schemas.py#L37-L40`

Structured LLM output for enriching API endpoints.


> Signature : `class ApiEnrichDraft(BaseModel)`





#### `ApiEnrichDraft.endpoints` (`property`)

```python
endpoints: list[ApiEndpointEnrichment] = Field(default_factory=list)
```

- **Retour** : `list[ApiEndpointEnrichment]`
Membre `ApiEnrichDraft.endpoints`.




---

### `ArchitectureDraft` (`class`)

```python
class ArchitectureDraft(BaseModel)
```

- **Visibilité** : `public`

- **Source** : `docagent/llm/schemas.py#L43-L49`

Structured LLM output for architectural narrative and conventions.


> Signature : `class ArchitectureDraft(BaseModel)`





#### `ArchitectureDraft.executive_summary` (`property`)

```python
executive_summary: str
```

- **Retour** : `str`
Membre `ArchitectureDraft.executive_summary`.



#### `ArchitectureDraft.layer_responsibilities` (`property`)

```python
layer_responsibilities: dict[str, str] = Field(default_factory=dict)
```

- **Retour** : `dict[str, str]`
Membre `ArchitectureDraft.layer_responsibilities`.



#### `ArchitectureDraft.request_flow_explanation` (`property`)

```python
request_flow_explanation: str
```

- **Retour** : `str`
Membre `ArchitectureDraft.request_flow_explanation`.



#### `ArchitectureDraft.conventions_and_decisions` (`property`)

```python
conventions_and_decisions: list[str] = Field(default_factory=list)
```

- **Retour** : `list[str]`
Membre `ArchitectureDraft.conventions_and_decisions`.




---

### `ReadmeDraft` (`class`)

```python
class ReadmeDraft(BaseModel)
```

- **Visibilité** : `public`

- **Source** : `docagent/llm/schemas.py#L52-L58`

Structured LLM output for README sections.


> Signature : `class ReadmeDraft(BaseModel)`





#### `ReadmeDraft.presentation` (`property`)

```python
presentation: str
```

- **Retour** : `str`
Membre `ReadmeDraft.presentation`.



#### `ReadmeDraft.installation` (`property`)

```python
installation: str
```

- **Retour** : `str`
Membre `ReadmeDraft.installation`.



#### `ReadmeDraft.utilisation` (`property`)

```python
utilisation: str
```

- **Retour** : `str`
Membre `ReadmeDraft.utilisation`.



#### `ReadmeDraft.contribution` (`property`)

```python
contribution: str
```

- **Retour** : `str`
Membre `ReadmeDraft.contribution`.




---

### `QAAnswerDraft` (`class`)

```python
class QAAnswerDraft(BaseModel)
```

- **Visibilité** : `public`

- **Source** : `docagent/llm/schemas.py#L61-L67`

Structured LLM answer grounded in indexed SQLite/IR facts.


> Signature : `class QAAnswerDraft(BaseModel)`





#### `QAAnswerDraft.answer` (`property`)

```python
answer: str
```

- **Retour** : `str`
Membre `QAAnswerDraft.answer`.



#### `QAAnswerDraft.cited_modules` (`property`)

```python
cited_modules: list[str] = Field(default_factory=list)
```

- **Retour** : `list[str]`
Membre `QAAnswerDraft.cited_modules`.



#### `QAAnswerDraft.cited_symbols` (`property`)

```python
cited_symbols: list[str] = Field(default_factory=list)
```

- **Retour** : `list[str]`
Membre `QAAnswerDraft.cited_symbols`.



#### `QAAnswerDraft.confidence` (`property`)

```python
confidence: str = 'high'
```

- **Retour** : `str`
Membre `QAAnswerDraft.confidence`.




---

