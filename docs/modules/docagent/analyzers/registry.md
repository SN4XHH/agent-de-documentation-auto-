# docagent.analyzers.registry

> **Chemin** : `docagent/analyzers/registry.py` · **Langage** : `python` · **Couche** : `unknown` · **LOC** : 42

## Aperçu

Analyzer registry dispatching scanned files to language-specific analyzers.


**Concepts clés** : layer:unknown · language:python



## Dépendances

| Cible | Type | Symboles | Portée |
|---|---|---|---|
| `__future__` | `from_import` | annotations | external |
| `docagent.analyzers.base` | `from_import` | BaseAnalyzer | external |
| `docagent.analyzers.go_analyzer` | `from_import` | GoAnalyzer | external |
| `docagent.analyzers.java_analyzer` | `from_import` | JavaAnalyzer | external |
| `docagent.analyzers.python_analyzer` | `from_import` | PythonAnalyzer | external |
| `docagent.analyzers.ts_js_analyzer` | `from_import` | TypeScriptJavaScriptAnalyzer | external |
| `docagent.ir.models` | `from_import` | Language, ModuleIR | external |
| `docagent.scanner.scanner` | `from_import` | ScannedFile | external |





## Symboles



### `AnalyzerRegistry` (`class`)

```python
class AnalyzerRegistry
```

- **Visibilité** : `public`

- **Source** : `docagent/analyzers/registry.py#L14-L42`

Registry mapping each supported Language to its BaseAnalyzer instance.


> Signature : `class AnalyzerRegistry`





#### `AnalyzerRegistry.__init__` (`method`)

```python
def __init__() -> None
```

- **Retour** : `None`
Instantiate default analyzers for Python, TypeScript, JavaScript, Go, and Java.



#### `AnalyzerRegistry.get` (`method`)

```python
def get(language: Language) -> BaseAnalyzer | None
```

- **Retour** : `BaseAnalyzer | None`
Return the analyzer registered for `language`, if any.


| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `language` | `Language` | ✅ | `—` | Paramètre `language`. |



#### `AnalyzerRegistry.analyze` (`method`)

```python
def analyze(file_info: ScannedFile) -> ModuleIR
```

- **Retour** : `ModuleIR`
Analyze a single scanned file using its matching language analyzer.


| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `file_info` | `ScannedFile` | ✅ | `—` | Paramètre `file_info`. |



#### `AnalyzerRegistry.analyze_many` (`method`)

```python
def analyze_many(files: list[ScannedFile]) -> list[ModuleIR]
```

- **Retour** : `list[ModuleIR]`
Analyze all scanned files in deterministic path order.


| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `files` | `list[ScannedFile]` | ✅ | `—` | Paramètre `files`. |




---

