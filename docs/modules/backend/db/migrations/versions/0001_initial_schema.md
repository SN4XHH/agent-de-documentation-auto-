# backend.db.migrations.versions.0001_initial_schema

> **Chemin** : `backend/db/migrations/versions/0001_initial_schema.py` · **Langage** : `python` · **Couche** : `data` · **LOC** : 110

## Aperçu

Initial schema for DocAgent platform database.

Revision ID: 0001_initial_schema
Revises:
Create Date: 2026-12-06


**Concepts clés** : layer:data · language:python



## Dépendances

| Cible | Type | Symboles | Portée |
|---|---|---|---|
| `__future__` | `from_import` | annotations | external |
| `alembic` | `from_import` | op | external |
| `collections.abc` | `from_import` | Sequence | external |
| `sqlalchemy` | `import` | sa | external |





## Symboles



### `upgrade` (`function`)

```python
def upgrade() -> None
```

- **Visibilité** : `public`
- **Retour** : `None`
- **Source** : `backend/db/migrations/versions/0001_initial_schema.py#L21-L99`

Symbole `upgrade` (function).


> Signature : `def upgrade() -> None`






---

### `downgrade` (`function`)

```python
def downgrade() -> None
```

- **Visibilité** : `public`
- **Retour** : `None`
- **Source** : `backend/db/migrations/versions/0001_initial_schema.py#L102-L110`

Symbole `downgrade` (function).


> Signature : `def downgrade() -> None`






---

