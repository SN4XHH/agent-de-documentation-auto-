# app.payments

## Aperçu

Module de paiement.

## Symboles

### `charge_card` (`function`)

```python
async def charge_card(amount: float, currency_code: str = 'EUR') -> dict[str, str]
```

- **Visibilité** : `public`

| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `amount` | `float` | ✅ | `—` | Montant |
| `currency_code` | `str` | ❌ | `'EUR'` | Devise supprimée dans le code |

