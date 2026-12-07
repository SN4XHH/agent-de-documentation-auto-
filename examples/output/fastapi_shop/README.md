# FastAPI Shop

## Présentation

<!-- docagent:start:presentation -->
**FastAPI Shop (Demo)** est un projet logiciel développé en python, documenté automatiquement par DocAgent.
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
FastAPI Shop (Demo)/
├── app/api/routes.py  (python, api)
├── app/models/schemas.py  (python, domain)
├── app/services/catalog.py  (python, service)
```

- [`app/api/routes.py`](docs/modules/app/api/routes.md) — 4 symbole(s)
- [`app/models/schemas.py`](docs/modules/app/models/schemas.md) — 2 symbole(s)
- [`app/services/catalog.py`](docs/modules/app/services/catalog.md) — 1 symbole(s)
<!-- docagent:end:structure -->

## API

<!-- docagent:start:api -->
Spécification complète : [Documentation API](docs/api/README.md) · [OpenAPI 3.1](docs/api/openapi.yaml)

| Méthode | Chemin | Handler | Auth |
|---|---|---|---|
| `GET` | `/products` | `list_products` | — |
| `POST` | `/products` | `create_product` | — |
| `GET` | `/products/{product_id}` | `get_product` | — |
<!-- docagent:end:api -->

## Contribution

<!-- docagent:start:contribution -->
Créez une branche, ajoutez des tests unitaires et vérifiez la cohérence documentaire avec `docagent check`.
<!-- docagent:end:contribution -->
