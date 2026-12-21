# backend.db.migrations.env

> **Chemin** : `backend/db/migrations/env.py` · **Langage** : `python` · **Couche** : `data` · **LOC** : 53

## Aperçu

Alembic migration environment for DocAgent backend database.


**Concepts clés** : layer:data · language:python



## Dépendances

| Cible | Type | Symboles | Portée |
|---|---|---|---|
| `__future__` | `from_import` | annotations | external |
| `alembic` | `from_import` | context | external |
| `backend.db.models` | `from_import` | Base | external |
| `backend.db.session` | `from_import` | get_database_url | external |
| `logging.config` | `from_import` | fileConfig | external |
| `sqlalchemy` | `from_import` | engine_from_config, pool | external |





## Symboles



### `run_migrations_offline` (`function`)

```python
def run_migrations_offline() -> None
```

- **Visibilité** : `public`
- **Retour** : `None`
- **Source** : `backend/db/migrations/env.py#L21-L31`

Run migrations in 'offline' mode.


> Signature : `def run_migrations_offline() -> None`






---

### `run_migrations_online` (`function`)

```python
def run_migrations_online() -> None
```

- **Visibilité** : `public`
- **Retour** : `None`
- **Source** : `backend/db/migrations/env.py#L34-L47`

Run migrations in 'online' mode.


> Signature : `def run_migrations_online() -> None`






---

