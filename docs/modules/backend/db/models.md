# backend.db.models

> **Chemin** : `backend/db/models.py` · **Langage** : `python` · **Couche** : `data` · **LOC** : 143

## Aperçu

SQLAlchemy 2.0 ORM models for projects, runs, versioned documents, drift issues, and evals.


**Concepts clés** : layer:data · language:python



## Dépendances

| Cible | Type | Symboles | Portée |
|---|---|---|---|
| `__future__` | `from_import` | annotations | external |
| `datetime` | `from_import` | UTC, datetime | external |
| `sqlalchemy` | `from_import` | Boolean, DateTime, Float, ForeignKey, Index, Integer, String, Text, UniqueConstraint | external |
| `sqlalchemy.orm` | `from_import` | DeclarativeBase, Mapped, mapped_column, relationship | external |
| `uuid` | `import` | uuid | external |




## Schémas & Modèles


### `Base` (`sqlalchemy`)


Declarative base for all DocAgent backend ORM tables.




### `DocumentORM` (`sqlalchemy`)

- **Table SQL** : `documents`


Versioned generated or manually edited documentation file.



| Champ | Type | Requis | Défaut |
|---|---|---|---|
| `id` | `Mapped[str]` | ❌ | `mapped_column(String(36), primary_key=True, default=_uuid_str)` |
| `project_id` | `Mapped[str]` | ❌ | `mapped_column(String(36), ForeignKey('projects.id', ondelete='CASCADE'), nullable=False)` |
| `path` | `Mapped[str]` | ❌ | `mapped_column(String(512), nullable=False)` |
| `doc_type` | `Mapped[str]` | ❌ | `mapped_column(String(32), default='markdown', nullable=False)` |
| `version` | `Mapped[int]` | ❌ | `mapped_column(Integer, default=1, nullable=False)` |
| `content` | `Mapped[str]` | ❌ | `mapped_column(Text, nullable=False)` |
| `sha256` | `Mapped[str]` | ❌ | `mapped_column(String(64), nullable=False)` |
| `created_at` | `Mapped[datetime]` | ❌ | `mapped_column(DateTime(timezone=True), default=_utc_now, nullable=False)` |
| `project` | `Mapped[ProjectORM]` | ❌ | `relationship(back_populates='documents')` |



### `DriftIssueORM` (`sqlalchemy`)

- **Table SQL** : `drift_issues`


Persisted code-to-documentation drift issue.



| Champ | Type | Requis | Défaut |
|---|---|---|---|
| `id` | `Mapped[str]` | ❌ | `mapped_column(String(36), primary_key=True, default=_uuid_str)` |
| `project_id` | `Mapped[str]` | ❌ | `mapped_column(String(36), ForeignKey('projects.id', ondelete='CASCADE'), nullable=False, index=True)` |
| `run_id` | `Mapped[str | None]` | ❌ | `mapped_column(String(36), ForeignKey('runs.id', ondelete='SET NULL'), nullable=True)` |
| `severity` | `Mapped[str]` | ❌ | `mapped_column(String(16), nullable=False)` |
| `category` | `Mapped[str]` | ❌ | `mapped_column(String(64), nullable=False)` |
| `target` | `Mapped[str]` | ❌ | `mapped_column(String(512), nullable=False)` |
| `doc_file` | `Mapped[str | None]` | ❌ | `mapped_column(String(512), nullable=True)` |
| `message` | `Mapped[str]` | ❌ | `mapped_column(Text, nullable=False)` |
| `resolved` | `Mapped[bool]` | ❌ | `mapped_column(Boolean, default=False, nullable=False)` |
| `created_at` | `Mapped[datetime]` | ❌ | `mapped_column(DateTime(timezone=True), default=_utc_now, nullable=False)` |
| `project` | `Mapped[ProjectORM]` | ❌ | `relationship(back_populates='drift_issues')` |



### `EvalResultORM` (`sqlalchemy`)

- **Table SQL** : `eval_results`


Benchmark evaluation scores over reference datasets.



| Champ | Type | Requis | Défaut |
|---|---|---|---|
| `id` | `Mapped[str]` | ❌ | `mapped_column(String(36), primary_key=True, default=_uuid_str)` |
| `project_id` | `Mapped[str | None]` | ❌ | `mapped_column(String(36), ForeignKey('projects.id', ondelete='SET NULL'), nullable=True)` |
| `dataset_name` | `Mapped[str]` | ❌ | `mapped_column(String(128), nullable=False)` |
| `provider` | `Mapped[str]` | ❌ | `mapped_column(String(32), nullable=False)` |
| `model` | `Mapped[str]` | ❌ | `mapped_column(String(120), nullable=False)` |
| `endpoint_precision` | `Mapped[float]` | ❌ | `mapped_column(Float, nullable=False)` |
| `endpoint_recall` | `Mapped[float]` | ❌ | `mapped_column(Float, nullable=False)` |
| `endpoint_f1` | `Mapped[float]` | ❌ | `mapped_column(Float, nullable=False)` |
| `drift_detection_accuracy` | `Mapped[float]` | ❌ | `mapped_column(Float, nullable=False)` |
| `rouge_l` | `Mapped[float]` | ❌ | `mapped_column(Float, nullable=False)` |
| `details_json` | `Mapped[str]` | ❌ | `mapped_column(Text, nullable=False)` |
| `created_at` | `Mapped[datetime]` | ❌ | `mapped_column(DateTime(timezone=True), default=_utc_now, nullable=False)` |



### `ProjectORM` (`sqlalchemy`)

- **Table SQL** : `projects`


Registered software repository tracked by DocAgent.



| Champ | Type | Requis | Défaut |
|---|---|---|---|
| `id` | `Mapped[str]` | ❌ | `mapped_column(String(36), primary_key=True, default=_uuid_str)` |
| `name` | `Mapped[str]` | ❌ | `mapped_column(String(200), nullable=False)` |
| `root_path` | `Mapped[str]` | ❌ | `mapped_column(String(1024), nullable=False, unique=True)` |
| `description` | `Mapped[str]` | ❌ | `mapped_column(Text, default='', nullable=False)` |
| `language` | `Mapped[str]` | ❌ | `mapped_column(String(8), default='fr', nullable=False)` |
| `provider` | `Mapped[str]` | ❌ | `mapped_column(String(32), default='gemini', nullable=False)` |
| `model` | `Mapped[str | None]` | ❌ | `mapped_column(String(120), nullable=True)` |
| `created_at` | `Mapped[datetime]` | ❌ | `mapped_column(DateTime(timezone=True), default=_utc_now, nullable=False)` |
| `updated_at` | `Mapped[datetime]` | ❌ | `mapped_column(DateTime(timezone=True), default=_utc_now, onupdate=_utc_now, nullable=False)` |
| `runs` | `Mapped[list[RunORM]]` | ❌ | `relationship(back_populates='project', cascade='all, delete-orphan', order_by='RunORM.started_at.desc()')` |
| `documents` | `Mapped[list[DocumentORM]]` | ❌ | `relationship(back_populates='project', cascade='all, delete-orphan')` |
| `drift_issues` | `Mapped[list[DriftIssueORM]]` | ❌ | `relationship(back_populates='project', cascade='all, delete-orphan')` |



### `RunORM` (`sqlalchemy`)

- **Table SQL** : `runs`


Asynchronous documentation generation or check execution record.



| Champ | Type | Requis | Défaut |
|---|---|---|---|
| `id` | `Mapped[str]` | ❌ | `mapped_column(String(36), primary_key=True, default=_uuid_str)` |
| `project_id` | `Mapped[str]` | ❌ | `mapped_column(String(36), ForeignKey('projects.id', ondelete='CASCADE'), nullable=False, index=True)` |
| `mode` | `Mapped[str]` | ❌ | `mapped_column(String(32), default='full', nullable=False)` |
| `status` | `Mapped[str]` | ❌ | `mapped_column(String(32), default='pending', nullable=False)` |
| `provider` | `Mapped[str]` | ❌ | `mapped_column(String(32), default='gemini', nullable=False)` |
| `model` | `Mapped[str | None]` | ❌ | `mapped_column(String(120), nullable=True)` |
| `progress` | `Mapped[int]` | ❌ | `mapped_column(Integer, default=0, nullable=False)` |
| `current_step` | `Mapped[str]` | ❌ | `mapped_column(String(200), default='queued', nullable=False)` |
| `modules_processed` | `Mapped[int]` | ❌ | `mapped_column(Integer, default=0, nullable=False)` |
| `cache_hits` | `Mapped[int]` | ❌ | `mapped_column(Integer, default=0, nullable=False)` |
| `llm_calls` | `Mapped[int]` | ❌ | `mapped_column(Integer, default=0, nullable=False)` |
| `tokens_used` | `Mapped[int]` | ❌ | `mapped_column(Integer, default=0, nullable=False)` |
| `estimated_cost_usd` | `Mapped[float]` | ❌ | `mapped_column(Float, default=0.0, nullable=False)` |
| `error_message` | `Mapped[str | None]` | ❌ | `mapped_column(Text, nullable=True)` |
| `started_at` | `Mapped[datetime]` | ❌ | `mapped_column(DateTime(timezone=True), default=_utc_now, nullable=False)` |
| `finished_at` | `Mapped[datetime | None]` | ❌ | `mapped_column(DateTime(timezone=True), nullable=True)` |
| `project` | `Mapped[ProjectORM]` | ❌ | `relationship(back_populates='runs')` |





## Symboles



### `_utc_now` (`function`)

```python
def _utc_now() -> datetime
```

- **Visibilité** : `protected`
- **Retour** : `datetime`
- **Source** : `backend/db/models.py#L12-L13`

Symbole `_utc_now` (function).


> Signature : `def _utc_now() -> datetime`






---

### `_uuid_str` (`function`)

```python
def _uuid_str() -> str
```

- **Visibilité** : `protected`
- **Retour** : `str`
- **Source** : `backend/db/models.py#L16-L17`

Symbole `_uuid_str` (function).


> Signature : `def _uuid_str() -> str`






---

### `Base` (`class`)

```python
class Base(DeclarativeBase)
```

- **Visibilité** : `public`

- **Source** : `backend/db/models.py#L20-L21`

Declarative base for all DocAgent backend ORM tables.


> Signature : `class Base(DeclarativeBase)`






---

### `ProjectORM` (`class`)

```python
class ProjectORM(Base)
```

- **Visibilité** : `public`

- **Source** : `backend/db/models.py#L24-L49`

Registered software repository tracked by DocAgent.


> Signature : `class ProjectORM(Base)`





#### `ProjectORM.id` (`property`)

```python
id: Mapped[str] = mapped_column(String(36), primary_key=True, default=_uuid_str)
```

- **Retour** : `Mapped[str]`
Membre `ProjectORM.id`.



#### `ProjectORM.name` (`property`)

```python
name: Mapped[str] = mapped_column(String(200), nullable=False)
```

- **Retour** : `Mapped[str]`
Membre `ProjectORM.name`.



#### `ProjectORM.root_path` (`property`)

```python
root_path: Mapped[str] = mapped_column(String(1024), nullable=False, unique=True)
```

- **Retour** : `Mapped[str]`
Membre `ProjectORM.root_path`.



#### `ProjectORM.description` (`property`)

```python
description: Mapped[str] = mapped_column(Text, default='', nullable=False)
```

- **Retour** : `Mapped[str]`
Membre `ProjectORM.description`.



#### `ProjectORM.language` (`property`)

```python
language: Mapped[str] = mapped_column(String(8), default='fr', nullable=False)
```

- **Retour** : `Mapped[str]`
Membre `ProjectORM.language`.



#### `ProjectORM.provider` (`property`)

```python
provider: Mapped[str] = mapped_column(String(32), default='gemini', nullable=False)
```

- **Retour** : `Mapped[str]`
Membre `ProjectORM.provider`.



#### `ProjectORM.model` (`property`)

```python
model: Mapped[str | None] = mapped_column(String(120), nullable=True)
```

- **Retour** : `Mapped[str | None]`
Membre `ProjectORM.model`.



#### `ProjectORM.created_at` (`property`)

```python
created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=_utc_now, nullable=False)
```

- **Retour** : `Mapped[datetime]`
Membre `ProjectORM.created_at`.



#### `ProjectORM.updated_at` (`property`)

```python
updated_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=_utc_now, onupdate=_utc_now, nullable=False)
```

- **Retour** : `Mapped[datetime]`
Membre `ProjectORM.updated_at`.



#### `ProjectORM.runs` (`property`)

```python
runs: Mapped[list[RunORM]] = relationship(back_populates='project', cascade='all, delete-orphan', order_by='RunORM.started_at.desc()')
```

- **Retour** : `Mapped[list[RunORM]]`
Membre `ProjectORM.runs`.



#### `ProjectORM.documents` (`property`)

```python
documents: Mapped[list[DocumentORM]] = relationship(back_populates='project', cascade='all, delete-orphan')
```

- **Retour** : `Mapped[list[DocumentORM]]`
Membre `ProjectORM.documents`.



#### `ProjectORM.drift_issues` (`property`)

```python
drift_issues: Mapped[list[DriftIssueORM]] = relationship(back_populates='project', cascade='all, delete-orphan')
```

- **Retour** : `Mapped[list[DriftIssueORM]]`
Membre `ProjectORM.drift_issues`.




---

### `RunORM` (`class`)

```python
class RunORM(Base)
```

- **Visibilité** : `public`

- **Source** : `backend/db/models.py#L52-L76`

Asynchronous documentation generation or check execution record.


> Signature : `class RunORM(Base)`





#### `RunORM.id` (`property`)

```python
id: Mapped[str] = mapped_column(String(36), primary_key=True, default=_uuid_str)
```

- **Retour** : `Mapped[str]`
Membre `RunORM.id`.



#### `RunORM.project_id` (`property`)

```python
project_id: Mapped[str] = mapped_column(String(36), ForeignKey('projects.id', ondelete='CASCADE'), nullable=False, index=True)
```

- **Retour** : `Mapped[str]`
Membre `RunORM.project_id`.



#### `RunORM.mode` (`property`)

```python
mode: Mapped[str] = mapped_column(String(32), default='full', nullable=False)
```

- **Retour** : `Mapped[str]`
Membre `RunORM.mode`.



#### `RunORM.status` (`property`)

```python
status: Mapped[str] = mapped_column(String(32), default='pending', nullable=False)
```

- **Retour** : `Mapped[str]`
Membre `RunORM.status`.



#### `RunORM.provider` (`property`)

```python
provider: Mapped[str] = mapped_column(String(32), default='gemini', nullable=False)
```

- **Retour** : `Mapped[str]`
Membre `RunORM.provider`.



#### `RunORM.model` (`property`)

```python
model: Mapped[str | None] = mapped_column(String(120), nullable=True)
```

- **Retour** : `Mapped[str | None]`
Membre `RunORM.model`.



#### `RunORM.progress` (`property`)

```python
progress: Mapped[int] = mapped_column(Integer, default=0, nullable=False)
```

- **Retour** : `Mapped[int]`
Membre `RunORM.progress`.



#### `RunORM.current_step` (`property`)

```python
current_step: Mapped[str] = mapped_column(String(200), default='queued', nullable=False)
```

- **Retour** : `Mapped[str]`
Membre `RunORM.current_step`.



#### `RunORM.modules_processed` (`property`)

```python
modules_processed: Mapped[int] = mapped_column(Integer, default=0, nullable=False)
```

- **Retour** : `Mapped[int]`
Membre `RunORM.modules_processed`.



#### `RunORM.cache_hits` (`property`)

```python
cache_hits: Mapped[int] = mapped_column(Integer, default=0, nullable=False)
```

- **Retour** : `Mapped[int]`
Membre `RunORM.cache_hits`.



#### `RunORM.llm_calls` (`property`)

```python
llm_calls: Mapped[int] = mapped_column(Integer, default=0, nullable=False)
```

- **Retour** : `Mapped[int]`
Membre `RunORM.llm_calls`.



#### `RunORM.tokens_used` (`property`)

```python
tokens_used: Mapped[int] = mapped_column(Integer, default=0, nullable=False)
```

- **Retour** : `Mapped[int]`
Membre `RunORM.tokens_used`.



#### `RunORM.estimated_cost_usd` (`property`)

```python
estimated_cost_usd: Mapped[float] = mapped_column(Float, default=0.0, nullable=False)
```

- **Retour** : `Mapped[float]`
Membre `RunORM.estimated_cost_usd`.



#### `RunORM.error_message` (`property`)

```python
error_message: Mapped[str | None] = mapped_column(Text, nullable=True)
```

- **Retour** : `Mapped[str | None]`
Membre `RunORM.error_message`.



#### `RunORM.started_at` (`property`)

```python
started_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=_utc_now, nullable=False)
```

- **Retour** : `Mapped[datetime]`
Membre `RunORM.started_at`.



#### `RunORM.finished_at` (`property`)

```python
finished_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True), nullable=True)
```

- **Retour** : `Mapped[datetime | None]`
Membre `RunORM.finished_at`.



#### `RunORM.project` (`property`)

```python
project: Mapped[ProjectORM] = relationship(back_populates='runs')
```

- **Retour** : `Mapped[ProjectORM]`
Membre `RunORM.project`.




---

### `DocumentORM` (`class`)

```python
class DocumentORM(Base)
```

- **Visibilité** : `public`

- **Source** : `backend/db/models.py#L79-L99`

Versioned generated or manually edited documentation file.


> Signature : `class DocumentORM(Base)`





#### `DocumentORM.id` (`property`)

```python
id: Mapped[str] = mapped_column(String(36), primary_key=True, default=_uuid_str)
```

- **Retour** : `Mapped[str]`
Membre `DocumentORM.id`.



#### `DocumentORM.project_id` (`property`)

```python
project_id: Mapped[str] = mapped_column(String(36), ForeignKey('projects.id', ondelete='CASCADE'), nullable=False)
```

- **Retour** : `Mapped[str]`
Membre `DocumentORM.project_id`.



#### `DocumentORM.path` (`property`)

```python
path: Mapped[str] = mapped_column(String(512), nullable=False)
```

- **Retour** : `Mapped[str]`
Membre `DocumentORM.path`.



#### `DocumentORM.doc_type` (`property`)

```python
doc_type: Mapped[str] = mapped_column(String(32), default='markdown', nullable=False)
```

- **Retour** : `Mapped[str]`
Membre `DocumentORM.doc_type`.



#### `DocumentORM.version` (`property`)

```python
version: Mapped[int] = mapped_column(Integer, default=1, nullable=False)
```

- **Retour** : `Mapped[int]`
Membre `DocumentORM.version`.



#### `DocumentORM.content` (`property`)

```python
content: Mapped[str] = mapped_column(Text, nullable=False)
```

- **Retour** : `Mapped[str]`
Membre `DocumentORM.content`.



#### `DocumentORM.sha256` (`property`)

```python
sha256: Mapped[str] = mapped_column(String(64), nullable=False)
```

- **Retour** : `Mapped[str]`
Membre `DocumentORM.sha256`.



#### `DocumentORM.created_at` (`property`)

```python
created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=_utc_now, nullable=False)
```

- **Retour** : `Mapped[datetime]`
Membre `DocumentORM.created_at`.



#### `DocumentORM.project` (`property`)

```python
project: Mapped[ProjectORM] = relationship(back_populates='documents')
```

- **Retour** : `Mapped[ProjectORM]`
Membre `DocumentORM.project`.




---

### `DriftIssueORM` (`class`)

```python
class DriftIssueORM(Base)
```

- **Visibilité** : `public`

- **Source** : `backend/db/models.py#L102-L122`

Persisted code-to-documentation drift issue.


> Signature : `class DriftIssueORM(Base)`





#### `DriftIssueORM.id` (`property`)

```python
id: Mapped[str] = mapped_column(String(36), primary_key=True, default=_uuid_str)
```

- **Retour** : `Mapped[str]`
Membre `DriftIssueORM.id`.



#### `DriftIssueORM.project_id` (`property`)

```python
project_id: Mapped[str] = mapped_column(String(36), ForeignKey('projects.id', ondelete='CASCADE'), nullable=False, index=True)
```

- **Retour** : `Mapped[str]`
Membre `DriftIssueORM.project_id`.



#### `DriftIssueORM.run_id` (`property`)

```python
run_id: Mapped[str | None] = mapped_column(String(36), ForeignKey('runs.id', ondelete='SET NULL'), nullable=True)
```

- **Retour** : `Mapped[str | None]`
Membre `DriftIssueORM.run_id`.



#### `DriftIssueORM.severity` (`property`)

```python
severity: Mapped[str] = mapped_column(String(16), nullable=False)
```

- **Retour** : `Mapped[str]`
Membre `DriftIssueORM.severity`.



#### `DriftIssueORM.category` (`property`)

```python
category: Mapped[str] = mapped_column(String(64), nullable=False)
```

- **Retour** : `Mapped[str]`
Membre `DriftIssueORM.category`.



#### `DriftIssueORM.target` (`property`)

```python
target: Mapped[str] = mapped_column(String(512), nullable=False)
```

- **Retour** : `Mapped[str]`
Membre `DriftIssueORM.target`.



#### `DriftIssueORM.doc_file` (`property`)

```python
doc_file: Mapped[str | None] = mapped_column(String(512), nullable=True)
```

- **Retour** : `Mapped[str | None]`
Membre `DriftIssueORM.doc_file`.



#### `DriftIssueORM.message` (`property`)

```python
message: Mapped[str] = mapped_column(Text, nullable=False)
```

- **Retour** : `Mapped[str]`
Membre `DriftIssueORM.message`.



#### `DriftIssueORM.resolved` (`property`)

```python
resolved: Mapped[bool] = mapped_column(Boolean, default=False, nullable=False)
```

- **Retour** : `Mapped[bool]`
Membre `DriftIssueORM.resolved`.



#### `DriftIssueORM.created_at` (`property`)

```python
created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=_utc_now, nullable=False)
```

- **Retour** : `Mapped[datetime]`
Membre `DriftIssueORM.created_at`.



#### `DriftIssueORM.project` (`property`)

```python
project: Mapped[ProjectORM] = relationship(back_populates='drift_issues')
```

- **Retour** : `Mapped[ProjectORM]`
Membre `DriftIssueORM.project`.




---

### `EvalResultORM` (`class`)

```python
class EvalResultORM(Base)
```

- **Visibilité** : `public`

- **Source** : `backend/db/models.py#L125-L143`

Benchmark evaluation scores over reference datasets.


> Signature : `class EvalResultORM(Base)`





#### `EvalResultORM.id` (`property`)

```python
id: Mapped[str] = mapped_column(String(36), primary_key=True, default=_uuid_str)
```

- **Retour** : `Mapped[str]`
Membre `EvalResultORM.id`.



#### `EvalResultORM.project_id` (`property`)

```python
project_id: Mapped[str | None] = mapped_column(String(36), ForeignKey('projects.id', ondelete='SET NULL'), nullable=True)
```

- **Retour** : `Mapped[str | None]`
Membre `EvalResultORM.project_id`.



#### `EvalResultORM.dataset_name` (`property`)

```python
dataset_name: Mapped[str] = mapped_column(String(128), nullable=False)
```

- **Retour** : `Mapped[str]`
Membre `EvalResultORM.dataset_name`.



#### `EvalResultORM.provider` (`property`)

```python
provider: Mapped[str] = mapped_column(String(32), nullable=False)
```

- **Retour** : `Mapped[str]`
Membre `EvalResultORM.provider`.



#### `EvalResultORM.model` (`property`)

```python
model: Mapped[str] = mapped_column(String(120), nullable=False)
```

- **Retour** : `Mapped[str]`
Membre `EvalResultORM.model`.



#### `EvalResultORM.endpoint_precision` (`property`)

```python
endpoint_precision: Mapped[float] = mapped_column(Float, nullable=False)
```

- **Retour** : `Mapped[float]`
Membre `EvalResultORM.endpoint_precision`.



#### `EvalResultORM.endpoint_recall` (`property`)

```python
endpoint_recall: Mapped[float] = mapped_column(Float, nullable=False)
```

- **Retour** : `Mapped[float]`
Membre `EvalResultORM.endpoint_recall`.



#### `EvalResultORM.endpoint_f1` (`property`)

```python
endpoint_f1: Mapped[float] = mapped_column(Float, nullable=False)
```

- **Retour** : `Mapped[float]`
Membre `EvalResultORM.endpoint_f1`.



#### `EvalResultORM.drift_detection_accuracy` (`property`)

```python
drift_detection_accuracy: Mapped[float] = mapped_column(Float, nullable=False)
```

- **Retour** : `Mapped[float]`
Membre `EvalResultORM.drift_detection_accuracy`.



#### `EvalResultORM.rouge_l` (`property`)

```python
rouge_l: Mapped[float] = mapped_column(Float, nullable=False)
```

- **Retour** : `Mapped[float]`
Membre `EvalResultORM.rouge_l`.



#### `EvalResultORM.details_json` (`property`)

```python
details_json: Mapped[str] = mapped_column(Text, nullable=False)
```

- **Retour** : `Mapped[str]`
Membre `EvalResultORM.details_json`.



#### `EvalResultORM.created_at` (`property`)

```python
created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=_utc_now, nullable=False)
```

- **Retour** : `Mapped[datetime]`
Membre `EvalResultORM.created_at`.




---

