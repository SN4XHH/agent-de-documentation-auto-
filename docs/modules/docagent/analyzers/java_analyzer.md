# docagent.analyzers.java_analyzer

> **Chemin** : `docagent/analyzers/java_analyzer.py` · **Langage** : `python` · **Couche** : `unknown` · **LOC** : 255

## Aperçu

Java static analyzer powered by tree-sitter-java.


**Concepts clés** : layer:unknown · language:python



## Dépendances

| Cible | Type | Symboles | Portée |
|---|---|---|---|
| `__future__` | `from_import` | annotations | external |
| `docagent.analyzers.base` | `from_import` | BaseAnalyzer, infer_layer, module_name_from_path | external |
| `docagent.analyzers.treesitter_utils` | `from_import` | extract_preceding_comments, make_parser, node_text | external |
| `docagent.ir.models` | `from_import` | DependencyIR, FieldIR, Language, ModuleIR, ParameterIR, SchemaIR, SourceLocation, SymbolIR, SymbolKind, Visibility | external |
| `docagent.scanner.scanner` | `from_import` | ScannedFile | external |
| `tree_sitter` | `from_import` | Node | external |
| `tree_sitter_java` | `import` | tsjava | external |




## Schémas & Modèles


### `JavaAnalyzer` (`sqlalchemy`)


Static analyzer for Java source files using tree-sitter-java.






## Symboles



### `_java_visibility` (`function`)

```python
def _java_visibility(modifiers_text: str) -> Visibility
```

- **Visibilité** : `protected`
- **Retour** : `Visibility`
- **Source** : `docagent/analyzers/java_analyzer.py#L29-L37`

Infer Java visibility from modifier keywords.


> Signature : `def _java_visibility(modifiers_text: str) -> Visibility`



| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `modifiers_text` | `str` | ✅ | `—` | Paramètre `modifiers_text` (str). |





---

### `_extract_annotations` (`function`)

```python
def _extract_annotations(node: Node, source_bytes: bytes) -> list[str]
```

- **Visibilité** : `protected`
- **Retour** : `list[str]`
- **Source** : `docagent/analyzers/java_analyzer.py#L40-L48`

Extract Java annotations from a declaration's modifiers node.


> Signature : `def _extract_annotations(node: Node, source_bytes: bytes) -> list[str]`



| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `node` | `Node` | ✅ | `—` | Paramètre `node` (Node). |
| `source_bytes` | `bytes` | ✅ | `—` | Paramètre `source_bytes` (bytes). |





---

### `JavaAnalyzer` (`class`)

```python
class JavaAnalyzer(BaseAnalyzer)
```

- **Visibilité** : `public`

- **Source** : `docagent/analyzers/java_analyzer.py#L51-L255`

Static analyzer for Java source files using tree-sitter-java.


> Signature : `class JavaAnalyzer(BaseAnalyzer)`





#### `JavaAnalyzer.__init__` (`method`)

```python
def __init__() -> None
```

- **Retour** : `None`
Initialize tree-sitter parser for Java.



#### `JavaAnalyzer.analyze_source` (`method`)

```python
def analyze_source(source: str, file_info: ScannedFile) -> ModuleIR
```

- **Retour** : `ModuleIR`
Parse Java source into a ModuleIR.


| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `source` | `str` | ✅ | `—` | Paramètre `source`. |
| `file_info` | `ScannedFile` | ✅ | `—` | Paramètre `file_info`. |



#### `JavaAnalyzer._extract_type` (`method`)

```python
def _extract_type(node: Node, source_bytes: bytes, rel_path: str) -> tuple[SymbolIR | None, SchemaIR | None]
```

- **Retour** : `tuple[SymbolIR | None, SchemaIR | None]`
Extract Java class, interface, enum, or record.


| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `node` | `Node` | ✅ | `—` | Paramètre `node`. |
| `source_bytes` | `bytes` | ✅ | `—` | Paramètre `source_bytes`. |
| `rel_path` | `str` | ✅ | `—` | Paramètre `rel_path`. |



#### `JavaAnalyzer._extract_method` (`method`)

```python
def _extract_method(node: Node, source_bytes: bytes, rel_path: str, class_name: str) -> SymbolIR | None
```

- **Retour** : `SymbolIR | None`
Extract a Java method declaration.


| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `node` | `Node` | ✅ | `—` | Paramètre `node`. |
| `source_bytes` | `bytes` | ✅ | `—` | Paramètre `source_bytes`. |
| `rel_path` | `str` | ✅ | `—` | Paramètre `rel_path`. |
| `class_name` | `str` | ✅ | `—` | Paramètre `class_name`. |



#### `JavaAnalyzer._extract_params` (`method`)

```python
def _extract_params(params_node: Node | None, source_bytes: bytes) -> list[ParameterIR]
```

- **Retour** : `list[ParameterIR]`
Extract Java formal parameters.


| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `params_node` | `Node | None` | ✅ | `—` | Paramètre `params_node`. |
| `source_bytes` | `bytes` | ✅ | `—` | Paramètre `source_bytes`. |




---

