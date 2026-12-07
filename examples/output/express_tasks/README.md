# Express Tasks API

## Présentation

<!-- docagent:start:presentation -->
**Express Tasks (Demo)** est un projet logiciel développé en typescript, documenté automatiquement par DocAgent.
<!-- docagent:end:presentation -->

## Installation

<!-- docagent:start:installation -->
Installez les dépendances du projet puis configurez les variables d'environnement requises (`.env`).
<!-- docagent:end:installation -->

## Utilisation

<!-- docagent:start:utilisation -->
Exécutez le point d'entrée principal du projet ou consultez la documentation API dans `docs/api/README.md`.
<!-- docagent:end:utilisation -->

## Structure du projet

<!-- docagent:start:structure -->
```text
Express Tasks (Demo)/
├── src/models/task.ts  (typescript, domain)
├── src/routes/tasks.ts  (typescript, api)
├── src/services/taskService.ts  (typescript, service)
```

- [`src/models/task.ts`](docs/modules/src/models/task.md) — 2 symbole(s)
- [`src/routes/tasks.ts`](docs/modules/src/routes/tasks.md) — 0 symbole(s)
- [`src/services/taskService.ts`](docs/modules/src/services/taskService.md) — 1 symbole(s)
<!-- docagent:end:structure -->

## API

<!-- docagent:start:api -->
Spécification complète : [Documentation API](docs/api/README.md) · [OpenAPI 3.1](docs/api/openapi.yaml)

| Méthode | Chemin | Handler | Auth |
|---|---|---|---|
| `GET` | `/tasks` | `get_tasks` | — |
| `POST` | `/tasks` | `post_tasks` | 🔒 |
| `GET` | `/tasks/{taskId}` | `get_tasks_taskId` | — |
<!-- docagent:end:api -->

## Contribution

<!-- docagent:start:contribution -->
Créez une branche, ajoutez des tests unitaires et vérifiez la cohérence documentaire avec `docagent check`.
<!-- docagent:end:contribution -->
