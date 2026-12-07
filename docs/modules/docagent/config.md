# docagent.config

> **Chemin** : `docagent/config.py` · **Langage** : `python` · **Couche** : `util` · **LOC** : 214

## Aperçu

Configuration loading and Pydantic validation for DocAgent.


**Concepts clés** : layer:util · language:python



## Dépendances

| Cible | Type | Symboles | Portée |
|---|---|---|---|
| `__future__` | `from_import` | annotations | external |
| `os` | `import` | os | external |
| `pathlib` | `from_import` | Path | external |
| `pydantic` | `from_import` | BaseModel, Field | external |
| `typing` | `from_import` | Literal | external |
| `yaml` | `import` | yaml | external |




## Schémas & Modèles


### `DocAgentConfig` (`pydantic`)


Root validated configuration loaded from docagent.yaml.



| Champ | Type | Requis | Défaut |
|---|---|---|---|
| `language` | `LanguageCode` | ❌ | `'fr'` |
| `project` | `ProjectConfig` | ❌ | `Field(default_factory=ProjectConfig)` |
| `scanner` | `ScannerConfig` | ❌ | `Field(default_factory=ScannerConfig)` |
| `llm` | `LLMConfig` | ❌ | `Field(default_factory=LLMConfig)` |
| `output` | `OutputConfig` | ❌ | `Field(default_factory=OutputConfig)` |
| `drift` | `DriftConfig` | ❌ | `Field(default_factory=DriftConfig)` |



### `DriftConfig` (`pydantic`)


Drift detection thresholds and severity rules.



| Champ | Type | Requis | Défaut |
|---|---|---|---|
| `fail_on_error` | `bool` | ❌ | `True` |
| `fail_on_warning` | `bool` | ❌ | `False` |
| `check_undocumented_symbols` | `bool` | ❌ | `True` |
| `check_parameters` | `bool` | ❌ | `True` |
| `check_types` | `bool` | ❌ | `True` |
| `check_endpoints` | `bool` | ❌ | `True` |
| `check_broken_links` | `bool` | ❌ | `True` |



### `LLMConfig` (`pydantic`)


LLM provider, batching, retry, and rate-limiting settings.



| Champ | Type | Requis | Défaut |
|---|---|---|---|
| `provider` | `ProviderName` | ❌ | `'gemini'` |
| `model` | `str | None` | ❌ | `None` |
| `temperature` | `float` | ❌ | `Field(default=0.0, ge=0.0, le=1.0)` |
| `max_tokens_per_batch` | `int` | ❌ | `Field(default=6000, ge=500)` |
| `max_retries` | `int` | ❌ | `Field(default=3, ge=1, le=10)` |
| `requests_per_minute` | `int` | ❌ | `Field(default=30, ge=1)` |
| `timeout_seconds` | `float` | ❌ | `Field(default=60.0, ge=1.0)` |
| `enabled` | `bool` | ❌ | `True` |



### `OutputConfig` (`pydantic`)


Generated artifacts and documentation directory settings.



| Champ | Type | Requis | Défaut |
|---|---|---|---|
| `docs_dir` | `str` | ❌ | `'docs'` |
| `modules_dir` | `str` | ❌ | `'docs/modules'` |
| `api_dir` | `str` | ❌ | `'docs/api'` |
| `architecture_file` | `str` | ❌ | `'docs/ARCHITECTURE.md'` |
| `readme_file` | `str` | ❌ | `'README.md'` |
| `portal_file` | `str` | ❌ | `'docs/index.html'` |
| `cache_dir` | `str` | ❌ | `'docs/.docagent'` |
| `database_file` | `str` | ❌ | `'docs/.docagent/docagent.db'` |
| `dataset_file` | `str` | ❌ | `'docs/.docagent/dataset.jsonl'` |
| `drift_report_file` | `str` | ❌ | `'docs/.docagent/drift-report.json'` |



### `ProjectConfig` (`pydantic`)


Project-level metadata settings.



| Champ | Type | Requis | Défaut |
|---|---|---|---|
| `name` | `str` | ❌ | `'My Project'` |
| `description` | `str` | ❌ | `''` |
| `version` | `str` | ❌ | `'0.1.0'` |
| `entry_points` | `list[str]` | ❌ | `Field(default_factory=list)` |



### `ScannerConfig` (`pydantic`)


Source tree traversal settings.



| Champ | Type | Requis | Défaut |
|---|---|---|---|
| `include_languages` | `list[str]` | ❌ | `Field(default_factory=lambda: ['python', 'typescript', 'javascript', 'go', 'java'])` |
| `exclude_paths` | `list[str]` | ❌ | `Field(default_factory=lambda: ['.git', '.venv', 'venv', 'node_modules', '__pycache__', 'dist', 'build', 'target'])` |
| `max_file_size_kb` | `int` | ❌ | `Field(default=512, ge=1)` |
| `respect_gitignore` | `bool` | ❌ | `True` |
| `respect_docagentignore` | `bool` | ❌ | `True` |





## Symboles



### `ProjectConfig` (`class`)

```python
class ProjectConfig(BaseModel)
```

- **Visibilité** : `public`

- **Source** : `docagent/config.py#L16-L22`

Project-level metadata settings.


> Signature : `class ProjectConfig(BaseModel)`





#### `ProjectConfig.name` (`property`)

```python
name: str = 'My Project'
```

- **Retour** : `str`
Membre `ProjectConfig.name`.



#### `ProjectConfig.description` (`property`)

```python
description: str = ''
```

- **Retour** : `str`
Membre `ProjectConfig.description`.



#### `ProjectConfig.version` (`property`)

```python
version: str = '0.1.0'
```

- **Retour** : `str`
Membre `ProjectConfig.version`.



#### `ProjectConfig.entry_points` (`property`)

```python
entry_points: list[str] = Field(default_factory=list)
```

- **Retour** : `list[str]`
Membre `ProjectConfig.entry_points`.




---

### `ScannerConfig` (`class`)

```python
class ScannerConfig(BaseModel)
```

- **Visibilité** : `public`

- **Source** : `docagent/config.py#L25-L43`

Source tree traversal settings.


> Signature : `class ScannerConfig(BaseModel)`





#### `ScannerConfig.include_languages` (`property`)

```python
include_languages: list[str] = Field(default_factory=lambda: ['python', 'typescript', 'javascript', 'go', 'java'])
```

- **Retour** : `list[str]`
Membre `ScannerConfig.include_languages`.



#### `ScannerConfig.exclude_paths` (`property`)

```python
exclude_paths: list[str] = Field(default_factory=lambda: ['.git', '.venv', 'venv', 'node_modules', '__pycache__', 'dist', 'build', 'target'])
```

- **Retour** : `list[str]`
Membre `ScannerConfig.exclude_paths`.



#### `ScannerConfig.max_file_size_kb` (`property`)

```python
max_file_size_kb: int = Field(default=512, ge=1)
```

- **Retour** : `int`
Membre `ScannerConfig.max_file_size_kb`.



#### `ScannerConfig.respect_gitignore` (`property`)

```python
respect_gitignore: bool = True
```

- **Retour** : `bool`
Membre `ScannerConfig.respect_gitignore`.



#### `ScannerConfig.respect_docagentignore` (`property`)

```python
respect_docagentignore: bool = True
```

- **Retour** : `bool`
Membre `ScannerConfig.respect_docagentignore`.




---

### `LLMConfig` (`class`)

```python
class LLMConfig(BaseModel)
```

- **Visibilité** : `public`

- **Source** : `docagent/config.py#L46-L56`

LLM provider, batching, retry, and rate-limiting settings.


> Signature : `class LLMConfig(BaseModel)`





#### `LLMConfig.provider` (`property`)

```python
provider: ProviderName = 'gemini'
```

- **Retour** : `ProviderName`
Membre `LLMConfig.provider`.



#### `LLMConfig.model` (`property`)

```python
model: str | None = None
```

- **Retour** : `str | None`
Membre `LLMConfig.model`.



#### `LLMConfig.temperature` (`property`)

```python
temperature: float = Field(default=0.0, ge=0.0, le=1.0)
```

- **Retour** : `float`
Membre `LLMConfig.temperature`.



#### `LLMConfig.max_tokens_per_batch` (`property`)

```python
max_tokens_per_batch: int = Field(default=6000, ge=500)
```

- **Retour** : `int`
Membre `LLMConfig.max_tokens_per_batch`.



#### `LLMConfig.max_retries` (`property`)

```python
max_retries: int = Field(default=3, ge=1, le=10)
```

- **Retour** : `int`
Membre `LLMConfig.max_retries`.



#### `LLMConfig.requests_per_minute` (`property`)

```python
requests_per_minute: int = Field(default=30, ge=1)
```

- **Retour** : `int`
Membre `LLMConfig.requests_per_minute`.



#### `LLMConfig.timeout_seconds` (`property`)

```python
timeout_seconds: float = Field(default=60.0, ge=1.0)
```

- **Retour** : `float`
Membre `LLMConfig.timeout_seconds`.



#### `LLMConfig.enabled` (`property`)

```python
enabled: bool = True
```

- **Retour** : `bool`
Membre `LLMConfig.enabled`.




---

### `OutputConfig` (`class`)

```python
class OutputConfig(BaseModel)
```

- **Visibilité** : `public`

- **Source** : `docagent/config.py#L59-L71`

Generated artifacts and documentation directory settings.


> Signature : `class OutputConfig(BaseModel)`





#### `OutputConfig.docs_dir` (`property`)

```python
docs_dir: str = 'docs'
```

- **Retour** : `str`
Membre `OutputConfig.docs_dir`.



#### `OutputConfig.modules_dir` (`property`)

```python
modules_dir: str = 'docs/modules'
```

- **Retour** : `str`
Membre `OutputConfig.modules_dir`.



#### `OutputConfig.api_dir` (`property`)

```python
api_dir: str = 'docs/api'
```

- **Retour** : `str`
Membre `OutputConfig.api_dir`.



#### `OutputConfig.architecture_file` (`property`)

```python
architecture_file: str = 'docs/ARCHITECTURE.md'
```

- **Retour** : `str`
Membre `OutputConfig.architecture_file`.



#### `OutputConfig.readme_file` (`property`)

```python
readme_file: str = 'README.md'
```

- **Retour** : `str`
Membre `OutputConfig.readme_file`.



#### `OutputConfig.portal_file` (`property`)

```python
portal_file: str = 'docs/index.html'
```

- **Retour** : `str`
Membre `OutputConfig.portal_file`.



#### `OutputConfig.cache_dir` (`property`)

```python
cache_dir: str = 'docs/.docagent'
```

- **Retour** : `str`
Membre `OutputConfig.cache_dir`.



#### `OutputConfig.database_file` (`property`)

```python
database_file: str = 'docs/.docagent/docagent.db'
```

- **Retour** : `str`
Membre `OutputConfig.database_file`.



#### `OutputConfig.dataset_file` (`property`)

```python
dataset_file: str = 'docs/.docagent/dataset.jsonl'
```

- **Retour** : `str`
Membre `OutputConfig.dataset_file`.



#### `OutputConfig.drift_report_file` (`property`)

```python
drift_report_file: str = 'docs/.docagent/drift-report.json'
```

- **Retour** : `str`
Membre `OutputConfig.drift_report_file`.




---

### `DriftConfig` (`class`)

```python
class DriftConfig(BaseModel)
```

- **Visibilité** : `public`

- **Source** : `docagent/config.py#L74-L83`

Drift detection thresholds and severity rules.


> Signature : `class DriftConfig(BaseModel)`





#### `DriftConfig.fail_on_error` (`property`)

```python
fail_on_error: bool = True
```

- **Retour** : `bool`
Membre `DriftConfig.fail_on_error`.



#### `DriftConfig.fail_on_warning` (`property`)

```python
fail_on_warning: bool = False
```

- **Retour** : `bool`
Membre `DriftConfig.fail_on_warning`.



#### `DriftConfig.check_undocumented_symbols` (`property`)

```python
check_undocumented_symbols: bool = True
```

- **Retour** : `bool`
Membre `DriftConfig.check_undocumented_symbols`.



#### `DriftConfig.check_parameters` (`property`)

```python
check_parameters: bool = True
```

- **Retour** : `bool`
Membre `DriftConfig.check_parameters`.



#### `DriftConfig.check_types` (`property`)

```python
check_types: bool = True
```

- **Retour** : `bool`
Membre `DriftConfig.check_types`.



#### `DriftConfig.check_endpoints` (`property`)

```python
check_endpoints: bool = True
```

- **Retour** : `bool`
Membre `DriftConfig.check_endpoints`.



#### `DriftConfig.check_broken_links` (`property`)

```python
check_broken_links: bool = True
```

- **Retour** : `bool`
Membre `DriftConfig.check_broken_links`.




---

### `DocAgentConfig` (`class`)

```python
class DocAgentConfig(BaseModel)
```

- **Visibilité** : `public`

- **Source** : `docagent/config.py#L86-L94`

Root validated configuration loaded from docagent.yaml.


> Signature : `class DocAgentConfig(BaseModel)`





#### `DocAgentConfig.language` (`property`)

```python
language: LanguageCode = 'fr'
```

- **Retour** : `LanguageCode`
Membre `DocAgentConfig.language`.



#### `DocAgentConfig.project` (`property`)

```python
project: ProjectConfig = Field(default_factory=ProjectConfig)
```

- **Retour** : `ProjectConfig`
Membre `DocAgentConfig.project`.



#### `DocAgentConfig.scanner` (`property`)

```python
scanner: ScannerConfig = Field(default_factory=ScannerConfig)
```

- **Retour** : `ScannerConfig`
Membre `DocAgentConfig.scanner`.



#### `DocAgentConfig.llm` (`property`)

```python
llm: LLMConfig = Field(default_factory=LLMConfig)
```

- **Retour** : `LLMConfig`
Membre `DocAgentConfig.llm`.



#### `DocAgentConfig.output` (`property`)

```python
output: OutputConfig = Field(default_factory=OutputConfig)
```

- **Retour** : `OutputConfig`
Membre `DocAgentConfig.output`.



#### `DocAgentConfig.drift` (`property`)

```python
drift: DriftConfig = Field(default_factory=DriftConfig)
```

- **Retour** : `DriftConfig`
Membre `DocAgentConfig.drift`.




---

### `DEFAULT_CONFIG_FILENAME` (`constant`)

```python
DEFAULT_CONFIG_FILENAME
```

- **Visibilité** : `public`

- **Source** : `docagent/config.py#L97-L97`

Symbole `DEFAULT_CONFIG_FILENAME` (constant).


> Signature : `DEFAULT_CONFIG_FILENAME`






---

### `load_config` (`function`)

```python
def load_config(config_path: Path | None = None, root: Path | None = None) -> DocAgentConfig
```

- **Visibilité** : `public`
- **Retour** : `DocAgentConfig`
- **Source** : `docagent/config.py#L100-L137`

Load and validate docagent.yaml, applying environment variable overrides.


> Signature : `def load_config(config_path: Path | None = None, root: Path | None = None) -> DocAgentConfig`



| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `config_path` | `Path | None` | ❌ | `None` | Paramètre `config_path` (Path | None). |
| `root` | `Path | None` | ❌ | `None` | Paramètre `root` (Path | None). |





---

### `render_default_config_yaml` (`function`)

```python
def render_default_config_yaml(project_name: str = 'My Project') -> str
```

- **Visibilité** : `public`
- **Retour** : `str`
- **Source** : `docagent/config.py#L140-L214`

Return a clean, thoroughly commented default docagent.yaml string.


> Signature : `def render_default_config_yaml(project_name: str = 'My Project') -> str`



| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `project_name` | `str` | ❌ | `'My Project'` | Paramètre `project_name` (str). |





---

