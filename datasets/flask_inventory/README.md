# Flask Inventory

## Présentation

<!-- docagent:start:presentation -->
**Flask Inventory** est un projet logiciel développé en python, documenté automatiquement par DocAgent.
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
Flask Inventory/
├── app/routes.py  (python, api)
```

- [`app/routes.py`](docs/modules/app/routes.md) — 2 symbole(s)
<!-- docagent:end:structure -->

## API

<!-- docagent:start:api -->
Spécification complète : [Documentation API](docs/api/README.md) · [OpenAPI 3.1](docs/api/openapi.yaml)

| Méthode | Chemin | Handler | Auth |
|---|---|---|---|
| `GET` | `/inventory/items` | `list_items` | — |
| `DELETE` | `/inventory/items/{item_id}` | `item_detail` | — |
| `GET` | `/inventory/items/{item_id}` | `item_detail` | — |
<!-- docagent:end:api -->

## Contribution

<!-- docagent:start:contribution -->
Créez une branche, ajoutez des tests unitaires et vérifiez la cohérence documentaire avec `docagent check`.
<!-- docagent:end:contribution -->
