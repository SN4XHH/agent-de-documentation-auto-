# tests.test_backend_api

> **Chemin** : `tests/test_backend_api.py` · **Langage** : `python` · **Couche** : `api` · **LOC** : 156

## Aperçu

Integration tests for FastAPI backend routes, WebSocket job streaming, and versioned docs.


**Concepts clés** : layer:api · language:python



## Dépendances

| Cible | Type | Symboles | Portée |
|---|---|---|---|
| `__future__` | `from_import` | annotations | external |
| `backend.db.models` | `from_import` | Base | external |
| `backend.db.session` | `from_import` | configure_database | external |
| `backend.main` | `from_import` | app | external |
| `fastapi.testclient` | `from_import` | TestClient | external |
| `pathlib` | `from_import` | Path | external |
| `shutil` | `import` | shutil | external |
| `time` | `import` | time | external |





## Symboles



### `_setup_client` (`function`)

```python
def _setup_client(tmp_path: Path) -> TestClient
```

- **Visibilité** : `protected`
- **Retour** : `TestClient`
- **Source** : `tests/test_backend_api.py#L16-L20`

Symbole `_setup_client` (function).


> Signature : `def _setup_client(tmp_path: Path) -> TestClient`



| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `tmp_path` | `Path` | ✅ | `—` | Paramètre `tmp_path` (Path). |





---

### `test_backend_full_project_lifecycle_and_ws_stream` (`function`)

```python
def test_backend_full_project_lifecycle_and_ws_stream(tmp_path: Path) -> None
```

- **Visibilité** : `public`
- **Retour** : `None`
- **Source** : `tests/test_backend_api.py#L23-L140`

Exercise project CRUD, async generate + WS stream, docs GET/PUT versioning, drift, and estimate.


> Signature : `def test_backend_full_project_lifecycle_and_ws_stream(tmp_path: Path) -> None`



| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `tmp_path` | `Path` | ✅ | `—` | Paramètre `tmp_path` (Path). |





---

### `test_backend_eval_routes` (`function`)

```python
def test_backend_eval_routes(tmp_path: Path) -> None
```

- **Visibilité** : `public`
- **Retour** : `None`
- **Source** : `tests/test_backend_api.py#L143-L156`

POST /eval/run and GET /eval/{id} run evaluation on datasets/ and persist results.


> Signature : `def test_backend_eval_routes(tmp_path: Path) -> None`



| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `tmp_path` | `Path` | ✅ | `—` | Paramètre `tmp_path` (Path). |





---

