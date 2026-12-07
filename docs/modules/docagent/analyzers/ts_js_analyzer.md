# docagent.analyzers.ts_js_analyzer

> **Chemin** : `docagent/analyzers/ts_js_analyzer.py` · **Langage** : `python` · **Couche** : `unknown` · **LOC** : 571

## Aperçu

TypeScript and JavaScript static analyzer powered by tree-sitter.


**Concepts clés** : layer:unknown · language:python



## Dépendances

| Cible | Type | Symboles | Portée |
|---|---|---|---|
| `__future__` | `from_import` | annotations | external |
| `docagent.analyzers.base` | `from_import` | BaseAnalyzer, infer_layer, module_name_from_path | external |
| `docagent.analyzers.treesitter_utils` | `from_import` | extract_preceding_comments, make_parser, node_text | external |
| `docagent.ir.models` | `from_import` | DependencyIR, FieldIR, Language, ModuleIR, ParameterIR, SchemaIR, SourceLocation, SymbolIR, SymbolKind, Visibility | external |
| `docagent.scanner.scanner` | `from_import` | ScannedFile | external |
| `re` | `import` | re | external |
| `tree_sitter` | `from_import` | Node | external |
| `tree_sitter_javascript` | `import` | tsjs | external |
| `tree_sitter_typescript` | `import` | tsts | external |




## Schémas & Modèles


### `TypeScriptJavaScriptAnalyzer` (`sqlalchemy`)


Static analyzer for TypeScript (.ts/.tsx) and JavaScript (.js/.jsx) files.






## Symboles



### `TypeScriptJavaScriptAnalyzer` (`class`)

```python
class TypeScriptJavaScriptAnalyzer(BaseAnalyzer)
```

- **Visibilité** : `public`

- **Source** : `docagent/analyzers/ts_js_analyzer.py#L32-L571`

Static analyzer for TypeScript (.ts/.tsx) and JavaScript (.js/.jsx) files.


> Signature : `class TypeScriptJavaScriptAnalyzer(BaseAnalyzer)`





#### `TypeScriptJavaScriptAnalyzer.__init__` (`method`)

```python
def __init__(target_language: Language = Language.TYPESCRIPT) -> None
```

- **Retour** : `None`
Initialize tree-sitter parsers for TS, TSX, and JS.


| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `target_language` | `Language` | ❌ | `Language.TYPESCRIPT` | Paramètre `target_language`. |



#### `TypeScriptJavaScriptAnalyzer.analyze_source` (`method`)

```python
def analyze_source(source: str, file_info: ScannedFile) -> ModuleIR
```

- **Retour** : `ModuleIR`
Parse TypeScript/JavaScript source into a ModuleIR.


| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `source` | `str` | ✅ | `—` | Paramètre `source`. |
| `file_info` | `ScannedFile` | ✅ | `—` | Paramètre `file_info`. |



#### `TypeScriptJavaScriptAnalyzer._process_top_level` (`method`)

```python
def _process_top_level(node: Node, source_bytes: bytes, rel_path: str, symbols: list[SymbolIR], schemas: list[SchemaIR], dependencies: list[DependencyIR], exported: bool = False, leading_doc: str | None = None, extra_decorators: list[str] | None = None) -> None
```

- **Retour** : `None`
Extract top-level declarations, exports, and imports.


| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `node` | `Node` | ✅ | `—` | Paramètre `node`. |
| `source_bytes` | `bytes` | ✅ | `—` | Paramètre `source_bytes`. |
| `rel_path` | `str` | ✅ | `—` | Paramètre `rel_path`. |
| `symbols` | `list[SymbolIR]` | ✅ | `—` | Paramètre `symbols`. |
| `schemas` | `list[SchemaIR]` | ✅ | `—` | Paramètre `schemas`. |
| `dependencies` | `list[DependencyIR]` | ✅ | `—` | Paramètre `dependencies`. |
| `exported` | `bool` | ❌ | `False` | Paramètre `exported`. |
| `leading_doc` | `str | None` | ❌ | `None` | Paramètre `leading_doc`. |
| `extra_decorators` | `list[str] | None` | ❌ | `None` | Paramètre `extra_decorators`. |



#### `TypeScriptJavaScriptAnalyzer._extract_import` (`method`)

```python
def _extract_import(node: Node, source_bytes: bytes, rel_path: str) -> DependencyIR | None
```

- **Retour** : `DependencyIR | None`
Extract ES module import statement into a DependencyIR.


| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `node` | `Node` | ✅ | `—` | Paramètre `node`. |
| `source_bytes` | `bytes` | ✅ | `—` | Paramètre `source_bytes`. |
| `rel_path` | `str` | ✅ | `—` | Paramètre `rel_path`. |



#### `TypeScriptJavaScriptAnalyzer._extract_parameters` (`method`)

```python
def _extract_parameters(params_node: Node | None, source_bytes: bytes) -> list[ParameterIR]
```

- **Retour** : `list[ParameterIR]`
Extract TS/JS function or method parameters.


| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `params_node` | `Node | None` | ✅ | `—` | Paramètre `params_node`. |
| `source_bytes` | `bytes` | ✅ | `—` | Paramètre `source_bytes`. |



#### `TypeScriptJavaScriptAnalyzer._extract_function` (`method`)

```python
def _extract_function(node: Node, source_bytes: bytes, rel_path: str, vis: Visibility, doc: str | None) -> SymbolIR | None
```

- **Retour** : `SymbolIR | None`
Extract a TS/JS function_declaration.


| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `node` | `Node` | ✅ | `—` | Paramètre `node`. |
| `source_bytes` | `bytes` | ✅ | `—` | Paramètre `source_bytes`. |
| `rel_path` | `str` | ✅ | `—` | Paramètre `rel_path`. |
| `vis` | `Visibility` | ✅ | `—` | Paramètre `vis`. |
| `doc` | `str | None` | ✅ | `—` | Paramètre `doc`. |



#### `TypeScriptJavaScriptAnalyzer._extract_class` (`method`)

```python
def _extract_class(node: Node, source_bytes: bytes, rel_path: str, vis: Visibility, doc: str | None, extra_decorators: list[str] | None = None) -> tuple[SymbolIR | None, SchemaIR | None]
```

- **Retour** : `tuple[SymbolIR | None, SchemaIR | None]`
Extract a TS/JS class, its decorators, methods, and fields.


| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `node` | `Node` | ✅ | `—` | Paramètre `node`. |
| `source_bytes` | `bytes` | ✅ | `—` | Paramètre `source_bytes`. |
| `rel_path` | `str` | ✅ | `—` | Paramètre `rel_path`. |
| `vis` | `Visibility` | ✅ | `—` | Paramètre `vis`. |
| `doc` | `str | None` | ✅ | `—` | Paramètre `doc`. |
| `extra_decorators` | `list[str] | None` | ❌ | `None` | Paramètre `extra_decorators`. |



#### `TypeScriptJavaScriptAnalyzer._extract_interface` (`method`)

```python
def _extract_interface(node: Node, source_bytes: bytes, rel_path: str, vis: Visibility, doc: str | None) -> tuple[SymbolIR | None, SchemaIR | None]
```

- **Retour** : `tuple[SymbolIR | None, SchemaIR | None]`
Extract a TypeScript interface into SymbolIR and SchemaIR.


| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `node` | `Node` | ✅ | `—` | Paramètre `node`. |
| `source_bytes` | `bytes` | ✅ | `—` | Paramètre `source_bytes`. |
| `rel_path` | `str` | ✅ | `—` | Paramètre `rel_path`. |
| `vis` | `Visibility` | ✅ | `—` | Paramètre `vis`. |
| `doc` | `str | None` | ✅ | `—` | Paramètre `doc`. |



#### `TypeScriptJavaScriptAnalyzer._extract_type_alias` (`method`)

```python
def _extract_type_alias(node: Node, source_bytes: bytes, rel_path: str, vis: Visibility, doc: str | None) -> SymbolIR | None
```

- **Retour** : `SymbolIR | None`
Extract a TypeScript type alias declaration.


| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `node` | `Node` | ✅ | `—` | Paramètre `node`. |
| `source_bytes` | `bytes` | ✅ | `—` | Paramètre `source_bytes`. |
| `rel_path` | `str` | ✅ | `—` | Paramètre `rel_path`. |
| `vis` | `Visibility` | ✅ | `—` | Paramètre `vis`. |
| `doc` | `str | None` | ✅ | `—` | Paramètre `doc`. |



#### `TypeScriptJavaScriptAnalyzer._extract_enum` (`method`)

```python
def _extract_enum(node: Node, source_bytes: bytes, rel_path: str, vis: Visibility, doc: str | None) -> tuple[SymbolIR | None, SchemaIR | None]
```

- **Retour** : `tuple[SymbolIR | None, SchemaIR | None]`
Extract a TypeScript enum declaration.


| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `node` | `Node` | ✅ | `—` | Paramètre `node`. |
| `source_bytes` | `bytes` | ✅ | `—` | Paramètre `source_bytes`. |
| `rel_path` | `str` | ✅ | `—` | Paramètre `rel_path`. |
| `vis` | `Visibility` | ✅ | `—` | Paramètre `vis`. |
| `doc` | `str | None` | ✅ | `—` | Paramètre `doc`. |



#### `TypeScriptJavaScriptAnalyzer._extract_lexical` (`method`)

```python
def _extract_lexical(node: Node, source_bytes: bytes, rel_path: str, vis: Visibility, doc: str | None, symbols: list[SymbolIR], dependencies: list[DependencyIR]) -> None
```

- **Retour** : `None`
Extract arrow functions and CommonJS require() calls in const/let declarations.


| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `node` | `Node` | ✅ | `—` | Paramètre `node`. |
| `source_bytes` | `bytes` | ✅ | `—` | Paramètre `source_bytes`. |
| `rel_path` | `str` | ✅ | `—` | Paramètre `rel_path`. |
| `vis` | `Visibility` | ✅ | `—` | Paramètre `vis`. |
| `doc` | `str | None` | ✅ | `—` | Paramètre `doc`. |
| `symbols` | `list[SymbolIR]` | ✅ | `—` | Paramètre `symbols`. |
| `dependencies` | `list[DependencyIR]` | ✅ | `—` | Paramètre `dependencies`. |




---

