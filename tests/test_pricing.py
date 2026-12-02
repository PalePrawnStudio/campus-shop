from shop.pricing import apply_tax, calculate_subtotal


def test_subtotal_multiplies_price_by_quantity():
    items = [
        {"name": "Hoodie", "unit_price_cents": 4500, "quantity": 2},
        {"name": "Sticker", "unit_price_cents": 150, "quantity": 3},
    ]
    assert calculate_subtotal(items) == 9450


def test_tax_rounds_to_nearest_cent():
    assert apply_tax(1000) == 1070
    assert apply_tax(999) == 1069
