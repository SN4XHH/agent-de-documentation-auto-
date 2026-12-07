# src.models.task

> **Chemin** : `src/models/task.ts` · **Langage** : `typescript` · **Couche** : `domain` · **LOC** : 11

## Aperçu

Module `src/models/task.ts` (typescript) appartenant à la couche `domain`. Expose 2 symbole(s) analysé(s) statiquement.


**Concepts clés** : layer:domain · language:typescript





## Schémas & Modèles


### `CreateTaskDto` (`ts_interface`)




| Champ | Type | Requis | Défaut |
|---|---|---|---|
| `title` | `string` | ✅ | `—` |
| `priority` | `number` | ❌ | `—` |



### `TaskDto` (`ts_interface`)


Task domain interfaces.



| Champ | Type | Requis | Défaut |
|---|---|---|---|
| `id` | `string` | ✅ | `—` |
| `title` | `string` | ✅ | `—` |
| `completed` | `boolean` | ✅ | `—` |





## Symboles



### `TaskDto` (`interface`)

```typescript
interface TaskDto
```

- **Visibilité** : `public`

- **Source** : `src/models/task.ts#L2-L6`

Task domain interfaces.


> Signature : `interface TaskDto`






---

### `CreateTaskDto` (`interface`)

```typescript
interface CreateTaskDto
```

- **Visibilité** : `public`

- **Source** : `src/models/task.ts#L8-L11`

Symbole `CreateTaskDto` (interface).


> Signature : `interface CreateTaskDto`






---

