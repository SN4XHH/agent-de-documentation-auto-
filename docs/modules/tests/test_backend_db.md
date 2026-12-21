# tests.test_backend_db

> **Chemin** : `tests/test_backend_db.py` · **Langage** : `python` · **Couche** : `data` · **LOC** : 99

## Aperçu

Unit tests for SQLAlchemy 2.0 models, Alembic migrations, and typed repositories.


**Concepts clés** : layer:data · language:python



## Dépendances

| Cible | Type | Symboles | Portée |
|---|---|---|---|
| `__future__` | `from_import` | annotations | external |
| `alembic` | `from_import` | command | external |
| `alembic.config` | `from_import` | Config | external |
| `backend.db.repositories` | `from_import` | DocumentRepository, DriftIssueRepository, EvalResultRepository, ProjectRepository, RunRepository | external |
| `backend.db.session` | `from_import` | configure_database, get_session_factory | external |
| `pathlib` | `from_import` | Path | external |
| `sqlalchemy` | `from_import` | inspect | external |





## Symboles



### `test_alembic_migrations_and_repositories` (`function`)

```python
def test_alembic_migrations_and_repositories(tmp_path: Path) -> None
```

- **Visibilité** : `public`
- **Retour** : `None`
- **Source** : `tests/test_backend_db.py#L21-L99`

Alembic upgrade head creates all 5 tables and repositories perform typed CRUD.


> Signature : `def test_alembic_migrations_and_repositories(tmp_path: Path) -> None`



| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `tmp_path` | `Path` | ✅ | `—` | Paramètre `tmp_path` (Path). |





---

