# Documentation API — Express Tasks (Demo)

Spécification générée automatiquement à partir du code source.


## Vue d'ensemble des endpoints

| Méthode | Chemin | Handler | Auth | Résumé |
|---|---|---|---|---|
| `GET` | `/tasks` | `get_tasks` | — | List tasks with optional status filter |
| `POST` | `/tasks` | `post_tasks` | 🔒 | Create a new task |
| `GET` | `/tasks/{taskId}` | `get_tasks_taskId` | — | Fetch task by ID |


---

## Détails des endpoints


### `GET /tasks`

- **Framework** : `express`
- **Handler** : `get_tasks` (`src/routes/tasks.ts`)


Endpoint géré par `get_tasks` (express).



#### Paramètres

| Nom | Emplacement | Type | Requis | Description |
|---|---|---|---|---|
| `status` | `query` | `string` | ❌ | — |




#### Exemple de requête

```bash
curl -X GET http://localhost:8000/tasks
```


#### Réponses & exemple

- **HTTP 200** — Successful response
- **HTTP 400** — Error response (400)
- **HTTP 404** — Error response (404)


```json
{
  "status": "ok"
}
```

---

### `POST /tasks`

- **Framework** : `express`
- **Handler** : `post_tasks` (`src/routes/tasks.ts`)


Endpoint géré par `post_tasks` (express).





#### Exemple de requête

```bash
curl -X POST http://localhost:8000/tasks \
  -H "Authorization: Bearer <token>"
```


#### Réponses & exemple

- **HTTP 201** — Successful response
- **HTTP 400** — Error response (400)
- **HTTP 404** — Error response (404)


```json
{
  "status": "ok"
}
```

---

### `GET /tasks/{taskId}`

- **Framework** : `express`
- **Handler** : `get_tasks_taskId` (`src/routes/tasks.ts`)


Endpoint géré par `get_tasks_taskId` (express).



#### Paramètres

| Nom | Emplacement | Type | Requis | Description |
|---|---|---|---|---|
| `taskId` | `path` | `string` | ✅ | — |




#### Exemple de requête

```bash
curl -X GET http://localhost:8000/tasks/1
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

