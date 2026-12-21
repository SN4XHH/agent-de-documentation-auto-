# frontend.src.pages.SettingsPage

> **Chemin** : `frontend/src/pages/SettingsPage.tsx` · **Langage** : `typescript` · **Couche** : `unknown` · **LOC** : 113

## Aperçu

Module `frontend/src/pages/SettingsPage.tsx` (typescript) appartenant à la couche `unknown`. Expose 2 symbole(s) analysé(s) statiquement.


**Concepts clés** : layer:unknown · language:typescript



## Dépendances

| Cible | Type | Symboles | Portée |
|---|---|---|---|
| `@/components/ui/badge` | `es_import` | Badge | external |
| `@/components/ui/button` | `es_import` | Button | external |
| `@/components/ui/card` | `es_import` | Card, CardContent, CardHeader, CardTitle | external |
| `@/lib/api` | `es_import` | api, Project, ProviderInfo | external |
| `@/lib/i18n` | `es_import` | UiLang | external |
| `lucide-react` | `es_import` | Moon, Sun | external |
| `react` | `es_import` | useEffect, useState | external |




## Schémas & Modèles


### `Props` (`ts_interface`)




| Champ | Type | Requis | Défaut |
|---|---|---|---|
| `t` | `Record<string, string>` | ✅ | `—` |
| `lang` | `UiLang` | ✅ | `—` |
| `onChangeLang` | `(lang: UiLang) => void` | ✅ | `—` |
| `dark` | `boolean` | ✅ | `—` |
| `onToggleDark` | `() => void` | ✅ | `—` |
| `project` | `Project | null` | ✅ | `—` |
| `onProjectUpdated` | `() => Promise<void>` | ✅ | `—` |





## Symboles



### `Props` (`interface`)

```typescript
interface Props
```

- **Visibilité** : `internal`

- **Source** : `frontend/src/pages/SettingsPage.tsx#L9-L17`

Symbole `Props` (interface).


> Signature : `interface Props`






---

### `SettingsPage` (`function`)

```typescript
function SettingsPage({ t, lang, onChangeLang, dark, onToggleDark, project, onProjectUpdated, }: Props)
```

- **Visibilité** : `public`

- **Source** : `frontend/src/pages/SettingsPage.tsx#L19-L113`

Symbole `SettingsPage` (function).


> Signature : `function SettingsPage({
  t,
  lang,
  onChangeLang,
  dark,
  onToggleDark,
  project,
  onProjectUpdated,
}: Props)`



| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `{ t, lang, onChangeLang, dark, onToggleDark, project, onProjectUpdated, }` | `Props` | ✅ | `—` | — |





---

