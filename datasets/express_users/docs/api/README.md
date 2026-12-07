# Documentation API — Express Users (TS)

Spécification générée automatiquement à partir du code source.


## Vue d'ensemble des endpoints

| Méthode | Chemin | Handler | Auth | Résumé |
|---|---|---|---|---|
| `GET` | `/users` | `get_users` | — | List all users |
| `POST` | `/users` | `post_users` | 🔒 | Create a user account |


---

## Détails des endpoints


### `GET /users`

- **Framework** : `express`
- **Handler** : `get_users` (`src/routes.ts`)


Endpoint géré par `get_users` (express).





#### Exemple de requête

```bash
curl -X GET http://localhost:8000/users
```


#### Réponses & exemple

- **HTTP 200** — Successful response


```json
{
  "status": "ok"
}
```

---

### `POST /users`

- **Framework** : `express`
- **Handler** : `post_users` (`src/routes.ts`)


Endpoint géré par `post_users` (express).





#### Exemple de requête

```bash
curl -X POST http://localhost:8000/users \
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

