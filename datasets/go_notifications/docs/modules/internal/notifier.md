# internal.notifier

> **Chemin** : `internal/notifier.go` · **Langage** : `go` · **Couche** : `unknown` · **LOC** : 30

## Aperçu

Module `internal/notifier.go` (go) appartenant à la couche `unknown`. Expose 4 symbole(s) analysé(s) statiquement.


**Concepts clés** : layer:unknown · language:go



## Dépendances

| Cible | Type | Symboles | Portée |
|---|---|---|---|
| `context` | `go_import` | — | external |
| `fmt` | `go_import` | — | external |




## Schémas & Modèles


### `EmailNotifier` (`go_struct`)


EmailNotifier sends notifications via SMTP.



| Champ | Type | Requis | Défaut |
|---|---|---|---|
| `SenderAddress` | `string` | ✅ | `—` |



### `Notification` (`go_struct`)


Notification represents an outbound user notification.



| Champ | Type | Requis | Défaut |
|---|---|---|---|
| `ID` | `string` | ✅ | `—` |
| `Channel` | `string` | ✅ | `—` |
| `Target` | `string` | ✅ | `—` |
| `Message` | `string` | ✅ | `—` |





## Symboles



### `Notification` (`struct`)

```go
type Notification struct
```

- **Visibilité** : `public`

- **Source** : `internal/notifier.go#L9-L14`

Notification represents an outbound user notification.


> Signature : `type Notification struct`






---

### `Notifier` (`interface`)

```go
type Notifier interface
```

- **Visibilité** : `public`

- **Source** : `internal/notifier.go#L17-L19`

Notifier dispatches notifications across channels.


> Signature : `type Notifier interface`






---

### `EmailNotifier` (`struct`)

```go
type EmailNotifier struct
```

- **Visibilité** : `public`

- **Source** : `internal/notifier.go#L22-L24`

EmailNotifier sends notifications via SMTP.


> Signature : `type EmailNotifier struct`






---

### `EmailNotifier.Send` (`method`)

```go
func (e *EmailNotifier) Send(ctx context.Context, msg Notification) error
```

- **Visibilité** : `public`
- **Retour** : `error`
- **Source** : `internal/notifier.go#L27-L30`

Send dispatches an email notification.


> Signature : `func (e *EmailNotifier) Send(ctx context.Context, msg Notification) error`



| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `ctx` | `context.Context` | ✅ | `—` | Paramètre `ctx` (context.Context). |
| `msg` | `Notification` | ✅ | `—` | Paramètre `msg` (Notification). |





---

