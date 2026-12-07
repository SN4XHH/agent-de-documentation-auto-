# Architecture — FastAPI Orders

FastAPI Orders est structuré autour de 2 module(s) répartis en 2 couche(s) et expose 3 endpoint(s) HTTP.

## Couches applicatives

| Couche | Modules | Fichiers | Responsabilité |
|---|---|---|---|
| `api` | 1 | `app/routes.py` | Contient 1 module(s) dédiés à la couche `api`. |
| `domain` | 1 | `app/models.py` | Contient 1 module(s) dédiés à la couche `domain`. |


## Vue des composants

```mermaid
flowchart TD
  subgraph layer_api["Layer: api"]
    app_routes_py["app/routes.py"]
  end
  subgraph layer_domain["Layer: domain"]
    app_models_py["app/models.py"]
  end
  app_routes_py --> app_models_py
```

## Flux d'une requête type

```mermaid
sequenceDiagram
  actor Client
  participant API as API Layer
  participant Data as Data / Domain Layer
  Client->>API: GET /orders
  API->>Data: Query / update models
  Data-->>API: Serialized schema
  API-->>Client: HTTP 200 / JSON
```

Les requêtes HTTP entrent par la couche API, délèguent le traitement métier à la couche Service et s'appuient sur les schémas de domaine et la couche Données.


## Modèles & Schémas de données

```mermaid
erDiagram
  OrderCreate {
    int customer_id
    float total_eur
  }
  OrderOut {
    int id
    int customer_id
    float total_eur
    str status
  }
```


## Décisions et conventions

- Séparation explicite en couches (API, Service, Domaine, Données).
- Contratsby/Schémas fortement typés extraits statiquement.
