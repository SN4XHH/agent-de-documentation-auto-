# Documentation API — NestJS Catalog (TS)

Spécification générée automatiquement à partir du code source.


## Vue d'ensemble des endpoints

| Méthode | Chemin | Handler | Auth | Résumé |
|---|---|---|---|---|
| `GET` | `/catalog` | `CatalogController.findAll` | — | — |
| `POST` | `/catalog` | `CatalogController.create` | 🔒 | — |
| `GET` | `/catalog/{id}` | `CatalogController.findOne` | — | — |


---

## Détails des endpoints


### `GET /catalog`

- **Framework** : `nestjs`
- **Handler** : `CatalogController.findAll` (`src/catalog.controller.ts`)
- **Tags** : Catalog

Endpoint géré par `CatalogController.findAll` (nestjs).





#### Exemple de requête

```bash
curl -X GET http://localhost:8000/catalog
```


#### Réponses & exemple

- **HTTP 200** — Successful response (`ProductDto[]`)


```json
{
  "status": "ok"
}
```

---

### `POST /catalog`

- **Framework** : `nestjs`
- **Handler** : `CatalogController.create` (`src/catalog.controller.ts`)
- **Tags** : Catalog

Endpoint géré par `CatalogController.create` (nestjs).





#### Exemple de requête

```bash
curl -X POST http://localhost:8000/catalog \
  -H "Authorization: Bearer <token>" \
  -H "Content-Type: application/json" \
  -d '{"sku": "sample_sku", "name": "sample_name", "price": 19.99}'
```

```json
{
  "sku": "sample_sku",
  "name": "sample_name",
  "price": 19.99
}
```


#### Réponses & exemple

- **HTTP 201** — Successful response (`ProductDto`)


```json
{
  "id": "sample_id",
  "sku": "sample_sku",
  "name": "sample_name",
  "price": 19.99
}
```

---

### `GET /catalog/{id}`

- **Framework** : `nestjs`
- **Handler** : `CatalogController.findOne` (`src/catalog.controller.ts`)
- **Tags** : Catalog

Endpoint géré par `CatalogController.findOne` (nestjs).



#### Paramètres

| Nom | Emplacement | Type | Requis | Description |
|---|---|---|---|---|
| `id` | `path` | `string` | ✅ | — |




#### Exemple de requête

```bash
curl -X GET http://localhost:8000/catalog/1
```


#### Réponses & exemple

- **HTTP 200** — Successful response (`ProductDto`)


```json
{
  "id": "sample_id",
  "sku": "sample_sku",
  "name": "sample_name",
  "price": 19.99
}
```

---

