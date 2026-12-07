# app.routes

> **Chemin** : `app/routes.py` · **Langage** : `python` · **Couche** : `api` · **LOC** : 27

## Aperçu

FastAPI routes for order management.


**Concepts clés** : layer:api · language:python



## Dépendances

| Cible | Type | Symboles | Portée |
|---|---|---|---|
| `app.models` | `from_import` | OrderCreate, OrderOut | external |
| `fastapi` | `from_import` | APIRouter, HTTPException | external |





## Symboles



### `list_orders` (`function`)

```python
async def list_orders(limit: int = 20) -> list[OrderOut]
```

- **Visibilité** : `public`
- **Retour** : `list[OrderOut]`
- **Source** : `app/routes.py#L11-L13`

List recent orders.


> Signature : `async def list_orders(limit: int = 20) -> list[OrderOut]`



| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `limit` | `int` | ❌ | `20` | Paramètre `limit` (int). |





---

### `create_order` (`function`)

```python
async def create_order(payload: OrderCreate) -> OrderOut
```

- **Visibilité** : `public`
- **Retour** : `OrderOut`
- **Source** : `app/routes.py#L17-L21`

Create a new order.


> Signature : `async def create_order(payload: OrderCreate) -> OrderOut`



| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `payload` | `OrderCreate` | ✅ | `—` | Paramètre `payload` (OrderCreate). |





---

### `get_order` (`function`)

```python
async def get_order(order_id: int) -> OrderOut
```

- **Visibilité** : `public`
- **Retour** : `OrderOut`
- **Source** : `app/routes.py#L25-L27`

Fetch an order by ID.


> Signature : `async def get_order(order_id: int) -> OrderOut`



| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `order_id` | `int` | ✅ | `—` | Paramètre `order_id` (int). |





---

