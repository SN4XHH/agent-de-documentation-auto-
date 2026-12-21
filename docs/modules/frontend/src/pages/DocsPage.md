# frontend.src.pages.DocsPage

> **Chemin** : `frontend/src/pages/DocsPage.tsx` · **Langage** : `typescript` · **Couche** : `unknown` · **LOC** : 586

## Aperçu

Module `frontend/src/pages/DocsPage.tsx` (typescript) appartenant à la couche `unknown`. Expose 2 symbole(s) analysé(s) statiquement.


**Concepts clés** : layer:unknown · language:typescript



## Dépendances

| Cible | Type | Symboles | Portée |
|---|---|---|---|
| `@/components/MermaidDiagram` | `es_import` | MermaidDiagram | external |
| `@/components/ui/badge` | `es_import` | Badge | external |
| `@/components/ui/button` | `es_import` | Button | external |
| `@/components/ui/card` | `es_import` | Card, CardContent, CardHeader, CardTitle | external |
| `@/components/ui/input` | `es_import` | Input | external |
| `@/lib/api` | `es_import` | api, DocumentDetail, DocumentSummary, DriftIssue, Job, Project, ProjectHealth | external |
| `lucide-react` | `es_import` | AlertTriangle, Clock, FileCode2, History, RefreshCw, Save, ShieldAlert | external |
| `marked` | `es_import` | marked | external |
| `react` | `es_import` | useCallback, useEffect, useState | external |





## Symboles



### `DocTab` (`type_alias`)

```typescript
type DocTab = "preview" | "edit" | "openapi" | "mermaid" | "diff" | "failures" | "history"
```

- **Visibilité** : `internal`

- **Source** : `frontend/src/pages/DocsPage.tsx#L19-L19`

Symbole `DocTab` (type_alias).


> Signature : `type DocTab = "preview" | "edit" | "openapi" | "mermaid" | "diff" | "failures" | "history"`






---

### `DocsPage` (`function`)

```typescript
function DocsPage({ t, project }: { t: Record<string, string>; project: Project | null })
```

- **Visibilité** : `public`

- **Source** : `frontend/src/pages/DocsPage.tsx#L21-L586`

Symbole `DocsPage` (function).


> Signature : `function DocsPage({ t, project }: { t: Record<string, string>; project: Project | null })`



| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `{ t, project }` | `{ t: Record<string, string>; project: Project | null }` | ✅ | `—` | Paramètre `{ t, project }` ({ t: Record<string, string>; project: Project | null }). |





---

