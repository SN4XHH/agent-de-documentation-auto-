# docagent.pipeline

> **Chemin** : `docagent/pipeline.py` · **Langage** : `python` · **Couche** : `unknown` · **LOC** : 365

## Aperçu

Core orchestration pipeline connecting scanner, analyzers, cache, LLM, generators, DB, and drift.


**Concepts clés** : layer:unknown · language:python



## Dépendances

| Cible | Type | Symboles | Portée |
|---|---|---|---|
| `__future__` | `from_import` | annotations | external |
| `dataclasses` | `from_import` | dataclass, field | external |
| `docagent.analyzers.registry` | `from_import` | AnalyzerRegistry | external |
| `docagent.cache.database` | `from_import` | DocAgentDatabase | external |
| `docagent.cache.git_diff` | `from_import` | get_changed_files_since_commit, get_head_commit_sha | external |
| `docagent.cache.hash_cache` | `from_import` | HashCache | external |
| `docagent.config` | `from_import` | DocAgentConfig | external |
| `docagent.drift.detector` | `from_import` | DriftDetector, DriftReport | external |
| `docagent.extractors.api.registry` | `from_import` | APIExtractorRegistry | external |
| `docagent.generators.architecture` | `from_import` | generate_architecture_doc | external |
| `docagent.generators.module_docs` | `from_import` | enrich_modules_with_llm, generate_module_docs, module_doc_relative_path | external |
| `docagent.generators.openapi` | `from_import` | generate_api_docs | external |
| `docagent.generators.portal` | `from_import` | generate_portal_html | external |
| `docagent.generators.readme` | `from_import` | generate_readme | external |
| `docagent.ir.models` | `from_import` | DependencyIR, EndpointIR, LayerKind, ModuleIR, ProjectIR, SchemaIR | external |
| `docagent.llm.base` | `from_import` | CostEstimate, LLMProvider, estimate_project_cost | external |
| `docagent.llm.dataset` | `from_import` | DatasetSample, export_llm_dataset | external |
| `docagent.llm.prompt_loader` | `from_import` | load_prompt | external |
| `docagent.llm.providers` | `from_import` | create_provider | external |
| `docagent.llm.schemas` | `from_import` | ApiEnrichDraft, ModuleDocDraft | external |
| `docagent.scanner.scanner` | `from_import` | RepositoryScanner, ScannedFile | external |
| `json` | `import` | json | external |
| `pathlib` | `from_import` | Path | external |




## Schémas & Modèles


### `PipelineResult` (`dataclass`)


Result returned by `run_generate` including artifacts, stats, and drift report.



| Champ | Type | Requis | Défaut |
|---|---|---|---|
| `project` | `ProjectIR` | ✅ | `—` |
| `generated_files` | `dict[Path, str]` | ❌ | `field(default_factory=dict)` |
| `drift_report` | `DriftReport | None` | ❌ | `None` |
| `cost_estimate` | `CostEstimate | None` | ❌ | `None` |
| `cache_hits` | `int` | ❌ | `0` |
| `llm_calls` | `int` | ❌ | `0` |
| `tokens_used` | `int` | ❌ | `0` |





## Symboles



### `PipelineResult` (`class`)

```python
class PipelineResult
```

- **Visibilité** : `public`

- **Source** : `docagent/pipeline.py#L35-L44`

Result returned by `run_generate` including artifacts, stats, and drift report.


> Signature : `class PipelineResult`





#### `PipelineResult.project` (`property`)

```python
project: ProjectIR
```

- **Retour** : `ProjectIR`
Membre `PipelineResult.project`.



#### `PipelineResult.generated_files` (`property`)

```python
generated_files: dict[Path, str] = field(default_factory=dict)
```

- **Retour** : `dict[Path, str]`
Membre `PipelineResult.generated_files`.



#### `PipelineResult.drift_report` (`property`)

```python
drift_report: DriftReport | None = None
```

- **Retour** : `DriftReport | None`
Membre `PipelineResult.drift_report`.



#### `PipelineResult.cost_estimate` (`property`)

```python
cost_estimate: CostEstimate | None = None
```

- **Retour** : `CostEstimate | None`
Membre `PipelineResult.cost_estimate`.



#### `PipelineResult.cache_hits` (`property`)

```python
cache_hits: int = 0
```

- **Retour** : `int`
Membre `PipelineResult.cache_hits`.



#### `PipelineResult.llm_calls` (`property`)

```python
llm_calls: int = 0
```

- **Retour** : `int`
Membre `PipelineResult.llm_calls`.



#### `PipelineResult.tokens_used` (`property`)

```python
tokens_used: int = 0
```

- **Retour** : `int`
Membre `PipelineResult.tokens_used`.




---

### `build_project_ir` (`function`)

```python
def build_project_ir(root: Path, config: DocAgentConfig) -> tuple[ProjectIR, list[ScannedFile]]
```

- **Visibilité** : `public`
- **Retour** : `tuple[ProjectIR, list[ScannedFile]]`
- **Source** : `docagent/pipeline.py#L47-L87`

Scan repository, analyze all source files, and extract API endpoints deterministically.


> Signature : `def build_project_ir(root: Path, config: DocAgentConfig) -> tuple[ProjectIR, list[ScannedFile]]`



| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `root` | `Path` | ✅ | `—` | Paramètre `root` (Path). |
| `config` | `DocAgentConfig` | ✅ | `—` | Paramètre `config` (DocAgentConfig). |





---

### `_resolve_provider` (`function`)

```python
def _resolve_provider(config: DocAgentConfig) -> LLMProvider | None
```

- **Visibilité** : `protected`
- **Retour** : `LLMProvider | None`
- **Source** : `docagent/pipeline.py#L90-L101`

Instantiate configured LLMProvider if LLM generation is enabled.


> Signature : `def _resolve_provider(config: DocAgentConfig) -> LLMProvider | None`



| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `config` | `DocAgentConfig` | ✅ | `—` | Paramètre `config` (DocAgentConfig). |





---

### `_enrich_api_descriptions` (`function`)

```python
def _enrich_api_descriptions(project: ProjectIR, provider: LLMProvider | None, lang: str) -> dict[str, str]
```

- **Visibilité** : `protected`
- **Retour** : `dict[str, str]`
- **Source** : `docagent/pipeline.py#L104-L124`

Use LLMProvider to enrich endpoint descriptions strictly from EndpointIR.


> Signature : `def _enrich_api_descriptions(project: ProjectIR, provider: LLMProvider | None, lang: str) -> dict[str, str]`



| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `project` | `ProjectIR` | ✅ | `—` | Paramètre `project` (ProjectIR). |
| `provider` | `LLMProvider | None` | ✅ | `—` | Paramètre `provider` (LLMProvider | None). |
| `lang` | `str` | ✅ | `—` | Paramètre `lang` (str). |





---

### `run_generate` (`function`)

```python
def run_generate(root: Path, config: DocAgentConfig, incremental: bool = False, dry_run: bool = False, estimate_only: bool = False) -> PipelineResult
```

- **Visibilité** : `public`
- **Retour** : `PipelineResult`
- **Source** : `docagent/pipeline.py#L127-L322`

Run the full or incremental documentation generation pipeline.


> Signature : `def run_generate(root: Path, config: DocAgentConfig, incremental: bool = False, dry_run: bool = False, estimate_only: bool = False) -> PipelineResult`



| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `root` | `Path` | ✅ | `—` | Paramètre `root` (Path). |
| `config` | `DocAgentConfig` | ✅ | `—` | Paramètre `config` (DocAgentConfig). |
| `incremental` | `bool` | ❌ | `False` | Paramètre `incremental` (bool). |
| `dry_run` | `bool` | ❌ | `False` | Paramètre `dry_run` (bool). |
| `estimate_only` | `bool` | ❌ | `False` | Paramètre `estimate_only` (bool). |





---

### `run_check` (`function`)

```python
def run_check(root: Path, config: DocAgentConfig) -> DriftReport
```

- **Visibilité** : `public`
- **Retour** : `DriftReport`
- **Source** : `docagent/pipeline.py#L325-L341`

Detect code-to-documentation drift without modifying documentation files.


> Signature : `def run_check(root: Path, config: DocAgentConfig) -> DriftReport`



| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `root` | `Path` | ✅ | `—` | Paramètre `root` (Path). |
| `config` | `DocAgentConfig` | ✅ | `—` | Paramètre `config` (DocAgentConfig). |





---

### `run_diff` (`function`)

```python
def run_diff(root: Path, config: DocAgentConfig) -> dict[Path, tuple[str, str]]
```

- **Visibilité** : `public`
- **Retour** : `dict[Path, tuple[str, str]]`
- **Source** : `docagent/pipeline.py#L344-L355`

Compute `{path: (old_content, new_content)}` for all proposed documentation updates.


> Signature : `def run_diff(root: Path, config: DocAgentConfig) -> dict[Path, tuple[str, str]]`



| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `root` | `Path` | ✅ | `—` | Paramètre `root` (Path). |
| `config` | `DocAgentConfig` | ✅ | `—` | Paramètre `config` (DocAgentConfig). |





---

