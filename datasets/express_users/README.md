# Express Users (TS)

## Présentation

<!-- docagent:start:presentation -->
**Express Users (TS)** est un projet logiciel développé en typescript, documenté automatiquement par DocAgent.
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
Express Users (TS)/
├── src/routes.ts  (typescript, api)
├── src/types.ts  (typescript, domain)
```

- [`src/routes.ts`](docs/modules/src/routes.md) — 0 symbole(s)
- [`src/types.ts`](docs/modules/src/types.md) — 2 symbole(s)
<!-- docagent:end:structure -->

## API

<!-- docagent:start:api -->
Spécification complète : [Documentation API](docs/api/README.md) · [OpenAPI 3.1](docs/api/openapi.yaml)

| Méthode | Chemin | Handler | Auth |
|---|---|---|---|
| `GET` | `/users` | `get_users` | — |
| `POST` | `/users` | `post_users` | 🔒 |
<!-- docagent:end:api -->

## Contribution

<!-- docagent:start:contribution -->
Créez une branche, ajoutez des tests unitaires et vérifiez la cohérence documentaire avec `docagent check`.
<!-- docagent:end:contribution -->
