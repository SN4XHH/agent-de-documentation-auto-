# Architecture — Flask Inventory

Flask Inventory est structuré autour de 1 module(s) répartis en 1 couche(s) et expose 3 endpoint(s) HTTP.

## Couches applicatives

| Couche | Modules | Fichiers | Responsabilité |
|---|---|---|---|
| `api` | 1 | `app/routes.py` | Contient 1 module(s) dédiés à la couche `api`. |


## Vue des composants

```mermaid
flowchart TD
  subgraph layer_api["Layer: api"]
    app_routes_py["app/routes.py"]
  end
```

## Flux d'une requête type

```mermaid
sequenceDiagram
  actor Client
  participant API as API Layer
  Client->>API: GET /inventory/items
  API-->>Client: HTTP 200 / JSON
```

Les requêtes HTTP entrent par la couche API, délèguent le traitement métier à la couche Service et s'appuient sur les schémas de domaine et la couche Données.



## Décisions et conventions

- Séparation explicite en couches (API, Service, Domaine, Données).
- Contratsby/Schémas fortement typés extraits statiquement.
