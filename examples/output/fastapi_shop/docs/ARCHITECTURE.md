# Architecture — FastAPI Shop (Demo)

FastAPI Shop (Demo) est structuré autour de 3 module(s) répartis en 3 couche(s) et expose 3 endpoint(s) HTTP.

## Couches applicatives

| Couche | Modules | Fichiers | Responsabilité |
|---|---|---|---|
| `api` | 1 | `app/api/routes.py` | Contient 1 module(s) dédiés à la couche `api`. |
| `domain` | 1 | `app/models/schemas.py` | Contient 1 module(s) dédiés à la couche `domain`. |
| `service` | 1 | `app/services/catalog.py` | Contient 1 module(s) dédiés à la couche `service`. |


## Vue des composants

```mermaid
flowchart TD
  subgraph layer_api["Layer: api"]
    app_api_routes_py["app/api/routes.py"]
  end
  subgraph layer_domain["Layer: domain"]
    app_models_schemas_py["app/models/schemas.py"]
  end
  subgraph layer_service["Layer: service"]
    app_services_catalog_py["app/services/catalog.py"]
  end
  app_api_routes_py --> app_models_schemas_py
  app_api_routes_py --> app_services_catalog_py
  app_services_catalog_py --> app_models_schemas_py
```

## Flux d'une requête type

```mermaid
sequenceDiagram
  actor Client
  participant API as API Layer
  participant Service as Service Layer
  participant Data as Data / Domain Layer
  Client->>API: GET /products
  API->>Service: Validate & dispatch
  Service->>Data: Load / persist entities
  Data-->>Service: Domain model / result
  Service-->>API: DTO / response payload
  API-->>Client: HTTP 200 / JSON
```

Les requêtes HTTP entrent par la couche API, délèguent le traitement métier à la couche Service et s'appuient sur les schémas de domaine et la couche Données.


## Modèles & Schémas de données

```mermaid
erDiagram
  ProductCreate {
    str sku
    str title
    float price
    bool in_stock
  }
  ProductOut {
    int id
    str sku
    str title
    float price
    bool in_stock
    str___None category
  }
```


## Décisions et conventions

- Séparation explicite en couches (API, Service, Domaine, Données).
- Contratsby/Schémas fortement typés extraits statiquement.
