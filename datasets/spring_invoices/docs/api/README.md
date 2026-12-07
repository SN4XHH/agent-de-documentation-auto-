# Documentation API — Spring Invoices (Java)

Spécification générée automatiquement à partir du code source.


## Vue d'ensemble des endpoints

| Méthode | Chemin | Handler | Auth | Résumé |
|---|---|---|---|---|
| `POST` | `/api/invoices` | `InvoiceController.createInvoice` | 🔒 | Create a new invoice. |
| `GET` | `/api/invoices/{invoiceId}` | `InvoiceController.getInvoice` | — | Retrieve an invoice by ID. |


---

## Détails des endpoints


### `POST /api/invoices`

- **Framework** : `spring`
- **Handler** : `InvoiceController.createInvoice` (`src/InvoiceController.java`)
- **Tags** : Invoice

Create a new invoice.





#### Exemple de requête

```bash
curl -X POST http://localhost:8000/api/invoices \
  -H "Authorization: Bearer <token>" \
  -H "Content-Type: application/json" \
  -d '{"id": "sample_id", "amount": 19.99}'
```

```json
{
  "id": "sample_id",
  "amount": 19.99
}
```


#### Réponses & exemple

- **HTTP 201** — Successful response (`InvoiceDto`)


```json
{
  "id": "sample_id",
  "amount": 19.99
}
```

---

### `GET /api/invoices/{invoiceId}`

- **Framework** : `spring`
- **Handler** : `InvoiceController.getInvoice` (`src/InvoiceController.java`)
- **Tags** : Invoice

Retrieve an invoice by ID.



#### Paramètres

| Nom | Emplacement | Type | Requis | Description |
|---|---|---|---|---|
| `invoiceId` | `path` | `String` | ✅ | — |




#### Exemple de requête

```bash
curl -X GET http://localhost:8000/api/invoices/1
```


#### Réponses & exemple

- **HTTP 200** — Successful response (`InvoiceDto`)


```json
{
  "id": "sample_id",
  "amount": 19.99
}
```

---

