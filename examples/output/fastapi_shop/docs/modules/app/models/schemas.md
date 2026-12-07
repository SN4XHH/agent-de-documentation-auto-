# app.models.schemas

> **Chemin** : `app/models/schemas.py` · **Langage** : `python` · **Couche** : `domain` · **LOC** : 25

## Aperçu

Domain Pydantic schemas for FastAPI Shop.


**Concepts clés** : layer:domain · language:python



## Dépendances

| Cible | Type | Symboles | Portée |
|---|---|---|---|
| `__future__` | `from_import` | annotations | external |
| `pydantic` | `from_import` | BaseModel, Field | external |




## Schémas & Modèles


### `ProductCreate` (`pydantic`)


Payload required to register a product.



| Champ | Type | Requis | Défaut |
|---|---|---|---|
| `sku` | `str` | ✅ | `Field(..., description='Unique stock keeping unit')` |
| `title` | `str` | ✅ | `Field(..., description='Display name')` |
| `price` | `float` | ✅ | `Field(..., description='Unit price in EUR')` |
| `in_stock` | `bool` | ❌ | `True` |



### `ProductOut` (`pydantic`)


Public representation of a catalog product.



| Champ | Type | Requis | Défaut |
|---|---|---|---|
| `id` | `int` | ✅ | `—` |
| `sku` | `str` | ✅ | `—` |
| `title` | `str` | ✅ | `—` |
| `price` | `float` | ✅ | `—` |
| `in_stock` | `bool` | ✅ | `—` |
| `category` | `str | None` | ❌ | `None` |





## Symboles



### `ProductCreate` (`class`)

```python
class ProductCreate(BaseModel)
```

- **Visibilité** : `public`

- **Source** : `app/models/schemas.py#L8-L14`

Payload required to register a product.


> Signature : `class ProductCreate(BaseModel)`





#### `ProductCreate.sku` (`property`)

```python
sku: str = Field(..., description='Unique stock keeping unit')
```

- **Retour** : `str`
Membre `ProductCreate.sku`.



#### `ProductCreate.title` (`property`)

```python
title: str = Field(..., description='Display name')
```

- **Retour** : `str`
Membre `ProductCreate.title`.



#### `ProductCreate.price` (`property`)

```python
price: float = Field(..., description='Unit price in EUR')
```

- **Retour** : `float`
Membre `ProductCreate.price`.



#### `ProductCreate.in_stock` (`property`)

```python
in_stock: bool = True
```

- **Retour** : `bool`
Membre `ProductCreate.in_stock`.




---

### `ProductOut` (`class`)

```python
class ProductOut(BaseModel)
```

- **Visibilité** : `public`

- **Source** : `app/models/schemas.py#L17-L25`

Public representation of a catalog product.


> Signature : `class ProductOut(BaseModel)`





#### `ProductOut.id` (`property`)

```python
id: int
```

- **Retour** : `int`
Membre `ProductOut.id`.



#### `ProductOut.sku` (`property`)

```python
sku: str
```

- **Retour** : `str`
Membre `ProductOut.sku`.



#### `ProductOut.title` (`property`)

```python
title: str
```

- **Retour** : `str`
Membre `ProductOut.title`.



#### `ProductOut.price` (`property`)

```python
price: float
```

- **Retour** : `float`
Membre `ProductOut.price`.



#### `ProductOut.in_stock` (`property`)

```python
in_stock: bool
```

- **Retour** : `bool`
Membre `ProductOut.in_stock`.



#### `ProductOut.category` (`property`)

```python
category: str | None = None
```

- **Retour** : `str | None`
Membre `ProductOut.category`.




---

