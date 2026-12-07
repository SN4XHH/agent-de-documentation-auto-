# docagent.analyzers.base

> **Chemin** : `docagent/analyzers/base.py` · **Langage** : `python` · **Couche** : `unknown` · **LOC** : 84

## Aperçu

Base analyzer interface and shared architectural layer heuristics.


**Concepts clés** : layer:unknown · language:python



## Dépendances

| Cible | Type | Symboles | Portée |
|---|---|---|---|
| `__future__` | `from_import` | annotations | external |
| `abc` | `from_import` | ABC, abstractmethod | external |
| `docagent.ir.models` | `from_import` | Language, LayerKind, ModuleIR | external |
| `docagent.scanner.scanner` | `from_import` | ScannedFile | external |
| `pathlib` | `from_import` | Path | external |




## Schémas & Modèles


### `BaseAnalyzer` (`other`)


Abstract base class for language-specific static code analyzers.



| Champ | Type | Requis | Défaut |
|---|---|---|---|
| `language` | `Language` | ✅ | `—` |





## Symboles



### `infer_layer` (`function`)

```python
def infer_layer(relative_path: str) -> LayerKind
```

- **Visibilité** : `public`
- **Retour** : `LayerKind`
- **Source** : `docagent/analyzers/base.py#L12-L35`

Heuristically classify a module into an architectural layer from its path.


> Signature : `def infer_layer(relative_path: str) -> LayerKind`



| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `relative_path` | `str` | ✅ | `—` | Paramètre `relative_path` (str). |





---

### `module_name_from_path` (`function`)

```python
def module_name_from_path(relative_path: str) -> str
```

- **Visibilité** : `public`
- **Retour** : `str`
- **Source** : `docagent/analyzers/base.py#L38-L44`

Derive a clean dotted or slash-delimited module name from a relative POSIX path.


> Signature : `def module_name_from_path(relative_path: str) -> str`



| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `relative_path` | `str` | ✅ | `—` | Paramètre `relative_path` (str). |





---

### `BaseAnalyzer` (`class`)

```python
class BaseAnalyzer(ABC)
```

- **Visibilité** : `public`

- **Source** : `docagent/analyzers/base.py#L47-L84`

Abstract base class for language-specific static code analyzers.


> Signature : `class BaseAnalyzer(ABC)`





#### `BaseAnalyzer.language` (`property`)

```python
language: Language
```

- **Retour** : `Language`
Membre `BaseAnalyzer.language`.



#### `BaseAnalyzer.analyze_source` (`method`)

```python
def analyze_source(source: str, file_info: ScannedFile) -> ModuleIR
```

- **Retour** : `ModuleIR`
Analyze source text for a scanned file and return a ModuleIR.


| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `source` | `str` | ✅ | `—` | Paramètre `source`. |
| `file_info` | `ScannedFile` | ✅ | `—` | Paramètre `file_info`. |



#### `BaseAnalyzer.analyze_file` (`method`)

```python
def analyze_file(file_info: ScannedFile) -> ModuleIR
```

- **Retour** : `ModuleIR`
Read and analyze a file, guaranteeing error tolerance on malformed inputs.


| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `file_info` | `ScannedFile` | ✅ | `—` | Paramètre `file_info`. |




---

