# docagent.scanner.scanner

> **Chemin** : `docagent/scanner/scanner.py` · **Langage** : `python` · **Couche** : `unknown` · **LOC** : 143

## Aperçu

Repository file scanner respecting .gitignore and .docagentignore.


**Concepts clés** : layer:unknown · language:python



## Dépendances

| Cible | Type | Symboles | Portée |
|---|---|---|---|
| `__future__` | `from_import` | annotations | external |
| `docagent.config` | `from_import` | ScannerConfig | external |
| `docagent.ir.models` | `from_import` | Language | external |
| `hashlib` | `import` | hashlib | external |
| `pathlib` | `from_import` | Path | external |
| `pathspec` | `import` | pathspec | external |
| `pydantic` | `from_import` | BaseModel | external |




## Schémas & Modèles


### `ScannedFile` (`pydantic`)


Metadata for a source file discovered by the repository scanner.



| Champ | Type | Requis | Défaut |
|---|---|---|---|
| `absolute_path` | `Path` | ✅ | `—` |
| `relative_path` | `str` | ✅ | `—` |
| `language` | `Language` | ✅ | `—` |
| `sha256` | `str` | ✅ | `—` |
| `size_bytes` | `int` | ✅ | `—` |





## Symboles



### `EXTENSION_LANGUAGE_MAP` (`constant`)

```python
EXTENSION_LANGUAGE_MAP: dict[str, Language]
```

- **Visibilité** : `public`
- **Retour** : `dict[str, Language]`
- **Source** : `docagent/scanner/scanner.py#L14-L25`

Symbole `EXTENSION_LANGUAGE_MAP` (constant).


> Signature : `EXTENSION_LANGUAGE_MAP: dict[str, Language]`






---

### `ScannedFile` (`class`)

```python
class ScannedFile(BaseModel)
```

- **Visibilité** : `public`

- **Source** : `docagent/scanner/scanner.py#L28-L35`

Metadata for a source file discovered by the repository scanner.


> Signature : `class ScannedFile(BaseModel)`





#### `ScannedFile.absolute_path` (`property`)

```python
absolute_path: Path
```

- **Retour** : `Path`
Membre `ScannedFile.absolute_path`.



#### `ScannedFile.relative_path` (`property`)

```python
relative_path: str
```

- **Retour** : `str`
Membre `ScannedFile.relative_path`.



#### `ScannedFile.language` (`property`)

```python
language: Language
```

- **Retour** : `Language`
Membre `ScannedFile.language`.



#### `ScannedFile.sha256` (`property`)

```python
sha256: str
```

- **Retour** : `str`
Membre `ScannedFile.sha256`.



#### `ScannedFile.size_bytes` (`property`)

```python
size_bytes: int
```

- **Retour** : `int`
Membre `ScannedFile.size_bytes`.




---

### `compute_sha256` (`function`)

```python
def compute_sha256(content: bytes) -> str
```

- **Visibilité** : `public`
- **Retour** : `str`
- **Source** : `docagent/scanner/scanner.py#L38-L40`

Compute hexadecimal SHA-256 digest for raw file bytes.


> Signature : `def compute_sha256(content: bytes) -> str`



| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `content` | `bytes` | ✅ | `—` | Paramètre `content` (bytes). |





---

### `_is_binary_bytes` (`function`)

```python
def _is_binary_bytes(sample: bytes) -> bool
```

- **Visibilité** : `protected`
- **Retour** : `bool`
- **Source** : `docagent/scanner/scanner.py#L43-L45`

Heuristically check whether a byte buffer represents a binary file.


> Signature : `def _is_binary_bytes(sample: bytes) -> bool`



| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `sample` | `bytes` | ✅ | `—` | Paramètre `sample` (bytes). |





---

### `RepositoryScanner` (`class`)

```python
class RepositoryScanner
```

- **Visibilité** : `public`

- **Source** : `docagent/scanner/scanner.py#L48-L143`

Walks a repository deterministically while respecting ignore rules.


> Signature : `class RepositoryScanner`





#### `RepositoryScanner.__init__` (`method`)

```python
def __init__(root: Path, config: ScannerConfig | None = None) -> None
```

- **Retour** : `None`
Initialize the scanner for a repository root.


| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `root` | `Path` | ✅ | `—` | Paramètre `root`. |
| `config` | `ScannerConfig | None` | ❌ | `None` | Paramètre `config`. |



#### `RepositoryScanner._load_ignore_patterns` (`method`)

```python
def _load_ignore_patterns(filename: str) -> list[str]
```

- **Retour** : `list[str]`
Load non-empty ignore lines from a gitignore-style file.


| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `filename` | `str` | ✅ | `—` | Paramètre `filename`. |



#### `RepositoryScanner._build_ignore_spec` (`method`)

```python
def _build_ignore_spec() -> pathspec.GitIgnoreSpec
```

- **Retour** : `pathspec.GitIgnoreSpec`
Build a combined GitIgnoreSpec from default exclusions and ignore files.



#### `RepositoryScanner._is_ignored` (`method`)

```python
def _is_ignored(rel_posix: str, is_dir: bool) -> bool
```

- **Retour** : `bool`
Check if a relative POSIX path matches configured ignore rules.


| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `rel_posix` | `str` | ✅ | `—` | Paramètre `rel_posix`. |
| `is_dir` | `bool` | ✅ | `—` | Paramètre `is_dir`. |



#### `RepositoryScanner.scan` (`method`)

```python
def scan(only_files: set[str] | None = None) -> list[ScannedFile]
```

- **Retour** : `list[ScannedFile]`
Scan the repository and return deterministically sorted source files.


| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `only_files` | `set[str] | None` | ❌ | `None` | Paramètre `only_files`. |




---

