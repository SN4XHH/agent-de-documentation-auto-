# docagent.cache.hash_cache

> **Chemin** : `docagent/cache/hash_cache.py` · **Langage** : `python` · **Couche** : `data` · **LOC** : 68

## Aperçu

SHA-256 file hash cache manager backed by SQLite and JSON metadata.


**Concepts clés** : layer:data · language:python



## Dépendances

| Cible | Type | Symboles | Portée |
|---|---|---|---|
| `__future__` | `from_import` | annotations | external |
| `docagent.cache.database` | `from_import` | DocAgentDatabase | external |
| `docagent.ir.models` | `from_import` | ModuleIR | external |
| `docagent.llm.schemas` | `from_import` | ModuleDocDraft | external |
| `docagent.scanner.scanner` | `from_import` | ScannedFile | external |
| `json` | `import` | json | external |
| `pathlib` | `from_import` | Path | external |





## Symboles



### `HashCache` (`class`)

```python
class HashCache
```

- **Visibilité** : `public`

- **Source** : `docagent/cache/hash_cache.py#L14-L68`

Tracks source file SHA-256 hashes and cached LLM module drafts.


> Signature : `class HashCache`





#### `HashCache.__init__` (`method`)

```python
def __init__(cache_dir: Path, db: DocAgentDatabase) -> None
```

- **Retour** : `None`
Initialize HashCache with its directory and backing SQLite database.


| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `cache_dir` | `Path` | ✅ | `—` | Paramètre `cache_dir`. |
| `db` | `DocAgentDatabase` | ✅ | `—` | Paramètre `db`. |



#### `HashCache._load_hashes` (`method`)

```python
def _load_hashes() -> dict[str, str]
```

- **Retour** : `dict[str, str]`
Load known hashes from cache.json or fall back to SQLite modules table.



#### `HashCache.save_manifest` (`method`)

```python
def save_manifest(modules: list[ModuleIR], commit_sha: str | None) -> None
```

- **Retour** : `None`
Persist deterministic SHA-256 manifest to `docs/.docagent/cache.json`.


| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `modules` | `list[ModuleIR]` | ✅ | `—` | Paramètre `modules`. |
| `commit_sha` | `str | None` | ✅ | `—` | Paramètre `commit_sha`. |



#### `HashCache.is_unchanged` (`method`)

```python
def is_unchanged(file_info: ScannedFile, lang: str) -> bool
```

- **Retour** : `bool`
Return True when file hash matches AND a cached LLM draft exists for `lang`.


| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `file_info` | `ScannedFile` | ✅ | `—` | Paramètre `file_info`. |
| `lang` | `str` | ✅ | `—` | Paramètre `lang`. |



#### `HashCache.get_draft` (`method`)

```python
def get_draft(sha256: str, lang: str) -> ModuleDocDraft | None
```

- **Retour** : `ModuleDocDraft | None`
Return a cached ModuleDocDraft by SHA-256 and language.


| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `sha256` | `str` | ✅ | `—` | Paramètre `sha256`. |
| `lang` | `str` | ✅ | `—` | Paramètre `lang`. |



#### `HashCache.put_draft` (`method`)

```python
def put_draft(sha256: str, lang: str, provider: str, model: str, draft: ModuleDocDraft) -> None
```

- **Retour** : `None`
Store a ModuleDocDraft in the SHA-256 cache.


| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `sha256` | `str` | ✅ | `—` | Paramètre `sha256`. |
| `lang` | `str` | ✅ | `—` | Paramètre `lang`. |
| `provider` | `str` | ✅ | `—` | Paramètre `provider`. |
| `model` | `str` | ✅ | `—` | Paramètre `model`. |
| `draft` | `ModuleDocDraft` | ✅ | `—` | Paramètre `draft`. |




---

