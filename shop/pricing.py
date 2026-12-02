"""Price helpers. All money is handled as integer cents."""

TAX_RATE_PERCENT = 7


def calculate_subtotal(items):
    """Sum of unit price times quantity for every item, in cents."""
    return sum(item["unit_price_cents"] * item["quantity"] for item in items)


def apply_tax(amount_cents, rate_percent=TAX_RATE_PERCENT):
    """Add sales tax, rounding to the nearest cent."""
    return amount_cents + (amount_cents * rate_percent + 50) // 100
