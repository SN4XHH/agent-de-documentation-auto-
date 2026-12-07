# docagent.llm.dataset

> **Chemin** : `docagent/llm/dataset.py` · **Langage** : `python` · **Couche** : `unknown` · **LOC** : 93

## Aperçu

Structured JSONL dataset builder pairing static IR inputs with validated LLM JSON outputs.


**Concepts clés** : layer:unknown · language:python



## Dépendances

| Cible | Type | Symboles | Portée |
|---|---|---|---|
| `__future__` | `from_import` | annotations | external |
| `docagent.cache.database` | `from_import` | DocAgentDatabase | external |
| `docagent.ir.models` | `from_import` | ProjectIR | external |
| `docagent.llm.prompt_loader` | `from_import` | load_prompt | external |
| `json` | `import` | json | external |
| `pathlib` | `from_import` | Path | external |
| `pydantic` | `from_import` | BaseModel | external |
| `typing` | `from_import` | Literal | external |




## Schémas & Modèles


### `DatasetSample` (`pydantic`)


Single instruction-tuning / evaluation sample in JSONL format.



| Champ | Type | Requis | Défaut |
|---|---|---|---|
| `id` | `str` | ✅ | `—` |
| `task` | `DatasetTask` | ✅ | `—` |
| `lang` | `str` | ✅ | `—` |
| `provider` | `str` | ✅ | `—` |
| `model` | `str` | ✅ | `—` |
| `sha256` | `str` | ✅ | `—` |
| `system_prompt` | `str` | ✅ | `—` |
| `user_input` | `str` | ✅ | `—` |
| `assistant_output` | `str` | ✅ | `—` |





## Symboles



### `DatasetSample` (`class`)

```python
class DatasetSample(BaseModel)
```

- **Visibilité** : `public`

- **Source** : `docagent/llm/dataset.py#L18-L29`

Single instruction-tuning / evaluation sample in JSONL format.


> Signature : `class DatasetSample(BaseModel)`





#### `DatasetSample.id` (`property`)

```python
id: str
```

- **Retour** : `str`
Membre `DatasetSample.id`.



#### `DatasetSample.task` (`property`)

```python
task: DatasetTask
```

- **Retour** : `DatasetTask`
Membre `DatasetSample.task`.



#### `DatasetSample.lang` (`property`)

```python
lang: str
```

- **Retour** : `str`
Membre `DatasetSample.lang`.



#### `DatasetSample.provider` (`property`)

```python
provider: str
```

- **Retour** : `str`
Membre `DatasetSample.provider`.



#### `DatasetSample.model` (`property`)

```python
model: str
```

- **Retour** : `str`
Membre `DatasetSample.model`.



#### `DatasetSample.sha256` (`property`)

```python
sha256: str
```

- **Retour** : `str`
Membre `DatasetSample.sha256`.



#### `DatasetSample.system_prompt` (`property`)

```python
system_prompt: str
```

- **Retour** : `str`
Membre `DatasetSample.system_prompt`.



#### `DatasetSample.user_input` (`property`)

```python
user_input: str
```

- **Retour** : `str`
Membre `DatasetSample.user_input`.



#### `DatasetSample.assistant_output` (`property`)

```python
assistant_output: str
```

- **Retour** : `str`
Membre `DatasetSample.assistant_output`.




---

### `list_versioned_prompts` (`function`)

```python
def list_versioned_prompts() -> dict[str, str]
```

- **Visibilité** : `public`
- **Retour** : `dict[str, str]`
- **Source** : `docagent/llm/dataset.py#L32-L39`

Load all versioned v1 prompts for inspection in CLI and Web UI.


> Signature : `def list_versioned_prompts() -> dict[str, str]`






---

### `build_dataset_samples` (`function`)

```python
def build_dataset_samples(project: ProjectIR, db: DocAgentDatabase, lang: str = 'fr') -> list[DatasetSample]
```

- **Visibilité** : `public`
- **Retour** : `list[DatasetSample]`
- **Source** : `docagent/llm/dataset.py#L42-L77`

Build deterministic `(IR_JSON -> structured JSON)` dataset samples from SQLite cache.


> Signature : `def build_dataset_samples(project: ProjectIR, db: DocAgentDatabase, lang: str = 'fr') -> list[DatasetSample]`



| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `project` | `ProjectIR` | ✅ | `—` | Paramètre `project` (ProjectIR). |
| `db` | `DocAgentDatabase` | ✅ | `—` | Paramètre `db` (DocAgentDatabase). |
| `lang` | `str` | ❌ | `'fr'` | Paramètre `lang` (str). |





---

### `export_llm_dataset` (`function`)

```python
def export_llm_dataset(project: ProjectIR, db: DocAgentDatabase, output_path: Path, lang: str = 'fr', dry_run: bool = False) -> list[DatasetSample]
```

- **Visibilité** : `public`
- **Retour** : `list[DatasetSample]`
- **Source** : `docagent/llm/dataset.py#L80-L93`

Export deterministic JSONL dataset to `docs/.docagent/dataset.jsonl`.


> Signature : `def export_llm_dataset(project: ProjectIR, db: DocAgentDatabase, output_path: Path, lang: str = 'fr', dry_run: bool = False) -> list[DatasetSample]`



| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `project` | `ProjectIR` | ✅ | `—` | Paramètre `project` (ProjectIR). |
| `db` | `DocAgentDatabase` | ✅ | `—` | Paramètre `db` (DocAgentDatabase). |
| `output_path` | `Path` | ✅ | `—` | Paramètre `output_path` (Path). |
| `lang` | `str` | ❌ | `'fr'` | Paramètre `lang` (str). |
| `dry_run` | `bool` | ❌ | `False` | Paramètre `dry_run` (bool). |





---

