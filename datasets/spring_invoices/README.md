# Spring Invoices (Java)

## Présentation

<!-- docagent:start:presentation -->
**Spring Invoices (Java)** est un projet logiciel développé en java, documenté automatiquement par DocAgent.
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
Spring Invoices (Java)/
├── src/InvoiceController.java  (java, unknown)
```

- [`src/InvoiceController.java`](docs/modules/src/InvoiceController.md) — 2 symbole(s)
<!-- docagent:end:structure -->

## API

<!-- docagent:start:api -->
Spécification complète : [Documentation API](docs/api/README.md) · [OpenAPI 3.1](docs/api/openapi.yaml)

| Méthode | Chemin | Handler | Auth |
|---|---|---|---|
| `POST` | `/api/invoices` | `InvoiceController.createInvoice` | 🔒 |
| `GET` | `/api/invoices/{invoiceId}` | `InvoiceController.getInvoice` | — |
<!-- docagent:end:api -->

## Contribution

<!-- docagent:start:contribution -->
Créez une branche, ajoutez des tests unitaires et vérifiez la cohérence documentaire avec `docagent check`.
<!-- docagent:end:contribution -->
