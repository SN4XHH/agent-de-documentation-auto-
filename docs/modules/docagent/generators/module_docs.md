# docagent.generators.module_docs

> **Chemin** : `docagent/generators/module_docs.py` · **Langage** : `python` · **Couche** : `unknown` · **LOC** : 195

## Aperçu

Per-module Markdown documentation generator using IR + LLMProvider.


**Concepts clés** : layer:unknown · language:python



## Dépendances

| Cible | Type | Symboles | Portée |
|---|---|---|---|
| `__future__` | `from_import` | annotations | external |
| `dataclasses` | `from_import` | dataclass | external |
| `docagent.ir.models` | `from_import` | ModuleIR, SymbolIR | external |
| `docagent.llm.base` | `from_import` | LLMProvider, batch_modules_by_tokens | external |
| `docagent.llm.prompt_loader` | `from_import` | load_prompt | external |
| `docagent.llm.schemas` | `from_import` | ModuleDocDraft, SymbolDocDraft | external |
| `jinja2` | `from_import` | Environment, FileSystemLoader | external |
| `json` | `import` | json | external |
| `pathlib` | `from_import` | Path | external |
| `typing` | `from_import` | Any | external |




## Schémas & Modèles


### `_RenderedSymbol` (`dataclass`)


Internal template view model for a symbol and its children.



| Champ | Type | Requis | Défaut |
|---|---|---|---|
| `qualified_name` | `str` | ✅ | `—` |
| `kind` | `Any` | ✅ | `—` |
| `signature` | `str` | ✅ | `—` |
| `visibility` | `Any` | ✅ | `—` |
| `return_type` | `str | None` | ❌ | `—` |
| `location` | `Any` | ✅ | `—` |
| `summary` | `str` | ✅ | `—` |
| `usage_notes` | `str` | ✅ | `—` |
| `parameters` | `list[dict[str, Any]]` | ✅ | `—` |
| `children` | `list[_RenderedSymbol]` | ✅ | `—` |





## Symboles



### `_TEMPLATE_DIR` (`constant`)

```python
_TEMPLATE_DIR
```

- **Visibilité** : `protected`

- **Source** : `docagent/generators/module_docs.py#L17-L17`

Symbole `_TEMPLATE_DIR` (constant).


> Signature : `_TEMPLATE_DIR`






---

### `_RenderedSymbol` (`class`)

```python
class _RenderedSymbol
```

- **Visibilité** : `protected`

- **Source** : `docagent/generators/module_docs.py#L21-L33`

Internal template view model for a symbol and its children.


> Signature : `class _RenderedSymbol`





#### `_RenderedSymbol.qualified_name` (`property`)

```python
qualified_name: str
```

- **Retour** : `str`
Membre `_RenderedSymbol.qualified_name`.



#### `_RenderedSymbol.kind` (`property`)

```python
kind: Any
```

- **Retour** : `Any`
Membre `_RenderedSymbol.kind`.



#### `_RenderedSymbol.signature` (`property`)

```python
signature: str
```

- **Retour** : `str`
Membre `_RenderedSymbol.signature`.



#### `_RenderedSymbol.visibility` (`property`)

```python
visibility: Any
```

- **Retour** : `Any`
Membre `_RenderedSymbol.visibility`.



#### `_RenderedSymbol.return_type` (`property`)

```python
return_type: str | None
```

- **Retour** : `str | None`
Membre `_RenderedSymbol.return_type`.



#### `_RenderedSymbol.location` (`property`)

```python
location: Any
```

- **Retour** : `Any`
Membre `_RenderedSymbol.location`.



#### `_RenderedSymbol.summary` (`property`)

```python
summary: str
```

- **Retour** : `str`
Membre `_RenderedSymbol.summary`.



#### `_RenderedSymbol.usage_notes` (`property`)

```python
usage_notes: str
```

- **Retour** : `str`
Membre `_RenderedSymbol.usage_notes`.



#### `_RenderedSymbol.parameters` (`property`)

```python
parameters: list[dict[str, Any]]
```

- **Retour** : `list[dict[str, Any]]`
Membre `_RenderedSymbol.parameters`.



#### `_RenderedSymbol.children` (`property`)

```python
children: list[_RenderedSymbol]
```

- **Retour** : `list[_RenderedSymbol]`
Membre `_RenderedSymbol.children`.




---

### `module_doc_relative_path` (`function`)

```python
def module_doc_relative_path(module_path: str) -> str
```

- **Visibilité** : `public`
- **Retour** : `str`
- **Source** : `docagent/generators/module_docs.py#L36-L38`

Map a source module POSIX path to its Markdown path inside `docs/modules/`.


> Signature : `def module_doc_relative_path(module_path: str) -> str`



| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `module_path` | `str` | ✅ | `—` | Paramètre `module_path` (str). |





---

### `enrich_modules_with_llm` (`function`)

```python
def enrich_modules_with_llm(modules: list[ModuleIR], provider: LLMProvider, lang: str = 'fr', max_tokens_per_batch: int = 6000) -> dict[str, ModuleDocDraft]
```

- **Visibilité** : `public`
- **Retour** : `dict[str, ModuleDocDraft]`
- **Source** : `docagent/generators/module_docs.py#L41-L70`

Generate structured ModuleDocDraft objects using batched/module LLM calls.


> Signature : `def enrich_modules_with_llm(modules: list[ModuleIR], provider: LLMProvider, lang: str = 'fr', max_tokens_per_batch: int = 6000) -> dict[str, ModuleDocDraft]`



| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `modules` | `list[ModuleIR]` | ✅ | `—` | Paramètre `modules` (list[ModuleIR]). |
| `provider` | `LLMProvider` | ✅ | `—` | Paramètre `provider` (LLMProvider). |
| `lang` | `str` | ❌ | `'fr'` | Paramètre `lang` (str). |
| `max_tokens_per_batch` | `int` | ❌ | `6000` | Paramètre `max_tokens_per_batch` (int). |





---

### `_build_symbol_view` (`function`)

```python
def _build_symbol_view(sym: SymbolIR, draft_map: dict[str, SymbolDocDraft], lang: str) -> _RenderedSymbol
```

- **Visibilité** : `protected`
- **Retour** : `_RenderedSymbol`
- **Source** : `docagent/generators/module_docs.py#L73-L112`

Merge deterministic SymbolIR facts with LLM natural-language notes.


> Signature : `def _build_symbol_view(sym: SymbolIR, draft_map: dict[str, SymbolDocDraft], lang: str) -> _RenderedSymbol`



| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `sym` | `SymbolIR` | ✅ | `—` | Paramètre `sym` (SymbolIR). |
| `draft_map` | `dict[str, SymbolDocDraft]` | ✅ | `—` | Paramètre `draft_map` (dict[str, SymbolDocDraft]). |
| `lang` | `str` | ✅ | `—` | Paramètre `lang` (str). |





---

### `render_module_markdown` (`function`)

```python
def render_module_markdown(module: ModuleIR, draft: ModuleDocDraft | None = None, lang: str = 'fr') -> str
```

- **Visibilité** : `public`
- **Retour** : `str`
- **Source** : `docagent/generators/module_docs.py#L115-L172`

Render deterministic Markdown documentation for a single ModuleIR.


> Signature : `def render_module_markdown(module: ModuleIR, draft: ModuleDocDraft | None = None, lang: str = 'fr') -> str`



| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `module` | `ModuleIR` | ✅ | `—` | Paramètre `module` (ModuleIR). |
| `draft` | `ModuleDocDraft | None` | ❌ | `None` | Paramètre `draft` (ModuleDocDraft | None). |
| `lang` | `str` | ❌ | `'fr'` | Paramètre `lang` (str). |





---

### `generate_module_docs` (`function`)

```python
def generate_module_docs(modules: list[ModuleIR], output_dir: Path, drafts: dict[str, ModuleDocDraft] | None = None, lang: str = 'fr', dry_run: bool = False) -> dict[Path, str]
```

- **Visibilité** : `public`
- **Retour** : `dict[Path, str]`
- **Source** : `docagent/generators/module_docs.py#L175-L195`

Render and optionally write Markdown files for a list of ModuleIRs.


> Signature : `def generate_module_docs(modules: list[ModuleIR], output_dir: Path, drafts: dict[str, ModuleDocDraft] | None = None, lang: str = 'fr', dry_run: bool = False) -> dict[Path, str]`



| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `modules` | `list[ModuleIR]` | ✅ | `—` | Paramètre `modules` (list[ModuleIR]). |
| `output_dir` | `Path` | ✅ | `—` | Paramètre `output_dir` (Path). |
| `drafts` | `dict[str, ModuleDocDraft] | None` | ❌ | `None` | Paramètre `drafts` (dict[str, ModuleDocDraft] | None). |
| `lang` | `str` | ❌ | `'fr'` | Paramètre `lang` (str). |
| `dry_run` | `bool` | ❌ | `False` | Paramètre `dry_run` (bool). |





---

