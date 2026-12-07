# src.catalog.controller

> **Chemin** : `src/catalog.controller.ts` · **Langage** : `typescript` · **Couche** : `unknown` · **LOC** : 35

## Aperçu

Module `src/catalog.controller.ts` (typescript) appartenant à la couche `unknown`. Expose 3 symbole(s) analysé(s) statiquement.


**Concepts clés** : layer:unknown · language:typescript





## Schémas & Modèles


### `CreateProductDto` (`ts_interface`)




| Champ | Type | Requis | Défaut |
|---|---|---|---|
| `sku` | `string` | ✅ | `—` |
| `name` | `string` | ✅ | `—` |
| `price` | `number` | ✅ | `—` |



### `ProductDto` (`ts_interface`)




| Champ | Type | Requis | Défaut |
|---|---|---|---|
| `id` | `string` | ✅ | `—` |
| `sku` | `string` | ✅ | `—` |
| `name` | `string` | ✅ | `—` |
| `price` | `number` | ✅ | `—` |





## Symboles



### `CreateProductDto` (`interface`)

```typescript
interface CreateProductDto
```

- **Visibilité** : `public`

- **Source** : `src/catalog.controller.ts#L1-L5`

Symbole `CreateProductDto` (interface).


> Signature : `interface CreateProductDto`






---

### `ProductDto` (`interface`)

```typescript
interface ProductDto
```

- **Visibilité** : `public`

- **Source** : `src/catalog.controller.ts#L7-L12`

Symbole `ProductDto` (interface).


> Signature : `interface ProductDto`






---

### `CatalogController` (`class`)

```typescript
class CatalogController
```

- **Visibilité** : `public`

- **Source** : `src/catalog.controller.ts#L16-L35`

NestJS controller for product catalog.


> Signature : `class CatalogController`





#### `CatalogController.findAll` (`method`)

```typescript
async findAll(): Promise<ProductDto[]>
```

- **Retour** : `Promise<ProductDto[]>`
Membre `CatalogController.findAll`.



#### `CatalogController.findOne` (`method`)

```typescript
async findOne(id: string): Promise<ProductDto>
```

- **Retour** : `Promise<ProductDto>`
Membre `CatalogController.findOne`.


| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `id` | `string` | ✅ | `—` | Paramètre `id`. |



#### `CatalogController.create` (`method`)

```typescript
async create(dto: CreateProductDto): Promise<ProductDto>
```

- **Retour** : `Promise<ProductDto>`
Membre `CatalogController.create`.


| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `dto` | `CreateProductDto` | ✅ | `—` | Paramètre `dto`. |




---

