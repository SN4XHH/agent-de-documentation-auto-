# app.routes

> **Chemin** : `app/routes.py` · **Langage** : `python` · **Couche** : `api` · **LOC** : 19

## Aperçu

Flask inventory management API.


**Concepts clés** : layer:api · language:python



## Dépendances

| Cible | Type | Symboles | Portée |
|---|---|---|---|
| `flask` | `from_import` | Blueprint, abort, jsonify | external |





## Symboles



### `list_items` (`function`)

```python
def list_items() -> object
```

- **Visibilité** : `public`
- **Retour** : `object`
- **Source** : `app/routes.py#L9-L11`

List all inventory items.


> Signature : `def list_items() -> object`






---

### `item_detail` (`function`)

```python
def item_detail(item_id: int) -> object
```

- **Visibilité** : `public`
- **Retour** : `object`
- **Source** : `app/routes.py#L15-L19`

Fetch or delete an inventory item by ID.


> Signature : `def item_detail(item_id: int) -> object`



| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `item_id` | `int` | ✅ | `—` | Paramètre `item_id` (int). |





---

