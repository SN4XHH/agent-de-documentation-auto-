# Documentation API — JS Webhooks (Express)

Spécification générée automatiquement à partir du code source.


## Vue d'ensemble des endpoints

| Méthode | Chemin | Handler | Auth | Résumé |
|---|---|---|---|---|
| `GET` | `/webhooks` | `res` | — | List registered webhooks |
| `POST` | `/webhooks` | `res` | 🔒 | Register a webhook endpoint |
| `DELETE` | `/webhooks/{webhookId}` | `res` | 🔒 | Delete a webhook by ID |


---

## Détails des endpoints


### `GET /webhooks`

- **Framework** : `express`
- **Handler** : `res` (`src/webhooks.js`)


Endpoint géré par `res` (express).



#### Paramètres

| Nom | Emplacement | Type | Requis | Description |
|---|---|---|---|---|
| `active` | `query` | `string` | ❌ | — |




#### Exemple de requête

```bash
curl -X GET http://localhost:8000/webhooks
```


#### Réponses & exemple

- **HTTP 200** — Successful response


```json
{
  "status": "ok"
}
```

---

### `POST /webhooks`

- **Framework** : `express`
- **Handler** : `res` (`src/webhooks.js`)


Endpoint géré par `res` (express).



#### Paramètres

| Nom | Emplacement | Type | Requis | Description |
|---|---|---|---|---|
| `active` | `query` | `string` | ❌ | — |




#### Exemple de requête

```bash
curl -X POST http://localhost:8000/webhooks \
  -H "Authorization: Bearer <token>"
```


#### Réponses & exemple

- **HTTP 201** — Successful response


```json
{
  "status": "ok"
}
```

---

### `DELETE /webhooks/{webhookId}`

- **Framework** : `express`
- **Handler** : `res` (`src/webhooks.js`)


Endpoint géré par `res` (express).



#### Paramètres

| Nom | Emplacement | Type | Requis | Description |
|---|---|---|---|---|
| `webhookId` | `path` | `string` | ✅ | — |




#### Exemple de requête

```bash
curl -X DELETE http://localhost:8000/webhooks/1 \
  -H "Authorization: Bearer <token>"
```


#### Réponses & exemple

- **HTTP 200** — Successful response


```json
{
  "status": "ok"
}
```

---

