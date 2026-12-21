# backend.db.session

> **Chemin** : `backend/db/session.py` · **Langage** : `python` · **Couche** : `data` · **LOC** : 71

## Aperçu

SQLAlchemy 2.0 session, engine, and database URL configuration.


**Concepts clés** : layer:data · language:python



## Dépendances

| Cible | Type | Symboles | Portée |
|---|---|---|---|
| `__future__` | `from_import` | annotations | external |
| `collections.abc` | `from_import` | Generator | external |
| `os` | `import` | os | external |
| `sqlalchemy` | `from_import` | Engine, create_engine, event | external |
| `sqlalchemy.orm` | `from_import` | Session, sessionmaker | external |
| `typing` | `from_import` | Any | external |





## Symboles



### `DEFAULT_DATABASE_URL` (`constant`)

```python
DEFAULT_DATABASE_URL
```

- **Visibilité** : `public`

- **Source** : `backend/db/session.py#L12-L12`

Symbole `DEFAULT_DATABASE_URL` (constant).


> Signature : `DEFAULT_DATABASE_URL`






---

### `get_database_url` (`function`)

```python
def get_database_url() -> str
```

- **Visibilité** : `public`
- **Retour** : `str`
- **Source** : `backend/db/session.py#L15-L17`

Resolve database URL from `DOCAGENT_DATABASE_URL` or fallback to local SQLite.


> Signature : `def get_database_url() -> str`






---

### `create_db_engine` (`function`)

```python
def create_db_engine(database_url: str | None = None) -> Engine
```

- **Visibilité** : `public`
- **Retour** : `Engine`
- **Source** : `backend/db/session.py#L20-L34`

Create a SQLAlchemy 2.0 Engine with SQLite foreign-key enforcement when applicable.


> Signature : `def create_db_engine(database_url: str | None = None) -> Engine`



| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `database_url` | `str | None` | ❌ | `None` | Paramètre `database_url` (str | None). |





---

### `configure_database` (`function`)

```python
def configure_database(database_url: str | None = None) -> Engine
```

- **Visibilité** : `public`
- **Retour** : `Engine`
- **Source** : `backend/db/session.py#L41-L46`

Configure or reconfigure the module-level engine and sessionmaker.


> Signature : `def configure_database(database_url: str | None = None) -> Engine`



| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `database_url` | `str | None` | ❌ | `None` | Paramètre `database_url` (str | None). |





---

### `get_engine` (`function`)

```python
def get_engine() -> Engine
```

- **Visibilité** : `public`
- **Retour** : `Engine`
- **Source** : `backend/db/session.py#L49-L53`

Return the active SQLAlchemy Engine, initializing it if needed.


> Signature : `def get_engine() -> Engine`






---

### `get_session_factory` (`function`)

```python
def get_session_factory() -> sessionmaker[Session]
```

- **Visibilité** : `public`
- **Retour** : `sessionmaker[Session]`
- **Source** : `backend/db/session.py#L56-L61`

Return the active sessionmaker.


> Signature : `def get_session_factory() -> sessionmaker[Session]`






---

### `get_db` (`function`)

```python
def get_db() -> Generator[Session, None, None]
```

- **Visibilité** : `public`
- **Retour** : `Generator[Session, None, None]`
- **Source** : `backend/db/session.py#L64-L71`

FastAPI dependency yielding a transactional SQLAlchemy Session.


> Signature : `def get_db() -> Generator[Session, None, None]`






---

