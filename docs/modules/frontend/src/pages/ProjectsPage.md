# frontend.src.pages.ProjectsPage

> **Chemin** : `frontend/src/pages/ProjectsPage.tsx` · **Langage** : `typescript` · **Couche** : `unknown` · **LOC** : 126

## Aperçu

Module `frontend/src/pages/ProjectsPage.tsx` (typescript) appartenant à la couche `unknown`. Expose 2 symbole(s) analysé(s) statiquement.


**Concepts clés** : layer:unknown · language:typescript



## Dépendances

| Cible | Type | Symboles | Portée |
|---|---|---|---|
| `@/components/ui/badge` | `es_import` | Badge | external |
| `@/components/ui/button` | `es_import` | Button | external |
| `@/components/ui/card` | `es_import` | Card, CardContent, CardHeader, CardTitle | external |
| `@/components/ui/input` | `es_import` | Input | external |
| `@/lib/api` | `es_import` | api, Project | external |
| `lucide-react` | `es_import` | Trash2, CheckCircle2 | external |
| `react` | `es_import` | FormEvent, useState | external |




## Schémas & Modèles


### `Props` (`ts_interface`)




| Champ | Type | Requis | Défaut |
|---|---|---|---|
| `t` | `Record<string, string>` | ✅ | `—` |
| `projects` | `Project[]` | ✅ | `—` |
| `activeProjectId` | `string | null` | ✅ | `—` |
| `onSelectProject` | `(id: string) => void` | ✅ | `—` |
| `onRefresh` | `() => Promise<void>` | ✅ | `—` |





## Symboles



### `Props` (`interface`)

```typescript
interface Props
```

- **Visibilité** : `internal`

- **Source** : `frontend/src/pages/ProjectsPage.tsx#L9-L15`

Symbole `Props` (interface).


> Signature : `interface Props`






---

### `ProjectsPage` (`function`)

```typescript
function ProjectsPage({ t, projects, activeProjectId, onSelectProject, onRefresh }: Props)
```

- **Visibilité** : `public`

- **Source** : `frontend/src/pages/ProjectsPage.tsx#L17-L126`

Symbole `ProjectsPage` (function).


> Signature : `function ProjectsPage({ t, projects, activeProjectId, onSelectProject, onRefresh }: Props)`



| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `{ t, projects, activeProjectId, onSelectProject, onRefresh }` | `Props` | ✅ | `—` | Paramètre `{ t, projects, activeProjectId, onSelectProject, onRefresh }` (Props). |





---

