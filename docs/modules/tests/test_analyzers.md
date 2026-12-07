# tests.test_analyzers

> **Chemin** : `tests/test_analyzers.py` · **Langage** : `python` · **Couche** : `unknown` · **LOC** : 181

## Aperçu

Unit tests for Python, TypeScript/JavaScript, Go, and Java analyzers.


**Concepts clés** : layer:unknown · language:python



## Dépendances

| Cible | Type | Symboles | Portée |
|---|---|---|---|
| `__future__` | `from_import` | annotations | external |
| `docagent.analyzers.registry` | `from_import` | AnalyzerRegistry | external |
| `docagent.ir.models` | `from_import` | Language, LayerKind, SymbolKind, Visibility | external |
| `docagent.scanner.scanner` | `from_import` | ScannedFile, compute_sha256 | external |
| `pathlib` | `from_import` | Path | external |





## Symboles



### `_make_scanned` (`function`)

```python
def _make_scanned(tmp_path: Path, rel_path: str, content: str, language: Language) -> ScannedFile
```

- **Visibilité** : `protected`
- **Retour** : `ScannedFile`
- **Source** : `tests/test_analyzers.py#L12-L22`

Symbole `_make_scanned` (function).


> Signature : `def _make_scanned(tmp_path: Path, rel_path: str, content: str, language: Language) -> ScannedFile`



| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `tmp_path` | `Path` | ✅ | `—` | Paramètre `tmp_path` (Path). |
| `rel_path` | `str` | ✅ | `—` | Paramètre `rel_path` (str). |
| `content` | `str` | ✅ | `—` | Paramètre `content` (str). |
| `language` | `Language` | ✅ | `—` | Paramètre `language` (Language). |





---

### `test_python_analyzer_extracts_symbols_schemas_and_deps` (`function`)

```python
def test_python_analyzer_extracts_symbols_schemas_and_deps(tmp_path: Path) -> None
```

- **Visibilité** : `public`
- **Retour** : `None`
- **Source** : `tests/test_analyzers.py#L25-L72`

PythonAnalyzer extracts functions, Pydantic models, docstrings, and imports.


> Signature : `def test_python_analyzer_extracts_symbols_schemas_and_deps(tmp_path: Path) -> None`



| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `tmp_path` | `Path` | ✅ | `—` | Paramètre `tmp_path` (Path). |





---

### `test_python_analyzer_syntax_error_tolerance` (`function`)

```python
def test_python_analyzer_syntax_error_tolerance(tmp_path: Path) -> None
```

- **Visibilité** : `public`
- **Retour** : `None`
- **Source** : `tests/test_analyzers.py#L75-L82`

Broken Python files fall back to tree-sitter and never crash.


> Signature : `def test_python_analyzer_syntax_error_tolerance(tmp_path: Path) -> None`



| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `tmp_path` | `Path` | ✅ | `—` | Paramètre `tmp_path` (Path). |





---

### `test_typescript_analyzer_extracts_interfaces_classes_and_functions` (`function`)

```python
def test_typescript_analyzer_extracts_interfaces_classes_and_functions(tmp_path: Path) -> None
```

- **Visibilité** : `public`
- **Retour** : `None`
- **Source** : `tests/test_analyzers.py#L85-L116`

TypeScriptJavaScriptAnalyzer parses TS interfaces, classes, and exported functions.


> Signature : `def test_typescript_analyzer_extracts_interfaces_classes_and_functions(tmp_path: Path) -> None`



| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `tmp_path` | `Path` | ✅ | `—` | Paramètre `tmp_path` (Path). |





---

### `test_go_analyzer_extracts_structs_and_methods` (`function`)

```python
def test_go_analyzer_extracts_structs_and_methods(tmp_path: Path) -> None
```

- **Visibilité** : `public`
- **Retour** : `None`
- **Source** : `tests/test_analyzers.py#L119-L154`

GoAnalyzer extracts structs, functions, receiver methods, and visibility.


> Signature : `def test_go_analyzer_extracts_structs_and_methods(tmp_path: Path) -> None`



| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `tmp_path` | `Path` | ✅ | `—` | Paramètre `tmp_path` (Path). |





---

### `test_java_analyzer_extracts_classes_annotations_and_methods` (`function`)

```python
def test_java_analyzer_extracts_classes_annotations_and_methods(tmp_path: Path) -> None
```

- **Visibilité** : `public`
- **Retour** : `None`
- **Source** : `tests/test_analyzers.py#L157-L181`

JavaAnalyzer extracts annotated classes, methods, and DTO fields.


> Signature : `def test_java_analyzer_extracts_classes_annotations_and_methods(tmp_path: Path) -> None`



| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `tmp_path` | `Path` | ✅ | `—` | Paramètre `tmp_path` (Path). |





---

