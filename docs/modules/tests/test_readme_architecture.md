# tests.test_readme_architecture

> **Chemin** : `tests/test_readme_architecture.py` · **Langage** : `python` · **Couche** : `unknown` · **LOC** : 109

## Aperçu

Tests for non-destructive README updates and Mermaid architecture generation.


**Concepts clés** : layer:unknown · language:python



## Dépendances

| Cible | Type | Symboles | Portée |
|---|---|---|---|
| `__future__` | `from_import` | annotations | external |
| `docagent.analyzers.registry` | `from_import` | AnalyzerRegistry | external |
| `docagent.generators.architecture` | `from_import` | generate_architecture_doc | external |
| `docagent.generators.readme` | `from_import` | generate_readme | external |
| `docagent.ir.models` | `from_import` | Language, LayerKind, ProjectIR | external |
| `docagent.llm.providers` | `from_import` | MockLLMProvider | external |
| `docagent.scanner.scanner` | `from_import` | ScannedFile, compute_sha256 | external |
| `pathlib` | `from_import` | Path | external |





## Symboles



### `_build_layered_project` (`function`)

```python
def _build_layered_project(tmp_path: Path) -> ProjectIR
```

- **Visibilité** : `protected`
- **Retour** : `ProjectIR`
- **Source** : `tests/test_readme_architecture.py#L15-L59`

Symbole `_build_layered_project` (function).


> Signature : `def _build_layered_project(tmp_path: Path) -> ProjectIR`



| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `tmp_path` | `Path` | ✅ | `—` | Paramètre `tmp_path` (Path). |





---

### `test_readme_preserves_manual_sections_byte_for_byte` (`function`)

```python
def test_readme_preserves_manual_sections_byte_for_byte(tmp_path: Path) -> None
```

- **Visibilité** : `public`
- **Retour** : `None`
- **Source** : `tests/test_readme_architecture.py#L62-L84`

Manual text outside DocAgent markers must remain 100% intact across regenerations.


> Signature : `def test_readme_preserves_manual_sections_byte_for_byte(tmp_path: Path) -> None`



| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `tmp_path` | `Path` | ✅ | `—` | Paramètre `tmp_path` (Path). |





---

### `test_readme_created_with_six_sections_if_missing` (`function`)

```python
def test_readme_created_with_six_sections_if_missing(tmp_path: Path) -> None
```

- **Visibilité** : `public`
- **Retour** : `None`
- **Source** : `tests/test_readme_architecture.py#L87-L95`

When README.md does not exist, it is created with all 6 managed sections.


> Signature : `def test_readme_created_with_six_sections_if_missing(tmp_path: Path) -> None`



| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `tmp_path` | `Path` | ✅ | `—` | Paramètre `tmp_path` (Path). |





---

### `test_architecture_generates_mermaid_and_conventions` (`function`)

```python
def test_architecture_generates_mermaid_and_conventions(tmp_path: Path) -> None
```

- **Visibilité** : `public`
- **Retour** : `None`
- **Source** : `tests/test_readme_architecture.py#L98-L109`

Architecture generator emits component, sequence, and ER Mermaid diagrams.


> Signature : `def test_architecture_generates_mermaid_and_conventions(tmp_path: Path) -> None`



| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `tmp_path` | `Path` | ✅ | `—` | Paramètre `tmp_path` (Path). |





---

