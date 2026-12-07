# docagent.generators.architecture

> **Chemin** : `docagent/generators/architecture.py` · **Langage** : `python` · **Couche** : `unknown` · **LOC** : 286

## Aperçu

Architecture document generator with dependency graph, layer detection, and Mermaid diagrams.


**Concepts clés** : layer:unknown · language:python



## Dépendances

| Cible | Type | Symboles | Portée |
|---|---|---|---|
| `__future__` | `from_import` | annotations | external |
| `docagent.ir.models` | `from_import` | LayerKind, ModuleIR, ProjectIR | external |
| `docagent.llm.base` | `from_import` | LLMProvider | external |
| `docagent.llm.prompt_loader` | `from_import` | load_prompt | external |
| `docagent.llm.schemas` | `from_import` | ArchitectureDraft | external |
| `jinja2` | `from_import` | Environment, FileSystemLoader | external |
| `json` | `import` | json | external |
| `pathlib` | `from_import` | Path | external |
| `re` | `import` | re | external |
| `typing` | `from_import` | Any | external |





## Symboles



### `_TEMPLATE_DIR` (`constant`)

```python
_TEMPLATE_DIR
```

- **Visibilité** : `protected`

- **Source** : `docagent/generators/architecture.py#L17-L17`

Symbole `_TEMPLATE_DIR` (constant).


> Signature : `_TEMPLATE_DIR`






---

### `_safe_node_id` (`function`)

```python
def _safe_node_id(path: str) -> str
```

- **Visibilité** : `protected`
- **Retour** : `str`
- **Source** : `docagent/generators/architecture.py#L20-L25`

Create a deterministic Mermaid-safe identifier from a module path.


> Signature : `def _safe_node_id(path: str) -> str`



| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `path` | `str` | ✅ | `—` | Paramètre `path` (str). |





---

### `resolve_internal_dependencies` (`function`)

```python
def resolve_internal_dependencies(project: ProjectIR) -> list[tuple[str, str]]
```

- **Visibilité** : `public`
- **Retour** : `list[tuple[str, str]]`
- **Source** : `docagent/generators/architecture.py#L28-L68`

Resolve import targets in ProjectIR to internal module paths deterministically.


> Signature : `def resolve_internal_dependencies(project: ProjectIR) -> list[tuple[str, str]]`



| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `project` | `ProjectIR` | ✅ | `—` | Paramètre `project` (ProjectIR). |





---

### `build_component_mermaid` (`function`)

```python
def build_component_mermaid(project: ProjectIR, edges: list[tuple[str, str]]) -> str
```

- **Visibilité** : `public`
- **Retour** : `str`
- **Source** : `docagent/generators/architecture.py#L71-L91`

Build a Mermaid flowchart grouping modules by architectural layer.


> Signature : `def build_component_mermaid(project: ProjectIR, edges: list[tuple[str, str]]) -> str`



| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `project` | `ProjectIR` | ✅ | `—` | Paramètre `project` (ProjectIR). |
| `edges` | `list[tuple[str, str]]` | ✅ | `—` | Paramètre `edges` (list[tuple[str, str]]). |





---

### `build_sequence_mermaid` (`function`)

```python
def build_sequence_mermaid(project: ProjectIR) -> str
```

- **Visibilité** : `public`
- **Retour** : `str`
- **Source** : `docagent/generators/architecture.py#L94-L130`

Build a Mermaid sequenceDiagram illustrating a typical request flow.


> Signature : `def build_sequence_mermaid(project: ProjectIR) -> str`



| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `project` | `ProjectIR` | ✅ | `—` | Paramètre `project` (ProjectIR). |





---

### `build_er_mermaid` (`function`)

```python
def build_er_mermaid(project: ProjectIR) -> str | None
```

- **Visibilité** : `public`
- **Retour** : `str | None`
- **Source** : `docagent/generators/architecture.py#L133-L151`

Build a Mermaid erDiagram when data schemas/models are present.


> Signature : `def build_er_mermaid(project: ProjectIR) -> str | None`



| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `project` | `ProjectIR` | ✅ | `—` | Paramètre `project` (ProjectIR). |





---

### `infer_conventions` (`function`)

```python
def infer_conventions(project: ProjectIR, lang: str = 'fr') -> list[str]
```

- **Visibilité** : `public`
- **Retour** : `list[str]`
- **Source** : `docagent/generators/architecture.py#L154-L181`

Deterministically infer architectural conventions from the ProjectIR.


> Signature : `def infer_conventions(project: ProjectIR, lang: str = 'fr') -> list[str]`



| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `project` | `ProjectIR` | ✅ | `—` | Paramètre `project` (ProjectIR). |
| `lang` | `str` | ❌ | `'fr'` | Paramètre `lang` (str). |





---

### `generate_architecture_doc` (`function`)

```python
def generate_architecture_doc(project: ProjectIR, output_path: Path, provider: LLMProvider | None = None, lang: str = 'fr', dry_run: bool = False) -> str
```

- **Visibilité** : `public`
- **Retour** : `str`
- **Source** : `docagent/generators/architecture.py#L184-L286`

Generate `docs/ARCHITECTURE.md` with layers, Mermaid diagrams, and conventions.


> Signature : `def generate_architecture_doc(project: ProjectIR, output_path: Path, provider: LLMProvider | None = None, lang: str = 'fr', dry_run: bool = False) -> str`



| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `project` | `ProjectIR` | ✅ | `—` | Paramètre `project` (ProjectIR). |
| `output_path` | `Path` | ✅ | `—` | Paramètre `output_path` (Path). |
| `provider` | `LLMProvider | None` | ❌ | `None` | Paramètre `provider` (LLMProvider | None). |
| `lang` | `str` | ❌ | `'fr'` | Paramètre `lang` (str). |
| `dry_run` | `bool` | ❌ | `False` | Paramètre `dry_run` (bool). |





---

