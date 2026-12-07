# Architecture — Go Notifications

Go Notifications est structuré autour de 1 module(s) répartis en 1 couche(s) et expose 0 endpoint(s) HTTP.

## Couches applicatives

| Couche | Modules | Fichiers | Responsabilité |
|---|---|---|---|
| `unknown` | 1 | `internal/notifier.go` | Contient 1 module(s) dédiés à la couche `unknown`. |


## Vue des composants

```mermaid
flowchart TD
  subgraph layer_unknown["Layer: unknown"]
    internal_notifier_go["internal/notifier.go"]
  end
```

## Flux d'une requête type

```mermaid
sequenceDiagram
  actor Client
  participant Entry as Entry Module
  participant Core as Core Modules
  Client->>Entry: Invoke command / call
  Entry->>Core: Process data
  Core-->>Entry: Return result
  Entry-->>Client: Output
```

Les requêtes HTTP entrent par la couche API, délèguent le traitement métier à la couche Service et s'appuient sur les schémas de domaine et la couche Données.


## Modèles & Schémas de données

```mermaid
erDiagram
  EmailNotifier {
    string SenderAddress
  }
  Notification {
    string ID
    string Channel
    string Target
    string Message
  }
```


## Décisions et conventions

- Séparation explicite en couches (API, Service, Domaine, Données).
- Contratsby/Schémas fortement typés extraits statiquement.
