# src.InvoiceController

> **Chemin** : `src/InvoiceController.java` · **Langage** : `java` · **Couche** : `unknown` · **LOC** : 27

## Aperçu

Module `src/InvoiceController.java` (java) appartenant à la couche `unknown`. Expose 2 symbole(s) analysé(s) statiquement.


**Concepts clés** : layer:unknown · language:java



## Dépendances

| Cible | Type | Symboles | Portée |
|---|---|---|---|
| `org.springframework.web.bind.annotation.*` | `java_import` | — | external |




## Schémas & Modèles


### `InvoiceDto` (`dto`)




| Champ | Type | Requis | Défaut |
|---|---|---|---|
| `id` | `String` | ✅ | `—` |
| `amount` | `Double` | ✅ | `—` |





## Symboles



### `InvoiceDto` (`class`)

```java
class InvoiceDto
```

- **Visibilité** : `public`

- **Source** : `src/InvoiceController.java#L5-L8`

Symbole `InvoiceDto` (class).


> Signature : `class InvoiceDto`






---

### `InvoiceController` (`class`)

```java
class InvoiceController
```

- **Visibilité** : `public`

- **Source** : `src/InvoiceController.java#L11-L27`

Spring REST controller for customer invoices.


> Signature : `class InvoiceController`





#### `InvoiceController.getInvoice` (`method`)

```java
InvoiceDto getInvoice(String invoiceId)
```

- **Retour** : `InvoiceDto`
Retrieve an invoice by ID.


| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `invoiceId` | `String` | ✅ | `—` | Paramètre `invoiceId`. |



#### `InvoiceController.createInvoice` (`method`)

```java
InvoiceDto createInvoice(InvoiceDto dto)
```

- **Retour** : `InvoiceDto`
Create a new invoice.


| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `dto` | `InvoiceDto` | ✅ | `—` | Paramètre `dto`. |




---

