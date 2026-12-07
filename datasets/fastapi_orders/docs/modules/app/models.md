# app.models

> **Chemin** : `app/models.py` · **Langage** : `python` · **Couche** : `domain` · **LOC** : 19

## Aperçu

Pydantic models for Orders API.


**Concepts clés** : layer:domain · language:python



## Dépendances

| Cible | Type | Symboles | Portée |
|---|---|---|---|
| `pydantic` | `from_import` | BaseModel | external |




## Schémas & Modèles


### `OrderCreate` (`pydantic`)


Payload to create a customer order.



| Champ | Type | Requis | Défaut |
|---|---|---|---|
| `customer_id` | `int` | ✅ | `—` |
| `total_eur` | `float` | ✅ | `—` |



### `OrderOut` (`pydantic`)


Persisted order response.



| Champ | Type | Requis | Défaut |
|---|---|---|---|
| `id` | `int` | ✅ | `—` |
| `customer_id` | `int` | ✅ | `—` |
| `total_eur` | `float` | ✅ | `—` |
| `status` | `str` | ❌ | `'pending'` |





## Symboles



### `OrderCreate` (`class`)

```python
class OrderCreate(BaseModel)
```

- **Visibilité** : `public`

- **Source** : `app/models.py#L6-L10`

Payload to create a customer order.


> Signature : `class OrderCreate(BaseModel)`





#### `OrderCreate.customer_id` (`property`)

```python
customer_id: int
```

- **Retour** : `int`
Membre `OrderCreate.customer_id`.



#### `OrderCreate.total_eur` (`property`)

```python
total_eur: float
```

- **Retour** : `float`
Membre `OrderCreate.total_eur`.




---

### `OrderOut` (`class`)

```python
class OrderOut(BaseModel)
```

- **Visibilité** : `public`

- **Source** : `app/models.py#L13-L19`

Persisted order response.


> Signature : `class OrderOut(BaseModel)`





#### `OrderOut.id` (`property`)

```python
id: int
```

- **Retour** : `int`
Membre `OrderOut.id`.



#### `OrderOut.customer_id` (`property`)

```python
customer_id: int
```

- **Retour** : `int`
Membre `OrderOut.customer_id`.



#### `OrderOut.total_eur` (`property`)

```python
total_eur: float
```

- **Retour** : `float`
Membre `OrderOut.total_eur`.



#### `OrderOut.status` (`property`)

```python
status: str = 'pending'
```

- **Retour** : `str`
Membre `OrderOut.status`.




---

