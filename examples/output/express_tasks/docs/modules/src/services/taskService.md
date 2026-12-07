# src.services.taskService

> **Chemin** : `src/services/taskService.ts` · **Langage** : `typescript` · **Couche** : `service` · **LOC** : 13

## Aperçu

Module `src/services/taskService.ts` (typescript) appartenant à la couche `service`. Expose 1 symbole(s) analysé(s) statiquement.


**Concepts clés** : layer:service · language:typescript



## Dépendances

| Cible | Type | Symboles | Portée |
|---|---|---|---|
| `../models/task` | `es_import` | CreateTaskDto, TaskDto | internal |





## Symboles



### `TaskService` (`class`)

```typescript
class TaskService
```

- **Visibilité** : `public`

- **Source** : `src/services/taskService.ts#L4-L13`

Business service handling task lifecycle.


> Signature : `class TaskService`





#### `TaskService.createTask` (`method`)

```typescript
async createTask(input: CreateTaskDto): Promise<TaskDto>
```

- **Retour** : `Promise<TaskDto>`
Create a new task from DTO input.


| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `input` | `CreateTaskDto` | ✅ | `—` | Paramètre `input`. |




---

