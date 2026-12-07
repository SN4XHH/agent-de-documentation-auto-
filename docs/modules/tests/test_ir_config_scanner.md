# tests.test_ir_config_scanner

> **Chemin** : `tests/test_ir_config_scanner.py` · **Langage** : `python` · **Couche** : `domain` · **LOC** : 127

## Aperçu

Unit tests for IR models, config loading, and repository scanner.


**Concepts clés** : layer:domain · language:python



## Dépendances

| Cible | Type | Symboles | Portée |
|---|---|---|---|
| `__future__` | `from_import` | annotations | external |
| `docagent.config` | `from_import` | load_config, render_default_config_yaml | external |
| `docagent.ir.models` | `from_import` | EndpointIR, FrameworkKind, HttpMethod, Language, LayerKind, ModuleIR, ProjectIR, SourceLocation, SymbolIR, SymbolKind | external |
| `docagent.scanner.scanner` | `from_import` | RepositoryScanner | external |
| `pathlib` | `from_import` | Path | external |





## Symboles



### `test_default_config_and_env_overrides` (`function`)

```python
def test_default_config_and_env_overrides(tmp_path: Path, monkeypatch: object) -> None
```

- **Visibilité** : `public`
- **Retour** : `None`
- **Source** : `tests/test_ir_config_scanner.py#L23-L39`

load_config reads docagent.yaml and applies environment overrides.


> Signature : `def test_default_config_and_env_overrides(tmp_path: Path, monkeypatch: object) -> None`



| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `tmp_path` | `Path` | ✅ | `—` | Paramètre `tmp_path` (Path). |
| `monkeypatch` | `object` | ✅ | `—` | Paramètre `monkeypatch` (object). |





---

### `test_scanner_respects_gitignore_and_docagentignore` (`function`)

```python
def test_scanner_respects_gitignore_and_docagentignore(tmp_path: Path) -> None
```

- **Visibilité** : `public`
- **Retour** : `None`
- **Source** : `tests/test_ir_config_scanner.py#L42-L62`

RepositoryScanner excludes ignored files, binary files, and unknown extensions.


> Signature : `def test_scanner_respects_gitignore_and_docagentignore(tmp_path: Path) -> None`



| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `tmp_path` | `Path` | ✅ | `—` | Paramètre `tmp_path` (Path). |





---

### `test_project_ir_deterministic_sorting` (`function`)

```python
def test_project_ir_deterministic_sorting() -> None
```

- **Visibilité** : `public`
- **Retour** : `None`
- **Source** : `tests/test_ir_config_scanner.py#L65-L127`

ProjectIR.sort_deterministic sorts modules, symbols, endpoints, and layers.


> Signature : `def test_project_ir_deterministic_sorting() -> None`






---

