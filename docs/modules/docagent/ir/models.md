# docagent.ir.models

> **Chemin** : `docagent/ir/models.py` · **Langage** : `python` · **Couche** : `domain` · **LOC** : 265

## Aperçu

Intermediate Representation (IR) Pydantic v2 models for DocAgent.


**Concepts clés** : layer:domain · language:python



## Dépendances

| Cible | Type | Symboles | Portée |
|---|---|---|---|
| `__future__` | `from_import` | annotations | external |
| `enum` | `from_import` | StrEnum | external |
| `pydantic` | `from_import` | BaseModel, Field | external |
| `typing` | `from_import` | Any, Literal | external |




## Schémas & Modèles


### `DependencyIR` (`pydantic`)


Directed import dependency from one module to another module or package.



| Champ | Type | Requis | Défaut |
|---|---|---|---|
| `source_module` | `str` | ✅ | `—` |
| `target_module` | `str` | ✅ | `—` |
| `imported_symbols` | `list[str]` | ❌ | `Field(default_factory=list)` |
| `is_external` | `bool` | ❌ | `False` |
| `kind` | `DependencyKind` | ❌ | `'import'` |



### `EndpointIR` (`pydantic`)


HTTP API endpoint extracted deterministically from route definitions.



| Champ | Type | Requis | Défaut |
|---|---|---|---|
| `id` | `str` | ✅ | `—` |
| `framework` | `FrameworkKind` | ✅ | `—` |
| `method` | `HttpMethod` | ✅ | `—` |
| `path` | `str` | ✅ | `—` |
| `handler_name` | `str` | ✅ | `—` |
| `module_path` | `str` | ✅ | `—` |
| `summary` | `str | None` | ❌ | `None` |
| `description` | `str | None` | ❌ | `None` |
| `tags` | `list[str]` | ❌ | `Field(default_factory=list)` |
| `parameters` | `list[ParameterIR]` | ❌ | `Field(default_factory=list)` |
| `request_body_schema` | `str | None` | ❌ | `None` |
| `responses` | `list[ResponseSpecIR]` | ❌ | `Field(default_factory=list)` |
| `error_codes` | `list[int]` | ❌ | `Field(default_factory=list)` |
| `auth_required` | `bool` | ❌ | `False` |
| `location` | `SourceLocation` | ✅ | `—` |



### `FieldIR` (`pydantic`)


Field or property definition inside a data model, DTO, or interface.



| Champ | Type | Requis | Défaut |
|---|---|---|---|
| `name` | `str` | ✅ | `—` |
| `type_annotation` | `str | None` | ❌ | `None` |
| `required` | `bool` | ❌ | `True` |
| `default_value` | `str | None` | ❌ | `None` |
| `description` | `str | None` | ❌ | `None` |
| `nested_ref` | `str | None` | ❌ | `None` |



### `FrameworkKind` (`enum`)


Supported web/API frameworks.



Valeurs : FASTAPI='fastapi', FLASK='flask', EXPRESS='express', NESTJS='nestjs', SPRING='spring'


### `HttpMethod` (`enum`)


Supported HTTP methods for API endpoints.



Valeurs : GET='GET', POST='POST', PUT='PUT', PATCH='PATCH', DELETE='DELETE', OPTIONS='OPTIONS', HEAD='HEAD'


### `Language` (`enum`)


Supported source code languages.



Valeurs : PYTHON='python', TYPESCRIPT='typescript', JAVASCRIPT='javascript', GO='go', JAVA='java'


### `LayerKind` (`enum`)


Architectural layer classification for a module.



Valeurs : API='api', SERVICE='service', DATA='data', DOMAIN='domain', UTIL='util', UNKNOWN='unknown'


### `ModuleIR` (`pydantic`)


Complete deterministic representation of a single source module.



| Champ | Type | Requis | Défaut |
|---|---|---|---|
| `path` | `str` | ✅ | `—` |
| `name` | `str` | ✅ | `—` |
| `language` | `Language` | ✅ | `—` |
| `sha256` | `str` | ✅ | `—` |
| `docstring` | `str | None` | ❌ | `None` |
| `layer` | `LayerKind` | ❌ | `LayerKind.UNKNOWN` |
| `symbols` | `list[SymbolIR]` | ❌ | `Field(default_factory=list)` |
| `schemas` | `list[SchemaIR]` | ❌ | `Field(default_factory=list)` |
| `endpoints` | `list[EndpointIR]` | ❌ | `Field(default_factory=list)` |
| `dependencies` | `list[DependencyIR]` | ❌ | `Field(default_factory=list)` |
| `parse_errors` | `list[str]` | ❌ | `Field(default_factory=list)` |
| `lines_of_code` | `int` | ❌ | `Field(default=0, ge=0)` |



### `ParameterIR` (`pydantic`)


Function, method, or endpoint parameter metadata.



| Champ | Type | Requis | Défaut |
|---|---|---|---|
| `name` | `str` | ✅ | `—` |
| `type_annotation` | `str | None` | ❌ | `None` |
| `default_value` | `str | None` | ❌ | `None` |
| `required` | `bool` | ❌ | `True` |
| `description` | `str | None` | ❌ | `None` |
| `kind` | `Literal['positional', 'keyword', 'var_positional', 'var_keyword']` | ❌ | `'positional'` |
| `location` | `ParameterLocation | None` | ❌ | `None` |



### `ParameterLocation` (`enum`)


Location of an HTTP API parameter.



Valeurs : PATH='path', QUERY='query', HEADER='header', COOKIE='cookie', BODY='body'


### `ProjectIR` (`pydantic`)


Top-level deterministic IR for the entire analyzed repository.



| Champ | Type | Requis | Défaut |
|---|---|---|---|
| `project_name` | `str` | ✅ | `—` |
| `root_path` | `str` | ✅ | `—` |
| `commit_sha` | `str | None` | ❌ | `None` |
| `modules` | `list[ModuleIR]` | ❌ | `Field(default_factory=list)` |
| `schemas` | `dict[str, SchemaIR]` | ❌ | `Field(default_factory=dict)` |
| `endpoints` | `list[EndpointIR]` | ❌ | `Field(default_factory=list)` |
| `dependencies` | `list[DependencyIR]` | ❌ | `Field(default_factory=list)` |
| `layers` | `dict[LayerKind, list[str]]` | ❌ | `Field(default_factory=dict)` |



### `ResponseSpecIR` (`pydantic`)


Expected HTTP response specification for an endpoint.



| Champ | Type | Requis | Défaut |
|---|---|---|---|
| `status_code` | `int` | ✅ | `Field(ge=100, le=599)` |
| `description` | `str` | ❌ | `'Successful response'` |
| `content_type` | `str` | ❌ | `'application/json'` |
| `schema_ref` | `str | None` | ❌ | `None` |
| `is_list` | `bool` | ❌ | `False` |
| `example` | `Any | None` | ❌ | `None` |



### `SchemaIR` (`pydantic`)


Structured data schema (Pydantic model, DTO, TS interface, Go struct, ORM model).



| Champ | Type | Requis | Défaut |
|---|---|---|---|
| `name` | `str` | ✅ | `—` |
| `module_path` | `str` | ✅ | `—` |
| `kind` | `SchemaKind` | ❌ | `'other'` |
| `fields` | `list[FieldIR]` | ❌ | `Field(default_factory=list)` |
| `enum_values` | `list[str]` | ❌ | `Field(default_factory=list)` |
| `bases` | `list[str]` | ❌ | `Field(default_factory=list)` |
| `table_name` | `str | None` | ❌ | `None` |
| `description` | `str | None` | ❌ | `None` |
| `location` | `SourceLocation | None` | ❌ | `None` |



### `SourceLocation` (`pydantic`)


Exact source file span for a symbol or endpoint.



| Champ | Type | Requis | Défaut |
|---|---|---|---|
| `file_path` | `str` | ✅ | `—` |
| `start_line` | `int` | ✅ | `Field(ge=1)` |
| `end_line` | `int` | ✅ | `Field(ge=1)` |



### `SymbolIR` (`pydantic`)


Code symbol extracted deterministically from source code.



| Champ | Type | Requis | Défaut |
|---|---|---|---|
| `id` | `str` | ✅ | `—` |
| `name` | `str` | ✅ | `—` |
| `qualified_name` | `str` | ✅ | `—` |
| `kind` | `SymbolKind` | ✅ | `—` |
| `visibility` | `Visibility` | ❌ | `Visibility.PUBLIC` |
| `signature` | `str` | ✅ | `—` |
| `parameters` | `list[ParameterIR]` | ❌ | `Field(default_factory=list)` |
| `return_type` | `str | None` | ❌ | `None` |
| `decorators` | `list[str]` | ❌ | `Field(default_factory=list)` |
| `bases` | `list[str]` | ❌ | `Field(default_factory=list)` |
| `docstring` | `str | None` | ❌ | `None` |
| `comments` | `list[str]` | ❌ | `Field(default_factory=list)` |
| `is_async` | `bool` | ❌ | `False` |
| `children` | `list[SymbolIR]` | ❌ | `Field(default_factory=list)` |
| `location` | `SourceLocation` | ✅ | `—` |



### `SymbolKind` (`enum`)


Kind of static code symbol extracted into the IR.



Valeurs : MODULE='module', CLASS='class', INTERFACE='interface', STRUCT='struct', ENUM='enum', FUNCTION='function', METHOD='method', PROPERTY='property', CONSTANT='constant', TYPE_ALIAS='type_alias'


### `Visibility` (`enum`)


Visibility level of a symbol.



Valeurs : PUBLIC='public', PROTECTED='protected', PRIVATE='private', INTERNAL='internal'




## Symboles



### `Language` (`enum`)

```python
class Language(StrEnum)
```

- **Visibilité** : `public`

- **Source** : `docagent/ir/models.py#L11-L18`

Supported source code languages.


> Signature : `class Language(StrEnum)`






---

### `SymbolKind` (`enum`)

```python
class SymbolKind(StrEnum)
```

- **Visibilité** : `public`

- **Source** : `docagent/ir/models.py#L21-L33`

Kind of static code symbol extracted into the IR.


> Signature : `class SymbolKind(StrEnum)`






---

### `Visibility` (`enum`)

```python
class Visibility(StrEnum)
```

- **Visibilité** : `public`

- **Source** : `docagent/ir/models.py#L36-L42`

Visibility level of a symbol.


> Signature : `class Visibility(StrEnum)`






---

### `HttpMethod` (`enum`)

```python
class HttpMethod(StrEnum)
```

- **Visibilité** : `public`

- **Source** : `docagent/ir/models.py#L45-L54`

Supported HTTP methods for API endpoints.


> Signature : `class HttpMethod(StrEnum)`






---

### `ParameterLocation` (`enum`)

```python
class ParameterLocation(StrEnum)
```

- **Visibilité** : `public`

- **Source** : `docagent/ir/models.py#L57-L64`

Location of an HTTP API parameter.


> Signature : `class ParameterLocation(StrEnum)`






---

### `LayerKind` (`enum`)

```python
class LayerKind(StrEnum)
```

- **Visibilité** : `public`

- **Source** : `docagent/ir/models.py#L67-L75`

Architectural layer classification for a module.


> Signature : `class LayerKind(StrEnum)`






---

### `FrameworkKind` (`enum`)

```python
class FrameworkKind(StrEnum)
```

- **Visibilité** : `public`

- **Source** : `docagent/ir/models.py#L78-L85`

Supported web/API frameworks.


> Signature : `class FrameworkKind(StrEnum)`






---

### `SourceLocation` (`class`)

```python
class SourceLocation(BaseModel)
```

- **Visibilité** : `public`

- **Source** : `docagent/ir/models.py#L88-L93`

Exact source file span for a symbol or endpoint.


> Signature : `class SourceLocation(BaseModel)`





#### `SourceLocation.file_path` (`property`)

```python
file_path: str
```

- **Retour** : `str`
Membre `SourceLocation.file_path`.



#### `SourceLocation.start_line` (`property`)

```python
start_line: int = Field(ge=1)
```

- **Retour** : `int`
Membre `SourceLocation.start_line`.



#### `SourceLocation.end_line` (`property`)

```python
end_line: int = Field(ge=1)
```

- **Retour** : `int`
Membre `SourceLocation.end_line`.




---

### `ParameterIR` (`class`)

```python
class ParameterIR(BaseModel)
```

- **Visibilité** : `public`

- **Source** : `docagent/ir/models.py#L96-L105`

Function, method, or endpoint parameter metadata.


> Signature : `class ParameterIR(BaseModel)`





#### `ParameterIR.name` (`property`)

```python
name: str
```

- **Retour** : `str`
Membre `ParameterIR.name`.



#### `ParameterIR.type_annotation` (`property`)

```python
type_annotation: str | None = None
```

- **Retour** : `str | None`
Membre `ParameterIR.type_annotation`.



#### `ParameterIR.default_value` (`property`)

```python
default_value: str | None = None
```

- **Retour** : `str | None`
Membre `ParameterIR.default_value`.



#### `ParameterIR.required` (`property`)

```python
required: bool = True
```

- **Retour** : `bool`
Membre `ParameterIR.required`.



#### `ParameterIR.description` (`property`)

```python
description: str | None = None
```

- **Retour** : `str | None`
Membre `ParameterIR.description`.



#### `ParameterIR.kind` (`property`)

```python
kind: Literal['positional', 'keyword', 'var_positional', 'var_keyword'] = 'positional'
```

- **Retour** : `Literal['positional', 'keyword', 'var_positional', 'var_keyword']`
Membre `ParameterIR.kind`.



#### `ParameterIR.location` (`property`)

```python
location: ParameterLocation | None = None
```

- **Retour** : `ParameterLocation | None`
Membre `ParameterIR.location`.




---

### `FieldIR` (`class`)

```python
class FieldIR(BaseModel)
```

- **Visibilité** : `public`

- **Source** : `docagent/ir/models.py#L108-L116`

Field or property definition inside a data model, DTO, or interface.


> Signature : `class FieldIR(BaseModel)`





#### `FieldIR.name` (`property`)

```python
name: str
```

- **Retour** : `str`
Membre `FieldIR.name`.



#### `FieldIR.type_annotation` (`property`)

```python
type_annotation: str | None = None
```

- **Retour** : `str | None`
Membre `FieldIR.type_annotation`.



#### `FieldIR.required` (`property`)

```python
required: bool = True
```

- **Retour** : `bool`
Membre `FieldIR.required`.



#### `FieldIR.default_value` (`property`)

```python
default_value: str | None = None
```

- **Retour** : `str | None`
Membre `FieldIR.default_value`.



#### `FieldIR.description` (`property`)

```python
description: str | None = None
```

- **Retour** : `str | None`
Membre `FieldIR.description`.



#### `FieldIR.nested_ref` (`property`)

```python
nested_ref: str | None = None
```

- **Retour** : `str | None`
Membre `FieldIR.nested_ref`.




---

### `SchemaIR` (`class`)

```python
class SchemaIR(BaseModel)
```

- **Visibilité** : `public`

- **Source** : `docagent/ir/models.py#L133-L144`

Structured data schema (Pydantic model, DTO, TS interface, Go struct, ORM model).


> Signature : `class SchemaIR(BaseModel)`





#### `SchemaIR.name` (`property`)

```python
name: str
```

- **Retour** : `str`
Membre `SchemaIR.name`.



#### `SchemaIR.module_path` (`property`)

```python
module_path: str
```

- **Retour** : `str`
Membre `SchemaIR.module_path`.



#### `SchemaIR.kind` (`property`)

```python
kind: SchemaKind = 'other'
```

- **Retour** : `SchemaKind`
Membre `SchemaIR.kind`.



#### `SchemaIR.fields` (`property`)

```python
fields: list[FieldIR] = Field(default_factory=list)
```

- **Retour** : `list[FieldIR]`
Membre `SchemaIR.fields`.



#### `SchemaIR.enum_values` (`property`)

```python
enum_values: list[str] = Field(default_factory=list)
```

- **Retour** : `list[str]`
Membre `SchemaIR.enum_values`.



#### `SchemaIR.bases` (`property`)

```python
bases: list[str] = Field(default_factory=list)
```

- **Retour** : `list[str]`
Membre `SchemaIR.bases`.



#### `SchemaIR.table_name` (`property`)

```python
table_name: str | None = None
```

- **Retour** : `str | None`
Membre `SchemaIR.table_name`.



#### `SchemaIR.description` (`property`)

```python
description: str | None = None
```

- **Retour** : `str | None`
Membre `SchemaIR.description`.



#### `SchemaIR.location` (`property`)

```python
location: SourceLocation | None = None
```

- **Retour** : `SourceLocation | None`
Membre `SchemaIR.location`.




---

### `SymbolIR` (`class`)

```python
class SymbolIR(BaseModel)
```

- **Visibilité** : `public`

- **Source** : `docagent/ir/models.py#L147-L164`

Code symbol extracted deterministically from source code.


> Signature : `class SymbolIR(BaseModel)`





#### `SymbolIR.id` (`property`)

```python
id: str
```

- **Retour** : `str`
Membre `SymbolIR.id`.



#### `SymbolIR.name` (`property`)

```python
name: str
```

- **Retour** : `str`
Membre `SymbolIR.name`.



#### `SymbolIR.qualified_name` (`property`)

```python
qualified_name: str
```

- **Retour** : `str`
Membre `SymbolIR.qualified_name`.



#### `SymbolIR.kind` (`property`)

```python
kind: SymbolKind
```

- **Retour** : `SymbolKind`
Membre `SymbolIR.kind`.



#### `SymbolIR.visibility` (`property`)

```python
visibility: Visibility = Visibility.PUBLIC
```

- **Retour** : `Visibility`
Membre `SymbolIR.visibility`.



#### `SymbolIR.signature` (`property`)

```python
signature: str
```

- **Retour** : `str`
Membre `SymbolIR.signature`.



#### `SymbolIR.parameters` (`property`)

```python
parameters: list[ParameterIR] = Field(default_factory=list)
```

- **Retour** : `list[ParameterIR]`
Membre `SymbolIR.parameters`.



#### `SymbolIR.return_type` (`property`)

```python
return_type: str | None = None
```

- **Retour** : `str | None`
Membre `SymbolIR.return_type`.



#### `SymbolIR.decorators` (`property`)

```python
decorators: list[str] = Field(default_factory=list)
```

- **Retour** : `list[str]`
Membre `SymbolIR.decorators`.



#### `SymbolIR.bases` (`property`)

```python
bases: list[str] = Field(default_factory=list)
```

- **Retour** : `list[str]`
Membre `SymbolIR.bases`.



#### `SymbolIR.docstring` (`property`)

```python
docstring: str | None = None
```

- **Retour** : `str | None`
Membre `SymbolIR.docstring`.



#### `SymbolIR.comments` (`property`)

```python
comments: list[str] = Field(default_factory=list)
```

- **Retour** : `list[str]`
Membre `SymbolIR.comments`.



#### `SymbolIR.is_async` (`property`)

```python
is_async: bool = False
```

- **Retour** : `bool`
Membre `SymbolIR.is_async`.



#### `SymbolIR.children` (`property`)

```python
children: list[SymbolIR] = Field(default_factory=list)
```

- **Retour** : `list[SymbolIR]`
Membre `SymbolIR.children`.



#### `SymbolIR.location` (`property`)

```python
location: SourceLocation
```

- **Retour** : `SourceLocation`
Membre `SymbolIR.location`.




---

### `ResponseSpecIR` (`class`)

```python
class ResponseSpecIR(BaseModel)
```

- **Visibilité** : `public`

- **Source** : `docagent/ir/models.py#L167-L175`

Expected HTTP response specification for an endpoint.


> Signature : `class ResponseSpecIR(BaseModel)`





#### `ResponseSpecIR.status_code` (`property`)

```python
status_code: int = Field(ge=100, le=599)
```

- **Retour** : `int`
Membre `ResponseSpecIR.status_code`.



#### `ResponseSpecIR.description` (`property`)

```python
description: str = 'Successful response'
```

- **Retour** : `str`
Membre `ResponseSpecIR.description`.



#### `ResponseSpecIR.content_type` (`property`)

```python
content_type: str = 'application/json'
```

- **Retour** : `str`
Membre `ResponseSpecIR.content_type`.



#### `ResponseSpecIR.schema_ref` (`property`)

```python
schema_ref: str | None = None
```

- **Retour** : `str | None`
Membre `ResponseSpecIR.schema_ref`.



#### `ResponseSpecIR.is_list` (`property`)

```python
is_list: bool = False
```

- **Retour** : `bool`
Membre `ResponseSpecIR.is_list`.



#### `ResponseSpecIR.example` (`property`)

```python
example: Any | None = None
```

- **Retour** : `Any | None`
Membre `ResponseSpecIR.example`.




---

### `EndpointIR` (`class`)

```python
class EndpointIR(BaseModel)
```

- **Visibilité** : `public`

- **Source** : `docagent/ir/models.py#L178-L195`

HTTP API endpoint extracted deterministically from route definitions.


> Signature : `class EndpointIR(BaseModel)`





#### `EndpointIR.id` (`property`)

```python
id: str
```

- **Retour** : `str`
Membre `EndpointIR.id`.



#### `EndpointIR.framework` (`property`)

```python
framework: FrameworkKind
```

- **Retour** : `FrameworkKind`
Membre `EndpointIR.framework`.



#### `EndpointIR.method` (`property`)

```python
method: HttpMethod
```

- **Retour** : `HttpMethod`
Membre `EndpointIR.method`.



#### `EndpointIR.path` (`property`)

```python
path: str
```

- **Retour** : `str`
Membre `EndpointIR.path`.



#### `EndpointIR.handler_name` (`property`)

```python
handler_name: str
```

- **Retour** : `str`
Membre `EndpointIR.handler_name`.



#### `EndpointIR.module_path` (`property`)

```python
module_path: str
```

- **Retour** : `str`
Membre `EndpointIR.module_path`.



#### `EndpointIR.summary` (`property`)

```python
summary: str | None = None
```

- **Retour** : `str | None`
Membre `EndpointIR.summary`.



#### `EndpointIR.description` (`property`)

```python
description: str | None = None
```

- **Retour** : `str | None`
Membre `EndpointIR.description`.



#### `EndpointIR.tags` (`property`)

```python
tags: list[str] = Field(default_factory=list)
```

- **Retour** : `list[str]`
Membre `EndpointIR.tags`.



#### `EndpointIR.parameters` (`property`)

```python
parameters: list[ParameterIR] = Field(default_factory=list)
```

- **Retour** : `list[ParameterIR]`
Membre `EndpointIR.parameters`.



#### `EndpointIR.request_body_schema` (`property`)

```python
request_body_schema: str | None = None
```

- **Retour** : `str | None`
Membre `EndpointIR.request_body_schema`.



#### `EndpointIR.responses` (`property`)

```python
responses: list[ResponseSpecIR] = Field(default_factory=list)
```

- **Retour** : `list[ResponseSpecIR]`
Membre `EndpointIR.responses`.



#### `EndpointIR.error_codes` (`property`)

```python
error_codes: list[int] = Field(default_factory=list)
```

- **Retour** : `list[int]`
Membre `EndpointIR.error_codes`.



#### `EndpointIR.auth_required` (`property`)

```python
auth_required: bool = False
```

- **Retour** : `bool`
Membre `EndpointIR.auth_required`.



#### `EndpointIR.location` (`property`)

```python
location: SourceLocation
```

- **Retour** : `SourceLocation`
Membre `EndpointIR.location`.




---

### `DependencyIR` (`class`)

```python
class DependencyIR(BaseModel)
```

- **Visibilité** : `public`

- **Source** : `docagent/ir/models.py#L208-L215`

Directed import dependency from one module to another module or package.


> Signature : `class DependencyIR(BaseModel)`





#### `DependencyIR.source_module` (`property`)

```python
source_module: str
```

- **Retour** : `str`
Membre `DependencyIR.source_module`.



#### `DependencyIR.target_module` (`property`)

```python
target_module: str
```

- **Retour** : `str`
Membre `DependencyIR.target_module`.



#### `DependencyIR.imported_symbols` (`property`)

```python
imported_symbols: list[str] = Field(default_factory=list)
```

- **Retour** : `list[str]`
Membre `DependencyIR.imported_symbols`.



#### `DependencyIR.is_external` (`property`)

```python
is_external: bool = False
```

- **Retour** : `bool`
Membre `DependencyIR.is_external`.



#### `DependencyIR.kind` (`property`)

```python
kind: DependencyKind = 'import'
```

- **Retour** : `DependencyKind`
Membre `DependencyIR.kind`.




---

### `ModuleIR` (`class`)

```python
class ModuleIR(BaseModel)
```

- **Visibilité** : `public`

- **Source** : `docagent/ir/models.py#L218-L242`

Complete deterministic representation of a single source module.


> Signature : `class ModuleIR(BaseModel)`





#### `ModuleIR.path` (`property`)

```python
path: str
```

- **Retour** : `str`
Membre `ModuleIR.path`.



#### `ModuleIR.name` (`property`)

```python
name: str
```

- **Retour** : `str`
Membre `ModuleIR.name`.



#### `ModuleIR.language` (`property`)

```python
language: Language
```

- **Retour** : `Language`
Membre `ModuleIR.language`.



#### `ModuleIR.sha256` (`property`)

```python
sha256: str
```

- **Retour** : `str`
Membre `ModuleIR.sha256`.



#### `ModuleIR.docstring` (`property`)

```python
docstring: str | None = None
```

- **Retour** : `str | None`
Membre `ModuleIR.docstring`.



#### `ModuleIR.layer` (`property`)

```python
layer: LayerKind = LayerKind.UNKNOWN
```

- **Retour** : `LayerKind`
Membre `ModuleIR.layer`.



#### `ModuleIR.symbols` (`property`)

```python
symbols: list[SymbolIR] = Field(default_factory=list)
```

- **Retour** : `list[SymbolIR]`
Membre `ModuleIR.symbols`.



#### `ModuleIR.schemas` (`property`)

```python
schemas: list[SchemaIR] = Field(default_factory=list)
```

- **Retour** : `list[SchemaIR]`
Membre `ModuleIR.schemas`.



#### `ModuleIR.endpoints` (`property`)

```python
endpoints: list[EndpointIR] = Field(default_factory=list)
```

- **Retour** : `list[EndpointIR]`
Membre `ModuleIR.endpoints`.



#### `ModuleIR.dependencies` (`property`)

```python
dependencies: list[DependencyIR] = Field(default_factory=list)
```

- **Retour** : `list[DependencyIR]`
Membre `ModuleIR.dependencies`.



#### `ModuleIR.parse_errors` (`property`)

```python
parse_errors: list[str] = Field(default_factory=list)
```

- **Retour** : `list[str]`
Membre `ModuleIR.parse_errors`.



#### `ModuleIR.lines_of_code` (`property`)

```python
lines_of_code: int = Field(default=0, ge=0)
```

- **Retour** : `int`
Membre `ModuleIR.lines_of_code`.



#### `ModuleIR.sort_deterministic` (`method`)

```python
def sort_deterministic() -> None
```

- **Retour** : `None`
Sort all collections in this module deterministically.




---

### `ProjectIR` (`class`)

```python
class ProjectIR(BaseModel)
```

- **Visibilité** : `public`

- **Source** : `docagent/ir/models.py#L245-L265`

Top-level deterministic IR for the entire analyzed repository.


> Signature : `class ProjectIR(BaseModel)`





#### `ProjectIR.project_name` (`property`)

```python
project_name: str
```

- **Retour** : `str`
Membre `ProjectIR.project_name`.



#### `ProjectIR.root_path` (`property`)

```python
root_path: str
```

- **Retour** : `str`
Membre `ProjectIR.root_path`.



#### `ProjectIR.commit_sha` (`property`)

```python
commit_sha: str | None = None
```

- **Retour** : `str | None`
Membre `ProjectIR.commit_sha`.



#### `ProjectIR.modules` (`property`)

```python
modules: list[ModuleIR] = Field(default_factory=list)
```

- **Retour** : `list[ModuleIR]`
Membre `ProjectIR.modules`.



#### `ProjectIR.schemas` (`property`)

```python
schemas: dict[str, SchemaIR] = Field(default_factory=dict)
```

- **Retour** : `dict[str, SchemaIR]`
Membre `ProjectIR.schemas`.



#### `ProjectIR.endpoints` (`property`)

```python
endpoints: list[EndpointIR] = Field(default_factory=list)
```

- **Retour** : `list[EndpointIR]`
Membre `ProjectIR.endpoints`.



#### `ProjectIR.dependencies` (`property`)

```python
dependencies: list[DependencyIR] = Field(default_factory=list)
```

- **Retour** : `list[DependencyIR]`
Membre `ProjectIR.dependencies`.



#### `ProjectIR.layers` (`property`)

```python
layers: dict[LayerKind, list[str]] = Field(default_factory=dict)
```

- **Retour** : `dict[LayerKind, list[str]]`
Membre `ProjectIR.layers`.



#### `ProjectIR.sort_deterministic` (`method`)

```python
def sort_deterministic() -> None
```

- **Retour** : `None`
Sort modules, endpoints, dependencies, schemas, and layers stably.




---

