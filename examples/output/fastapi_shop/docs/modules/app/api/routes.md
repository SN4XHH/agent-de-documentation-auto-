# app.api.routes

> **Chemin** : `app/api/routes.py` · **Langage** : `python` · **Couche** : `api` · **LOC** : 38

## Aperçu

FastAPI HTTP endpoints for FastAPI Shop.


**Concepts clés** : layer:api · language:python



## Dépendances

| Cible | Type | Symboles | Portée |
|---|---|---|---|
| `__future__` | `from_import` | annotations | external |
| `app.models.schemas` | `from_import` | ProductCreate, ProductOut | external |
| `app.services.catalog` | `from_import` | CatalogService | external |
| `fastapi` | `from_import` | APIRouter, Depends, HTTPException | external |





## Symboles



### `get_current_admin` (`function`)

```python
def get_current_admin() -> str
```

- **Visibilité** : `public`
- **Retour** : `str`
- **Source** : `app/api/routes.py#L13-L15`

Resolve authenticated admin identity.


> Signature : `def get_current_admin() -> str`






---

### `list_products` (`function`)

```python
async def list_products(in_stock: bool = False) -> list[ProductOut]
```

- **Visibilité** : `public`
- **Retour** : `list[ProductOut]`
- **Source** : `app/api/routes.py#L19-L21`

List catalog products.


> Signature : `async def list_products(in_stock: bool = False) -> list[ProductOut]`



| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `in_stock` | `bool` | ❌ | `False` | Paramètre `in_stock` (bool). |





---

### `create_product` (`function`)

```python
async def create_product(payload: ProductCreate, admin: str = Depends(get_current_admin)) -> ProductOut
```

- **Visibilité** : `public`
- **Retour** : `ProductOut`
- **Source** : `app/api/routes.py#L25-L32`

Create a new product in the catalog.


> Signature : `async def create_product(payload: ProductCreate, admin: str = Depends(get_current_admin)) -> ProductOut`



| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `payload` | `ProductCreate` | ✅ | `—` | Paramètre `payload` (ProductCreate). |
| `admin` | `str` | ❌ | `Depends(get_current_admin)` | Paramètre `admin` (str). |





---

### `get_product` (`function`)

```python
async def get_product(product_id: int) -> ProductOut
```

- **Visibilité** : `public`
- **Retour** : `ProductOut`
- **Source** : `app/api/routes.py#L36-L38`

Retrieve a single product by ID.


> Signature : `async def get_product(product_id: int) -> ProductOut`



| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `product_id` | `int` | ✅ | `—` | Paramètre `product_id` (int). |





---

