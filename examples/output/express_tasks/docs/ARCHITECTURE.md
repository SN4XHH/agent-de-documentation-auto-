# Architecture — Express Tasks (Demo)

Express Tasks (Demo) est structuré autour de 3 module(s) répartis en 3 couche(s) et expose 3 endpoint(s) HTTP.

## Couches applicatives

| Couche | Modules | Fichiers | Responsabilité |
|---|---|---|---|
| `api` | 1 | `src/routes/tasks.ts` | Contient 1 module(s) dédiés à la couche `api`. |
| `domain` | 1 | `src/models/task.ts` | Contient 1 module(s) dédiés à la couche `domain`. |
| `service` | 1 | `src/services/taskService.ts` | Contient 1 module(s) dédiés à la couche `service`. |


## Vue des composants

```mermaid
flowchart TD
  subgraph layer_api["Layer: api"]
    src_routes_tasks_ts["src/routes/tasks.ts"]
  end
  subgraph layer_domain["Layer: domain"]
    src_models_task_ts["src/models/task.ts"]
  end
  subgraph layer_service["Layer: service"]
    src_services_taskService_ts["src/services/taskService.ts"]
  end
```

## Flux d'une requête type

```mermaid
sequenceDiagram
  actor Client
  participant API as API Layer
  participant Service as Service Layer
  participant Data as Data / Domain Layer
  Client->>API: GET /tasks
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
  CreateTaskDto {
    string title
    number priority
  }
  TaskDto {
    string id
    string title
    boolean completed
  }
```


## Décisions et conventions

- Séparation explicite en couches (API, Service, Domaine, Données).
- Contratsby/Schémas fortement typés extraits statiquement.
