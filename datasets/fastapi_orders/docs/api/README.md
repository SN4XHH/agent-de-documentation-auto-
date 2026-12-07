# Documentation API — FastAPI Orders

Spécification générée automatiquement à partir du code source.


## Vue d'ensemble des endpoints

| Méthode | Chemin | Handler | Auth | Résumé |
|---|---|---|---|---|
| `GET` | `/orders` | `list_orders` | — | List recent orders. |
| `POST` | `/orders` | `create_order` | — | Create a new order. |
| `GET` | `/orders/{order_id}` | `get_order` | — | Fetch an order by ID. |


---

## Détails des endpoints


### `GET /orders`

- **Framework** : `fastapi`
- **Handler** : `list_orders` (`app/routes.py`)


List recent orders.



#### Paramètres

| Nom | Emplacement | Type | Requis | Description |
|---|---|---|---|---|
| `limit` | `query` | `int` | ❌ | — |




#### Exemple de requête

```bash
curl -X GET http://localhost:8000/orders
```


#### Réponses & exemple

- **HTTP 200** — Successful response (`OrderOut`)


```json
[
  {
    "id": 1,
    "customer_id": 1,
    "total_eur": 19.99,
    "status": "sample_status"
  }
]
```

---

### `POST /orders`

- **Framework** : `fastapi`
- **Handler** : `create_order` (`app/routes.py`)


Create a new order.





#### Exemple de requête

```bash
curl -X POST http://localhost:8000/orders \
  -H "Content-Type: application/json" \
  -d '{"customer_id": 1, "total_eur": 19.99}'
```

```json
{
  "customer_id": 1,
  "total_eur": 19.99
}
```


#### Réponses & exemple

- **HTTP 201** — Successful response (`OrderOut`)
- **HTTP 400** — Error response (400)


```json
{
  "id": 1,
  "customer_id": 1,
  "total_eur": 19.99,
  "status": "sample_status"
}
```

---

### `GET /orders/{order_id}`

- **Framework** : `fastapi`
- **Handler** : `get_order` (`app/routes.py`)


Fetch an order by ID.



#### Paramètres

| Nom | Emplacement | Type | Requis | Description |
|---|---|---|---|---|
| `order_id` | `path` | `int` | ✅ | — |




#### Exemple de requête

```bash
curl -X GET http://localhost:8000/orders/1
```


#### Réponses & exemple

- **HTTP 200** — Successful response (`OrderOut`)
- **HTTP 404** — Error response (404)


```json
{
  "id": 1,
  "customer_id": 1,
  "total_eur": 19.99,
  "status": "sample_status"
}
```

---

