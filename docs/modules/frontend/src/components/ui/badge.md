# frontend.src.components.ui.badge

> **Chemin** : `frontend/src/components/ui/badge.tsx` · **Langage** : `typescript` · **Couche** : `unknown` · **LOC** : 27

## Aperçu

Module `frontend/src/components/ui/badge.tsx` (typescript) appartenant à la couche `unknown`. Expose 2 symbole(s) analysé(s) statiquement.


**Concepts clés** : layer:unknown · language:typescript



## Dépendances

| Cible | Type | Symboles | Portée |
|---|---|---|---|
| `@/lib/utils` | `es_import` | cn | external |
| `react` | `es_import` | — | external |




## Schémas & Modèles


### `BadgeProps` (`ts_interface`)




| Champ | Type | Requis | Défaut |
|---|---|---|---|
| `variant` | `"default" | "success" | "warning" | "error" | "info" | "outline"` | ❌ | `—` |





## Symboles



### `BadgeProps` (`interface`)

```typescript
interface BadgeProps
```

- **Visibilité** : `public`

- **Source** : `frontend/src/components/ui/badge.tsx#L4-L6`

Symbole `BadgeProps` (interface).


> Signature : `interface BadgeProps`






---

### `Badge` (`function`)

```typescript
function Badge({ className, variant = "default", ...props }: BadgeProps)
```

- **Visibilité** : `public`

- **Source** : `frontend/src/components/ui/badge.tsx#L8-L27`

Symbole `Badge` (function).


> Signature : `function Badge({ className, variant = "default", ...props }: BadgeProps)`



| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `{ className, variant = "default", ...props }` | `BadgeProps` | ❌ | `—` | Paramètre `{ className, variant = "default", ...props }` (BadgeProps). |





---

