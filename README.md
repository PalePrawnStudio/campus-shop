# campus-shop

A tiny order service for a campus merch store. Pure Python + SQLite, no external services.

## Layout

- `shop/db.py` – SQLite connection and schema
- `shop/pricing.py` – subtotal and tax helpers (all money is in integer cents)
- `shop/orders.py` – create and look up orders
- `shop/receipts.py` – plain-text receipts

## Run the tests

```
pip install pytest
pytest
```
