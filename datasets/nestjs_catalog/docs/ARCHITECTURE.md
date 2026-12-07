# Architecture — NestJS Catalog (TS)

NestJS Catalog (TS) est structuré autour de 1 module(s) répartis en 1 couche(s) et expose 3 endpoint(s) HTTP.

## Couches applicatives

| Couche | Modules | Fichiers | Responsabilité |
|---|---|---|---|
| `unknown` | 1 | `src/catalog.controller.ts` | Contient 1 module(s) dédiés à la couche `unknown`. |


## Vue des composants

```mermaid
flowchart TD
  subgraph layer_unknown["Layer: unknown"]
    src_catalog_controller_ts["src/catalog.controller.ts"]
  end
```

## Flux d'une requête type

```mermaid
sequenceDiagram
  actor Client
  participant API as API Layer
  Client->>API: GET /catalog
  API-->>Client: HTTP 200 / JSON
```

Les requêtes HTTP entrent par la couche API, délèguent le traitement métier à la couche Service et s'appuient sur les schémas de domaine et la couche Données.


## Modèles & Schémas de données

```mermaid
erDiagram
  CreateProductDto {
    string sku
    string name
    number price
  }
  ProductDto {
    string id
    string sku
    string name
    number price
  }
```


## Décisions et conventions

- Séparation explicite en couches (API, Service, Domaine, Données).
- Contratsby/Schémas fortement typés extraits statiquement.
