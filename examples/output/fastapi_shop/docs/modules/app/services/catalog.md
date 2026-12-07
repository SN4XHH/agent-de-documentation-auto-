# app.services.catalog

> **Chemin** : `app/services/catalog.py` · **Langage** : `python` · **Couche** : `service` · **LOC** : 23

## Aperçu

Catalog business service.


**Concepts clés** : layer:service · language:python



## Dépendances

| Cible | Type | Symboles | Portée |
|---|---|---|---|
| `__future__` | `from_import` | annotations | external |
| `app.models.schemas` | `from_import` | ProductCreate, ProductOut | external |





## Symboles



### `CatalogService` (`class`)

```python
class CatalogService
```

- **Visibilité** : `public`

- **Source** : `app/services/catalog.py#L8-L23`

Manages in-memory product catalog operations.


> Signature : `class CatalogService`





#### `CatalogService.list_products` (`method`)

```python
def list_products(only_in_stock: bool = False) -> list[ProductOut]
```

- **Retour** : `list[ProductOut]`
Return all products optionally filtered by stock availability.


| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `only_in_stock` | `bool` | ❌ | `False` | Paramètre `only_in_stock`. |



#### `CatalogService.create_product` (`method`)

```python
def create_product(payload: ProductCreate) -> ProductOut
```

- **Retour** : `ProductOut`
Persist a new product in the catalog.


| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `payload` | `ProductCreate` | ✅ | `—` | Paramètre `payload`. |




---

