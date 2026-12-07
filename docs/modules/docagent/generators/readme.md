# docagent.generators.readme

> **Chemin** : `docagent/generators/readme.py` · **Langage** : `python` · **Couche** : `unknown` · **LOC** : 187

## Aperçu

Non-destructive README.md generator preserving manual sections byte-for-byte.


**Concepts clés** : layer:unknown · language:python



## Dépendances

| Cible | Type | Symboles | Portée |
|---|---|---|---|
| `__future__` | `from_import` | annotations | external |
| `docagent.generators.module_docs` | `from_import` | module_doc_relative_path | external |
| `docagent.ir.models` | `from_import` | ProjectIR | external |
| `docagent.llm.base` | `from_import` | LLMProvider | external |
| `docagent.llm.prompt_loader` | `from_import` | load_prompt | external |
| `docagent.llm.schemas` | `from_import` | ReadmeDraft | external |
| `json` | `import` | json | external |
| `pathlib` | `from_import` | Path | external |
| `re` | `import` | re | external |





## Symboles



### `_MARKER_RE` (`constant`)

```python
_MARKER_RE
```

- **Visibilité** : `protected`

- **Source** : `docagent/generators/readme.py#L15-L18`

Symbole `_MARKER_RE` (constant).


> Signature : `_MARKER_RE`






---

### `_render_project_structure` (`function`)

```python
def _render_project_structure(project: ProjectIR) -> str
```

- **Visibilité** : `protected`
- **Retour** : `str`
- **Source** : `docagent/generators/readme.py#L21-L31`

Render a deterministic project tree and module documentation index.


> Signature : `def _render_project_structure(project: ProjectIR) -> str`



| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `project` | `ProjectIR` | ✅ | `—` | Paramètre `project` (ProjectIR). |





---

### `_render_api_section` (`function`)

```python
def _render_api_section(project: ProjectIR, lang: str) -> str
```

- **Visibilité** : `protected`
- **Retour** : `str`
- **Source** : `docagent/generators/readme.py#L34-L51`

Render an API summary table linking to docs/api/README.md and openapi.yaml.


> Signature : `def _render_api_section(project: ProjectIR, lang: str) -> str`



| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `project` | `ProjectIR` | ✅ | `—` | Paramètre `project` (ProjectIR). |
| `lang` | `str` | ✅ | `—` | Paramètre `lang` (str). |





---

### `build_readme_sections` (`function`)

```python
def build_readme_sections(project: ProjectIR, provider: LLMProvider | None = None, lang: str = 'fr') -> dict[str, str]
```

- **Visibilité** : `public`
- **Retour** : `dict[str, str]`
- **Source** : `docagent/generators/readme.py#L54-L126`

Generate structured content for every managed README section.


> Signature : `def build_readme_sections(project: ProjectIR, provider: LLMProvider | None = None, lang: str = 'fr') -> dict[str, str]`



| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `project` | `ProjectIR` | ✅ | `—` | Paramètre `project` (ProjectIR). |
| `provider` | `LLMProvider | None` | ❌ | `None` | Paramètre `provider` (LLMProvider | None). |
| `lang` | `str` | ❌ | `'fr'` | Paramètre `lang` (str). |





---

### `render_new_readme` (`function`)

```python
def render_new_readme(project_name: str, sections: dict[str, str], lang: str = 'fr') -> str
```

- **Visibilité** : `public`
- **Retour** : `str`
- **Source** : `docagent/generators/readme.py#L129-L144`

Create a complete initial README.md with the 6 standard DocAgent-managed sections.


> Signature : `def render_new_readme(project_name: str, sections: dict[str, str], lang: str = 'fr') -> str`



| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `project_name` | `str` | ✅ | `—` | Paramètre `project_name` (str). |
| `sections` | `dict[str, str]` | ✅ | `—` | Paramètre `sections` (dict[str, str]). |
| `lang` | `str` | ❌ | `'fr'` | Paramètre `lang` (str). |





---

### `merge_readme_preserving_manual` (`function`)

```python
def merge_readme_preserving_manual(existing_content: str, sections: dict[str, str]) -> str
```

- **Visibilité** : `public`
- **Retour** : `str`
- **Source** : `docagent/generators/readme.py#L147-L166`

Rewrite only content between `docagent:start/end` markers, preserving every other byte.


> Signature : `def merge_readme_preserving_manual(existing_content: str, sections: dict[str, str]) -> str`



| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `existing_content` | `str` | ✅ | `—` | Paramètre `existing_content` (str). |
| `sections` | `dict[str, str]` | ✅ | `—` | Paramètre `sections` (dict[str, str]). |





---

### `generate_readme` (`function`)

```python
def generate_readme(project: ProjectIR, readme_path: Path, provider: LLMProvider | None = None, lang: str = 'fr', dry_run: bool = False) -> str
```

- **Visibilité** : `public`
- **Retour** : `str`
- **Source** : `docagent/generators/readme.py#L169-L187`

Update README.md non-destructively or create it if missing.


> Signature : `def generate_readme(project: ProjectIR, readme_path: Path, provider: LLMProvider | None = None, lang: str = 'fr', dry_run: bool = False) -> str`



| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `project` | `ProjectIR` | ✅ | `—` | Paramètre `project` (ProjectIR). |
| `readme_path` | `Path` | ✅ | `—` | Paramètre `readme_path` (Path). |
| `provider` | `LLMProvider | None` | ❌ | `None` | Paramètre `provider` (LLMProvider | None). |
| `lang` | `str` | ❌ | `'fr'` | Paramètre `lang` (str). |
| `dry_run` | `bool` | ❌ | `False` | Paramètre `dry_run` (bool). |





---

