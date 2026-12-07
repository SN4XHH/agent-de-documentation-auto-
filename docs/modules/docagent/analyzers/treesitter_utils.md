# docagent.analyzers.treesitter_utils

> **Chemin** : `docagent/analyzers/treesitter_utils.py` · **Langage** : `python` · **Couche** : `util` · **LOC** : 81

## Aperçu

Shared tree-sitter helpers across language analyzers.


**Concepts clés** : layer:util · language:python



## Dépendances

| Cible | Type | Symboles | Portée |
|---|---|---|---|
| `__future__` | `from_import` | annotations | external |
| `re` | `import` | re | external |
| `tree_sitter` | `from_import` | Language | external |
| `tree_sitter` | `from_import` | Node, Parser | external |
| `typing` | `from_import` | Any | external |





## Symboles



### `make_parser` (`function`)

```python
def make_parser(raw_language: Any) -> Parser
```

- **Visibilité** : `public`
- **Retour** : `Parser`
- **Source** : `docagent/analyzers/treesitter_utils.py#L12-L20`

Create a tree-sitter Parser compatible with tree-sitter >= 0.21/0.22.


> Signature : `def make_parser(raw_language: Any) -> Parser`



| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `raw_language` | `Any` | ✅ | `—` | Paramètre `raw_language` (Any). |





---

### `node_text` (`function`)

```python
def node_text(node: Node | None, source_bytes: bytes) -> str
```

- **Visibilité** : `public`
- **Retour** : `str`
- **Source** : `docagent/analyzers/treesitter_utils.py#L23-L27`

Return UTF-8 text covered by a tree-sitter node.


> Signature : `def node_text(node: Node | None, source_bytes: bytes) -> str`



| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `node` | `Node | None` | ✅ | `—` | Paramètre `node` (Node | None). |
| `source_bytes` | `bytes` | ✅ | `—` | Paramètre `source_bytes` (bytes). |





---

### `clean_doc_comment` (`function`)

```python
def clean_doc_comment(raw: str) -> str
```

- **Visibilité** : `public`
- **Retour** : `str`
- **Source** : `docagent/analyzers/treesitter_utils.py#L30-L49`

Strip comment delimiters (/** */, //, #) and normalize whitespace.


> Signature : `def clean_doc_comment(raw: str) -> str`



| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `raw` | `str` | ✅ | `—` | Paramètre `raw` (str). |





---

### `extract_preceding_comments` (`function`)

```python
def extract_preceding_comments(node: Node, source_bytes: bytes) -> str | None
```

- **Visibilité** : `public`
- **Retour** : `str | None`
- **Source** : `docagent/analyzers/treesitter_utils.py#L52-L70`

Collect adjacent comment sibling nodes directly preceding `node`.


> Signature : `def extract_preceding_comments(node: Node, source_bytes: bytes) -> str | None`



| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `node` | `Node` | ✅ | `—` | Paramètre `node` (Node). |
| `source_bytes` | `bytes` | ✅ | `—` | Paramètre `source_bytes` (bytes). |





---

### `walk_nodes` (`function`)

```python
def walk_nodes(root: Node) -> list[Node]
```

- **Visibilité** : `public`
- **Retour** : `list[Node]`
- **Source** : `docagent/analyzers/treesitter_utils.py#L73-L81`

Perform iterative pre-order traversal of all nodes in a syntax tree.


> Signature : `def walk_nodes(root: Node) -> list[Node]`



| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `root` | `Node` | ✅ | `—` | Paramètre `root` (Node). |





---

