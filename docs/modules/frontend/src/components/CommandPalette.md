# frontend.src.components.CommandPalette

> **Chemin** : `frontend/src/components/CommandPalette.tsx` · **Langage** : `typescript` · **Couche** : `unknown` · **LOC** : 101

## Aperçu

Module `frontend/src/components/CommandPalette.tsx` (typescript) appartenant à la couche `unknown`. Expose 2 symbole(s) analysé(s) statiquement.


**Concepts clés** : layer:unknown · language:typescript



## Dépendances

| Cible | Type | Symboles | Portée |
|---|---|---|---|
| `@/lib/api` | `es_import` | Project | external |
| `lucide-react` | `es_import` | Search | external |
| `react` | `es_import` | useEffect, useState | external |




## Schémas & Modèles


### `CommandPaletteProps` (`ts_interface`)




| Champ | Type | Requis | Défaut |
|---|---|---|---|
| `open` | `boolean` | ✅ | `—` |
| `onClose` | `() => void` | ✅ | `—` |
| `pages` | `Array<{ key: string; label: string }>` | ✅ | `—` |
| `projects` | `Project[]` | ✅ | `—` |
| `onSelectPage` | `(key: string) => void` | ✅ | `—` |
| `onSelectProject` | `(id: string) => void` | ✅ | `—` |





## Symboles



### `CommandPaletteProps` (`interface`)

```typescript
interface CommandPaletteProps
```

- **Visibilité** : `internal`

- **Source** : `frontend/src/components/CommandPalette.tsx#L5-L12`

Symbole `CommandPaletteProps` (interface).


> Signature : `interface CommandPaletteProps`






---

### `CommandPalette` (`function`)

```typescript
function CommandPalette({ open, onClose, pages, projects, onSelectPage, onSelectProject, }: CommandPaletteProps)
```

- **Visibilité** : `public`

- **Source** : `frontend/src/components/CommandPalette.tsx#L14-L101`

Symbole `CommandPalette` (function).


> Signature : `function CommandPalette({
  open,
  onClose,
  pages,
  projects,
  onSelectPage,
  onSelectProject,
}: CommandPaletteProps)`



| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `{ open, onClose, pages, projects, onSelectPage, onSelectProject, }` | `CommandPaletteProps` | ✅ | `—` | — |





---

