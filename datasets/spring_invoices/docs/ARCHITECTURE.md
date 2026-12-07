# Architecture — Spring Invoices (Java)

Spring Invoices (Java) est structuré autour de 1 module(s) répartis en 1 couche(s) et expose 2 endpoint(s) HTTP.

## Couches applicatives

| Couche | Modules | Fichiers | Responsabilité |
|---|---|---|---|
| `unknown` | 1 | `src/InvoiceController.java` | Contient 1 module(s) dédiés à la couche `unknown`. |


## Vue des composants

```mermaid
flowchart TD
  subgraph layer_unknown["Layer: unknown"]
    src_InvoiceController_java["src/InvoiceController.java"]
  end
```

## Flux d'une requête type

```mermaid
sequenceDiagram
  actor Client
  participant API as API Layer
  Client->>API: POST /api/invoices
  API-->>Client: HTTP 200 / JSON
```

Les requêtes HTTP entrent par la couche API, délèguent le traitement métier à la couche Service et s'appuient sur les schémas de domaine et la couche Données.


## Modèles & Schémas de données

```mermaid
erDiagram
  InvoiceDto {
    String id
    Double amount
  }
```


## Décisions et conventions

- Séparation explicite en couches (API, Service, Domaine, Données).
- Contratsby/Schémas fortement typés extraits statiquement.
