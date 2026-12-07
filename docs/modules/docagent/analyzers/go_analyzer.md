# docagent.analyzers.go_analyzer

> **Chemin** : `docagent/analyzers/go_analyzer.py` · **Langage** : `python` · **Couche** : `unknown` · **LOC** : 270

## Aperçu

Go static analyzer powered by tree-sitter-go.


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
| `tree_sitter_go` | `import` | tsgo | external |




## Schémas & Modèles


### `GoAnalyzer` (`sqlalchemy`)


Static analyzer for Go source files using tree-sitter-go.






## Symboles



### `_go_visibility` (`function`)

```python
def _go_visibility(name: str) -> Visibility
```

- **Visibilité** : `protected`
- **Retour** : `Visibility`
- **Source** : `docagent/analyzers/go_analyzer.py#L29-L31`

Go exports identifiers starting with an uppercase letter.


> Signature : `def _go_visibility(name: str) -> Visibility`



| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `name` | `str` | ✅ | `—` | Paramètre `name` (str). |





---

### `GoAnalyzer` (`class`)

```python
class GoAnalyzer(BaseAnalyzer)
```

- **Visibilité** : `public`

- **Source** : `docagent/analyzers/go_analyzer.py#L34-L270`

Static analyzer for Go source files using tree-sitter-go.


> Signature : `class GoAnalyzer(BaseAnalyzer)`





#### `GoAnalyzer.__init__` (`method`)

```python
def __init__() -> None
```

- **Retour** : `None`
Initialize tree-sitter parser for Go.



#### `GoAnalyzer.analyze_source` (`method`)

```python
def analyze_source(source: str, file_info: ScannedFile) -> ModuleIR
```

- **Retour** : `ModuleIR`
Parse Go source into a ModuleIR.


| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `source` | `str` | ✅ | `—` | Paramètre `source`. |
| `file_info` | `ScannedFile` | ✅ | `—` | Paramètre `file_info`. |



#### `GoAnalyzer._extract_imports` (`method`)

```python
def _extract_imports(node: Node, source_bytes: bytes, rel_path: str) -> list[DependencyIR]
```

- **Retour** : `list[DependencyIR]`
Extract single or grouped Go import specifications.


| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `node` | `Node` | ✅ | `—` | Paramètre `node`. |
| `source_bytes` | `bytes` | ✅ | `—` | Paramètre `source_bytes`. |
| `rel_path` | `str` | ✅ | `—` | Paramètre `rel_path`. |



#### `GoAnalyzer._extract_params` (`method`)

```python
def _extract_params(params_node: Node | None, source_bytes: bytes) -> list[ParameterIR]
```

- **Retour** : `list[ParameterIR]`
Extract Go parameter list.


| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `params_node` | `Node | None` | ✅ | `—` | Paramètre `params_node`. |
| `source_bytes` | `bytes` | ✅ | `—` | Paramètre `source_bytes`. |



#### `GoAnalyzer._extract_function` (`method`)

```python
def _extract_function(node: Node, source_bytes: bytes, rel_path: str) -> SymbolIR | None
```

- **Retour** : `SymbolIR | None`
Extract top-level Go function declaration.


| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `node` | `Node` | ✅ | `—` | Paramètre `node`. |
| `source_bytes` | `bytes` | ✅ | `—` | Paramètre `source_bytes`. |
| `rel_path` | `str` | ✅ | `—` | Paramètre `rel_path`. |



#### `GoAnalyzer._extract_method` (`method`)

```python
def _extract_method(node: Node, source_bytes: bytes, rel_path: str) -> SymbolIR | None
```

- **Retour** : `SymbolIR | None`
Extract Go method with receiver.


| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `node` | `Node` | ✅ | `—` | Paramètre `node`. |
| `source_bytes` | `bytes` | ✅ | `—` | Paramètre `source_bytes`. |
| `rel_path` | `str` | ✅ | `—` | Paramètre `rel_path`. |



#### `GoAnalyzer._extract_type_declaration` (`method`)

```python
def _extract_type_declaration(node: Node, source_bytes: bytes, rel_path: str) -> tuple[list[SymbolIR], list[SchemaIR]]
```

- **Retour** : `tuple[list[SymbolIR], list[SchemaIR]]`
Extract Go struct and interface type declarations.


| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `node` | `Node` | ✅ | `—` | Paramètre `node`. |
| `source_bytes` | `bytes` | ✅ | `—` | Paramètre `source_bytes`. |
| `rel_path` | `str` | ✅ | `—` | Paramètre `rel_path`. |



#### `GoAnalyzer._extract_struct_fields` (`method`)

```python
def _extract_struct_fields(struct_node: Node, source_bytes: bytes) -> list[FieldIR]
```

- **Retour** : `list[FieldIR]`
Extract fields from a Go struct_type node.


| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `struct_node` | `Node` | ✅ | `—` | Paramètre `struct_node`. |
| `source_bytes` | `bytes` | ✅ | `—` | Paramètre `source_bytes`. |




---

