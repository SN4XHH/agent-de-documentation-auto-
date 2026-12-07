# Architecture — Express Users (TS)

Express Users (TS) est structuré autour de 2 module(s) répartis en 2 couche(s) et expose 2 endpoint(s) HTTP.

## Couches applicatives

| Couche | Modules | Fichiers | Responsabilité |
|---|---|---|---|
| `api` | 1 | `src/routes.ts` | Contient 1 module(s) dédiés à la couche `api`. |
| `domain` | 1 | `src/types.ts` | Contient 1 module(s) dédiés à la couche `domain`. |


## Vue des composants

```mermaid
flowchart TD
  subgraph layer_api["Layer: api"]
    src_routes_ts["src/routes.ts"]
  end
  subgraph layer_domain["Layer: domain"]
    src_types_ts["src/types.ts"]
  end
```

## Flux d'une requête type

```mermaid
sequenceDiagram
  actor Client
  participant API as API Layer
  participant Data as Data / Domain Layer
  Client->>API: GET /users
  API->>Data: Query / update models
  Data-->>API: Serialized schema
  API-->>Client: HTTP 200 / JSON
```

Les requêtes HTTP entrent par la couche API, délèguent le traitement métier à la couche Service et s'appuient sur les schémas de domaine et la couche Données.


## Modèles & Schémas de données

```mermaid
erDiagram
  CreateUserDto {
    string email
    string displayName
  }
  UserDto {
    string id
    string email
    string displayName
  }
```


## Décisions et conventions

- Séparation explicite en couches (API, Service, Domaine, Données).
- Contratsby/Schémas fortement typés extraits statiquement.
