# docagent.analyzers.python_analyzer

> **Chemin** : `docagent/analyzers/python_analyzer.py` · **Langage** : `python` · **Couche** : `unknown` · **LOC** : 568

## Aperçu

Python static analyzer using native `ast` with `tree-sitter-python` fallback.


**Concepts clés** : layer:unknown · language:python



## Dépendances

| Cible | Type | Symboles | Portée |
|---|---|---|---|
| `__future__` | `from_import` | annotations | external |
| `ast` | `import` | ast | external |
| `docagent.analyzers.base` | `from_import` | BaseAnalyzer, infer_layer, module_name_from_path | external |
| `docagent.analyzers.treesitter_utils` | `from_import` | make_parser, node_text | external |
| `docagent.ir.models` | `from_import` | DependencyIR, FieldIR, Language, ModuleIR, ParameterIR, SchemaIR, SchemaKind, SourceLocation, SymbolIR, SymbolKind, Visibility | external |
| `docagent.scanner.scanner` | `from_import` | ScannedFile | external |
| `re` | `import` | re | external |
| `tree_sitter_python` | `import` | tspython | external |




## Schémas & Modèles


### `PythonAnalyzer` (`sqlalchemy`)


Static analyzer for Python source files using `ast` and `tree-sitter-python`.






## Symboles



### `_PARAM_DOC_RE` (`constant`)

```python
_PARAM_DOC_RE
```

- **Visibilité** : `protected`

- **Source** : `docagent/analyzers/python_analyzer.py#L27-L27`

Symbole `_PARAM_DOC_RE` (constant).


> Signature : `_PARAM_DOC_RE`






---

### `_visibility_from_name` (`function`)

```python
def _visibility_from_name(name: str) -> Visibility
```

- **Visibilité** : `protected`
- **Retour** : `Visibility`
- **Source** : `docagent/analyzers/python_analyzer.py#L30-L36`

Infer Python visibility convention from identifier prefix.


> Signature : `def _visibility_from_name(name: str) -> Visibility`



| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `name` | `str` | ✅ | `—` | Paramètre `name` (str). |





---

### `_safe_unparse` (`function`)

```python
def _safe_unparse(node: ast.AST | None) -> str | None
```

- **Visibilité** : `protected`
- **Retour** : `str | None`
- **Source** : `docagent/analyzers/python_analyzer.py#L39-L46`

Safely unparse an AST node back into Python source syntax.


> Signature : `def _safe_unparse(node: ast.AST | None) -> str | None`



| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `node` | `ast.AST | None` | ✅ | `—` | Paramètre `node` (ast.AST | None). |





---

### `_parse_docstring_params` (`function`)

```python
def _parse_docstring_params(docstring: str | None) -> dict[str, str]
```

- **Visibilité** : `protected`
- **Retour** : `dict[str, str]`
- **Source** : `docagent/analyzers/python_analyzer.py#L49-L74`

Extract parameter descriptions from Google/Sphinx style docstrings.


> Signature : `def _parse_docstring_params(docstring: str | None) -> dict[str, str]`



| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `docstring` | `str | None` | ✅ | `—` | Paramètre `docstring` (str | None). |





---

### `_extract_leading_comments` (`function`)

```python
def _extract_leading_comments(lines: list[str], start_line: int) -> list[str]
```

- **Visibilité** : `protected`
- **Retour** : `list[str]`
- **Source** : `docagent/analyzers/python_analyzer.py#L77-L89`

Extract contiguous `#` comment lines directly preceding `start_line` (1-indexed).


> Signature : `def _extract_leading_comments(lines: list[str], start_line: int) -> list[str]`



| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `lines` | `list[str]` | ✅ | `—` | Paramètre `lines` (list[str]). |
| `start_line` | `int` | ✅ | `—` | Paramètre `start_line` (int). |





---

### `_extract_parameters` (`function`)

```python
def _extract_parameters(args: ast.arguments, param_docs: dict[str, str], skip_first_self_cls: bool = False) -> list[ParameterIR]
```

- **Visibilité** : `protected`
- **Retour** : `list[ParameterIR]`
- **Source** : `docagent/analyzers/python_analyzer.py#L92-L155`

Extract structured ParameterIR list from an AST arguments node.


> Signature : `def _extract_parameters(args: ast.arguments, param_docs: dict[str, str], skip_first_self_cls: bool = False) -> list[ParameterIR]`



| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `args` | `ast.arguments` | ✅ | `—` | Paramètre `args` (ast.arguments). |
| `param_docs` | `dict[str, str]` | ✅ | `—` | Paramètre `param_docs` (dict[str, str]). |
| `skip_first_self_cls` | `bool` | ❌ | `False` | Paramètre `skip_first_self_cls` (bool). |





---

### `_format_signature` (`function`)

```python
def _format_signature(name: str, params: list[ParameterIR], return_type: str | None, is_async: bool = False) -> str
```

- **Visibilité** : `protected`
- **Retour** : `str`
- **Source** : `docagent/analyzers/python_analyzer.py#L158-L176`

Build a deterministic human-readable Python signature string.


> Signature : `def _format_signature(name: str, params: list[ParameterIR], return_type: str | None, is_async: bool = False) -> str`



| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `name` | `str` | ✅ | `—` | Paramètre `name` (str). |
| `params` | `list[ParameterIR]` | ✅ | `—` | Paramètre `params` (list[ParameterIR]). |
| `return_type` | `str | None` | ✅ | `—` | Paramètre `return_type` (str | None). |
| `is_async` | `bool` | ❌ | `False` | Paramètre `is_async` (bool). |





---

### `PythonAnalyzer` (`class`)

```python
class PythonAnalyzer(BaseAnalyzer)
```

- **Visibilité** : `public`

- **Source** : `docagent/analyzers/python_analyzer.py#L179-L568`

Static analyzer for Python source files using `ast` and `tree-sitter-python`.


> Signature : `class PythonAnalyzer(BaseAnalyzer)`





#### `PythonAnalyzer.__init__` (`method`)

```python
def __init__() -> None
```

- **Retour** : `None`
Initialize the tree-sitter Python fallback parser.



#### `PythonAnalyzer.analyze_source` (`method`)

```python
def analyze_source(source: str, file_info: ScannedFile) -> ModuleIR
```

- **Retour** : `ModuleIR`
Parse Python source into a ModuleIR, falling back to tree-sitter on SyntaxError.


| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `source` | `str` | ✅ | `—` | Paramètre `source`. |
| `file_info` | `ScannedFile` | ✅ | `—` | Paramètre `file_info`. |



#### `PythonAnalyzer._extract_function` (`method`)

```python
def _extract_function(node: ast.FunctionDef | ast.AsyncFunctionDef, rel_path: str, lines: list[str], class_name: str | None = None) -> SymbolIR
```

- **Retour** : `SymbolIR`
Convert an AST function or method definition into a SymbolIR.


| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `node` | `ast.FunctionDef | ast.AsyncFunctionDef` | ✅ | `—` | Paramètre `node`. |
| `rel_path` | `str` | ✅ | `—` | Paramètre `rel_path`. |
| `lines` | `list[str]` | ✅ | `—` | Paramètre `lines`. |
| `class_name` | `str | None` | ❌ | `None` | Paramètre `class_name`. |



#### `PythonAnalyzer._extract_class` (`method`)

```python
def _extract_class(node: ast.ClassDef, rel_path: str, lines: list[str]) -> tuple[SymbolIR, SchemaIR | None]
```

- **Retour** : `tuple[SymbolIR, SchemaIR | None]`
Convert an AST ClassDef into a SymbolIR and optional SchemaIR.


| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `node` | `ast.ClassDef` | ✅ | `—` | Paramètre `node`. |
| `rel_path` | `str` | ✅ | `—` | Paramètre `rel_path`. |
| `lines` | `list[str]` | ✅ | `—` | Paramètre `lines`. |



#### `PythonAnalyzer._extract_constant` (`method`)

```python
def _extract_constant(node: ast.Assign | ast.AnnAssign, rel_path: str, lines: list[str]) -> SymbolIR | None
```

- **Retour** : `SymbolIR | None`
Extract module-level uppercase constants or typed globals.


| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `node` | `ast.Assign | ast.AnnAssign` | ✅ | `—` | Paramètre `node`. |
| `rel_path` | `str` | ✅ | `—` | Paramètre `rel_path`. |
| `lines` | `list[str]` | ✅ | `—` | Paramètre `lines`. |



#### `PythonAnalyzer._detect_schema_kind` (`method`)

```python
def _detect_schema_kind(bases: list[str], decorators: list[str]) -> SchemaKind | None
```

- **Retour** : `SchemaKind | None`
Classify class bases/decorators into a SchemaKind.


| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `bases` | `list[str]` | ✅ | `—` | Paramètre `bases`. |
| `decorators` | `list[str]` | ✅ | `—` | Paramètre `decorators`. |



#### `PythonAnalyzer._is_field_required` (`method`)

```python
def _is_field_required(value_node: ast.AST | None, type_annotation: str | None) -> bool
```

- **Retour** : `bool`
Determine whether a model field is required.


| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `value_node` | `ast.AST | None` | ✅ | `—` | Paramètre `value_node`. |
| `type_annotation` | `str | None` | ✅ | `—` | Paramètre `type_annotation`. |



#### `PythonAnalyzer._extract_nested_ref` (`method`)

```python
def _extract_nested_ref(type_annotation: str | None) -> str | None
```

- **Retour** : `str | None`
Extract a plausible referenced schema name from a type annotation.


| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `type_annotation` | `str | None` | ✅ | `—` | Paramètre `type_annotation`. |



#### `PythonAnalyzer._is_sqlalchemy_column` (`method`)

```python
def _is_sqlalchemy_column(value_node: ast.AST) -> bool
```

- **Retour** : `bool`
Check if an assignment value is a SQLAlchemy Column/relationship call.


| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `value_node` | `ast.AST` | ✅ | `—` | Paramètre `value_node`. |



#### `PythonAnalyzer._extract_sqlalchemy_col_type` (`method`)

```python
def _extract_sqlalchemy_col_type(value_node: ast.AST) -> str
```

- **Retour** : `str`
Extract simplified column type name from a SQLAlchemy Column(...) call.


| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `value_node` | `ast.AST` | ✅ | `—` | Paramètre `value_node`. |



#### `PythonAnalyzer._fallback_treesitter` (`method`)

```python
def _fallback_treesitter(source: str, file_info: ScannedFile, syntax_err: str) -> ModuleIR
```

- **Retour** : `ModuleIR`
Best-effort symbol extraction via tree-sitter when Python AST fails.


| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `source` | `str` | ✅ | `—` | Paramètre `source`. |
| `file_info` | `ScannedFile` | ✅ | `—` | Paramètre `file_info`. |
| `syntax_err` | `str` | ✅ | `—` | Paramètre `syntax_err`. |




---

