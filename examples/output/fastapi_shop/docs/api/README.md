# Documentation API — FastAPI Shop (Demo)

Spécification générée automatiquement à partir du code source.


## Vue d'ensemble des endpoints

| Méthode | Chemin | Handler | Auth | Résumé |
|---|---|---|---|---|
| `GET` | `/products` | `list_products` | — | List catalog products. |
| `POST` | `/products` | `create_product` | — | Create a new product in the catalog. |
| `GET` | `/products/{product_id}` | `get_product` | — | Retrieve a single product by ID. |


---

## Détails des endpoints


### `GET /products`

- **Framework** : `fastapi`
- **Handler** : `list_products` (`app/api/routes.py`)


List catalog products.



#### Paramètres

| Nom | Emplacement | Type | Requis | Description |
|---|---|---|---|---|
| `in_stock` | `query` | `bool` | ❌ | — |




#### Exemple de requête

```bash
curl -X GET http://localhost:8000/products
```


#### Réponses & exemple

- **HTTP 200** — Successful response (`ProductOut`)


```json
[
  {
    "id": 1,
    "sku": "sample_sku",
    "title": "sample_title",
    "price": 19.99,
    "in_stock": true,
    "category": "sample_category"
  }
]
```

---

### `POST /products`

- **Framework** : `fastapi`
- **Handler** : `create_product` (`app/api/routes.py`)


Create a new product in the catalog.





#### Exemple de requête

```bash
curl -X POST http://localhost:8000/products \
  -H "Content-Type: application/json" \
  -d '{"sku": "sample_sku", "title": "sample_title", "price": 19.99, "in_stock": true}'
```

```json
{
  "sku": "sample_sku",
  "title": "sample_title",
  "price": 19.99,
  "in_stock": true
}
```


#### Réponses & exemple

- **HTTP 201** — Successful response (`ProductOut`)
- **HTTP 400** — Error response (400)


```json
{
  "id": 1,
  "sku": "sample_sku",
  "title": "sample_title",
  "price": 19.99,
  "in_stock": true,
  "category": "sample_category"
}
```

---

### `GET /products/{product_id}`

- **Framework** : `fastapi`
- **Handler** : `get_product` (`app/api/routes.py`)


Retrieve a single product by ID.



#### Paramètres

| Nom | Emplacement | Type | Requis | Description |
|---|---|---|---|---|
| `product_id` | `path` | `int` | ✅ | — |




#### Exemple de requête

```bash
curl -X GET http://localhost:8000/products/1
```


#### Réponses & exemple

- **HTTP 200** — Successful response (`ProductOut`)
- **HTTP 404** — Error response (404)


```json
{
  "id": 1,
  "sku": "sample_sku",
  "title": "sample_title",
  "price": 19.99,
  "in_stock": true,
  "category": "sample_category"
}
```

---

