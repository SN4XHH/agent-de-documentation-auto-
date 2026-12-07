# NestJS Catalog (TS)

## Présentation

<!-- docagent:start:presentation -->
**NestJS Catalog (TS)** est un projet logiciel développé en typescript, documenté automatiquement par DocAgent.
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
NestJS Catalog (TS)/
├── src/catalog.controller.ts  (typescript, unknown)
```

- [`src/catalog.controller.ts`](docs/modules/src/catalog.controller.md) — 3 symbole(s)
<!-- docagent:end:structure -->

## API

<!-- docagent:start:api -->
Spécification complète : [Documentation API](docs/api/README.md) · [OpenAPI 3.1](docs/api/openapi.yaml)

| Méthode | Chemin | Handler | Auth |
|---|---|---|---|
| `GET` | `/catalog` | `CatalogController.findAll` | — |
| `POST` | `/catalog` | `CatalogController.create` | 🔒 |
| `GET` | `/catalog/{id}` | `CatalogController.findOne` | — |
<!-- docagent:end:api -->

## Contribution

<!-- docagent:start:contribution -->
Créez une branche, ajoutez des tests unitaires et vérifiez la cohérence documentaire avec `docagent check`.
<!-- docagent:end:contribution -->
