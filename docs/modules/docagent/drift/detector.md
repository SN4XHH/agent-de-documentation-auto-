# docagent.drift.detector

> **Chemin** : `docagent/drift/detector.py` · **Langage** : `python` · **Couche** : `unknown` · **LOC** : 367

## Aperçu

Code-to-documentation drift detector producing structured JSON and Rich reports.


**Concepts clés** : layer:unknown · language:python



## Dépendances

| Cible | Type | Symboles | Portée |
|---|---|---|---|
| `__future__` | `from_import` | annotations | external |
| `datetime` | `from_import` | UTC, datetime | external |
| `docagent.config` | `from_import` | DriftConfig, OutputConfig | external |
| `docagent.generators.module_docs` | `from_import` | module_doc_relative_path | external |
| `docagent.ir.models` | `from_import` | ProjectIR, SymbolIR, Visibility | external |
| `enum` | `from_import` | StrEnum | external |
| `pathlib` | `from_import` | Path | external |
| `pydantic` | `from_import` | BaseModel, Field | external |
| `re` | `import` | re | external |
| `typing` | `from_import` | Literal | external |
| `yaml` | `import` | yaml | external |




## Schémas & Modèles


### `DriftCategory` (`enum`)


Supported drift issue categories.



Valeurs : UNDOCUMENTED_SYMBOL='undocumented_symbol', MISSING_MODULE_DOC='missing_module_doc', STALE_PARAMETER='stale_parameter', MISSING_PARAMETER='missing_parameter', TYPE_MISMATCH='type_mismatch', MISSING_ENDPOINT='missing_endpoint', STALE_ENDPOINT='stale_endpoint', BROKEN_LINK='broken_link', MISSING_DOCSTRING='missing_docstring'


### `DriftIssue` (`pydantic`)


Single detected discrepancy between source code IR and generated/manual documentation.



| Champ | Type | Requis | Défaut |
|---|---|---|---|
| `severity` | `DriftSeverity` | ✅ | `—` |
| `category` | `DriftCategory` | ✅ | `—` |
| `target` | `str` | ✅ | `—` |
| `doc_file` | `str | None` | ❌ | `None` |
| `message` | `str` | ✅ | `—` |



### `DriftReport` (`pydantic`)


Complete deterministic drift report written to `docs/.docagent/drift-report.json`.



| Champ | Type | Requis | Défaut |
|---|---|---|---|
| `project_name` | `str` | ✅ | `—` |
| `generated_at` | `str` | ✅ | `—` |
| `error_count` | `int` | ❌ | `0` |
| `warning_count` | `int` | ❌ | `0` |
| `info_count` | `int` | ❌ | `0` |
| `issues` | `list[DriftIssue]` | ❌ | `Field(default_factory=list)` |





## Symboles



### `DriftCategory` (`enum`)

```python
class DriftCategory(StrEnum)
```

- **Visibilité** : `public`

- **Source** : `docagent/drift/detector.py#L21-L32`

Supported drift issue categories.


> Signature : `class DriftCategory(StrEnum)`






---

### `DriftIssue` (`class`)

```python
class DriftIssue(BaseModel)
```

- **Visibilité** : `public`

- **Source** : `docagent/drift/detector.py#L35-L42`

Single detected discrepancy between source code IR and generated/manual documentation.


> Signature : `class DriftIssue(BaseModel)`





#### `DriftIssue.severity` (`property`)

```python
severity: DriftSeverity
```

- **Retour** : `DriftSeverity`
Membre `DriftIssue.severity`.



#### `DriftIssue.category` (`property`)

```python
category: DriftCategory
```

- **Retour** : `DriftCategory`
Membre `DriftIssue.category`.



#### `DriftIssue.target` (`property`)

```python
target: str
```

- **Retour** : `str`
Membre `DriftIssue.target`.



#### `DriftIssue.doc_file` (`property`)

```python
doc_file: str | None = None
```

- **Retour** : `str | None`
Membre `DriftIssue.doc_file`.



#### `DriftIssue.message` (`property`)

```python
message: str
```

- **Retour** : `str`
Membre `DriftIssue.message`.




---

### `DriftReport` (`class`)

```python
class DriftReport(BaseModel)
```

- **Visibilité** : `public`

- **Source** : `docagent/drift/detector.py#L45-L59`

Complete deterministic drift report written to `docs/.docagent/drift-report.json`.


> Signature : `class DriftReport(BaseModel)`





#### `DriftReport.project_name` (`property`)

```python
project_name: str
```

- **Retour** : `str`
Membre `DriftReport.project_name`.



#### `DriftReport.generated_at` (`property`)

```python
generated_at: str
```

- **Retour** : `str`
Membre `DriftReport.generated_at`.



#### `DriftReport.error_count` (`property`)

```python
error_count: int = 0
```

- **Retour** : `int`
Membre `DriftReport.error_count`.



#### `DriftReport.warning_count` (`property`)

```python
warning_count: int = 0
```

- **Retour** : `int`
Membre `DriftReport.warning_count`.



#### `DriftReport.info_count` (`property`)

```python
info_count: int = 0
```

- **Retour** : `int`
Membre `DriftReport.info_count`.



#### `DriftReport.issues` (`property`)

```python
issues: list[DriftIssue] = Field(default_factory=list)
```

- **Retour** : `list[DriftIssue]`
Membre `DriftReport.issues`.



#### `DriftReport.has_failure` (`method`)

```python
def has_failure(fail_on_error: bool = True, fail_on_warning: bool = False) -> bool
```

- **Retour** : `bool`
Return True when the report should fail CI (`docagent check` exit code 1).


| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `fail_on_error` | `bool` | ❌ | `True` | Paramètre `fail_on_error`. |
| `fail_on_warning` | `bool` | ❌ | `False` | Paramètre `fail_on_warning`. |




---

### `_SYM_HEADING_RE` (`constant`)

```python
_SYM_HEADING_RE
```

- **Visibilité** : `protected`

- **Source** : `docagent/drift/detector.py#L62-L62`

Symbole `_SYM_HEADING_RE` (constant).


> Signature : `_SYM_HEADING_RE`






---

### `_PARAM_ROW_RE` (`constant`)

```python
_PARAM_ROW_RE
```

- **Visibilité** : `protected`

- **Source** : `docagent/drift/detector.py#L63-L63`

Symbole `_PARAM_ROW_RE` (constant).


> Signature : `_PARAM_ROW_RE`






---

### `_RETURNS_RE` (`constant`)

```python
_RETURNS_RE
```

- **Visibilité** : `protected`

- **Source** : `docagent/drift/detector.py#L64-L64`

Symbole `_RETURNS_RE` (constant).


> Signature : `_RETURNS_RE`






---

### `_MD_LINK_RE` (`constant`)

```python
_MD_LINK_RE
```

- **Visibilité** : `protected`

- **Source** : `docagent/drift/detector.py#L65-L65`

Symbole `_MD_LINK_RE` (constant).


> Signature : `_MD_LINK_RE`






---

### `_parse_documented_symbols` (`function`)

```python
def _parse_documented_symbols(markdown: str) -> dict[str, tuple[dict[str, str], str | None]]
```

- **Visibilité** : `protected`
- **Retour** : `dict[str, tuple[dict[str, str], str | None]]`
- **Source** : `docagent/drift/detector.py#L68-L115`

Parse symbol sections, their parameter tables, and return types from module Markdown.


> Signature : `def _parse_documented_symbols(markdown: str) -> dict[str, tuple[dict[str, str], str | None]]`



| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `markdown` | `str` | ✅ | `—` | Paramètre `markdown` (str). |





---

### `_flatten_symbols` (`function`)

```python
def _flatten_symbols(symbols: list[SymbolIR]) -> list[SymbolIR]
```

- **Visibilité** : `protected`
- **Retour** : `list[SymbolIR]`
- **Source** : `docagent/drift/detector.py#L118-L124`

Flatten top-level and nested symbols deterministically.


> Signature : `def _flatten_symbols(symbols: list[SymbolIR]) -> list[SymbolIR]`



| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `symbols` | `list[SymbolIR]` | ✅ | `—` | Paramètre `symbols` (list[SymbolIR]). |





---

### `DriftDetector` (`class`)

```python
class DriftDetector
```

- **Visibilité** : `public`

- **Source** : `docagent/drift/detector.py#L127-L367`

Detects synchronization drift between `ProjectIR` and on-disk documentation.


> Signature : `class DriftDetector`





#### `DriftDetector.__init__` (`method`)

```python
def __init__(root: Path, output_config: OutputConfig | None = None, drift_config: DriftConfig | None = None) -> None
```

- **Retour** : `None`
Initialize the drift detector for a repository root.


| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `root` | `Path` | ✅ | `—` | Paramètre `root`. |
| `output_config` | `OutputConfig | None` | ❌ | `None` | Paramètre `output_config`. |
| `drift_config` | `DriftConfig | None` | ❌ | `None` | Paramètre `drift_config`. |



#### `DriftDetector.detect` (`method`)

```python
def detect(project: ProjectIR, write_report: bool = True) -> DriftReport
```

- **Retour** : `DriftReport`
Analyze code vs documentation drift and optionally persist JSON report.


| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `project` | `ProjectIR` | ✅ | `—` | Paramètre `project`. |
| `write_report` | `bool` | ❌ | `True` | Paramètre `write_report`. |



#### `DriftDetector._check_modules` (`method`)

```python
def _check_modules(project: ProjectIR, issues: list[DriftIssue]) -> None
```

- **Retour** : `None`
Check module Markdown coverage, symbols, parameters, and types.


| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `project` | `ProjectIR` | ✅ | `—` | Paramètre `project`. |
| `issues` | `list[DriftIssue]` | ✅ | `—` | Paramètre `issues`. |



#### `DriftDetector._check_openapi` (`method`)

```python
def _check_openapi(project: ProjectIR, issues: list[DriftIssue]) -> None
```

- **Retour** : `None`
Compare ProjectIR.endpoints against `docs/api/openapi.yaml`.


| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `project` | `ProjectIR` | ✅ | `—` | Paramètre `project`. |
| `issues` | `list[DriftIssue]` | ✅ | `—` | Paramètre `issues`. |



#### `DriftDetector._check_broken_links` (`method`)

```python
def _check_broken_links(issues: list[DriftIssue]) -> None
```

- **Retour** : `None`
Verify relative Markdown links across README.md and docs/**/*.md.


| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `issues` | `list[DriftIssue]` | ✅ | `—` | Paramètre `issues`. |




---

