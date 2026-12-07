# Documentation API — Flask Inventory

Spécification générée automatiquement à partir du code source.


## Vue d'ensemble des endpoints

| Méthode | Chemin | Handler | Auth | Résumé |
|---|---|---|---|---|
| `GET` | `/inventory/items` | `list_items` | — | List all inventory items. |
| `DELETE` | `/inventory/items/{item_id}` | `item_detail` | — | Fetch or delete an inventory item by ID. |
| `GET` | `/inventory/items/{item_id}` | `item_detail` | — | Fetch or delete an inventory item by ID. |


---

## Détails des endpoints


### `GET /inventory/items`

- **Framework** : `flask`
- **Handler** : `list_items` (`app/routes.py`)


List all inventory items.





#### Exemple de requête

```bash
curl -X GET http://localhost:8000/inventory/items
```


#### Réponses & exemple

- **HTTP 200** — Successful response


```json
{
  "status": "ok"
}
```

---

### `DELETE /inventory/items/{item_id}`

- **Framework** : `flask`
- **Handler** : `item_detail` (`app/routes.py`)


Fetch or delete an inventory item by ID.



#### Paramètres

| Nom | Emplacement | Type | Requis | Description |
|---|---|---|---|---|
| `item_id` | `path` | `str` | ✅ | — |




#### Exemple de requête

```bash
curl -X DELETE http://localhost:8000/inventory/items/1
```


#### Réponses & exemple

- **HTTP 200** — Successful response
- **HTTP 404** — Error response (404)


```json
{
  "status": "ok"
}
```

---

### `GET /inventory/items/{item_id}`

- **Framework** : `flask`
- **Handler** : `item_detail` (`app/routes.py`)


Fetch or delete an inventory item by ID.



#### Paramètres

| Nom | Emplacement | Type | Requis | Description |
|---|---|---|---|---|
| `item_id` | `path` | `str` | ✅ | — |




#### Exemple de requête

```bash
curl -X GET http://localhost:8000/inventory/items/1
```


#### Réponses & exemple

- **HTTP 200** — Successful response
- **HTTP 404** — Error response (404)


```json
{
  "status": "ok"
}
```

---

