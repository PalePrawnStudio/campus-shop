import pytest

from shop.db import connect
from shop.orders import create_order, get_order, list_orders_for_customer

ITEMS = [{"name": "Hoodie", "unit_price_cents": 4500, "quantity": 1}]


def test_create_and_get_order():
    conn = connect()
    order_id = create_order(conn, "goldy@umn.edu", ITEMS)
    order = get_order(conn, order_id)
    assert order["customer_email"] == "goldy@umn.edu"
    assert order["total_cents"] == 4815
    assert order["items"][0]["name"] == "Hoodie"


def test_empty_order_is_rejected():
    with pytest.raises(ValueError):
        create_order(connect(), "goldy@umn.edu", [])


def test_missing_order_returns_none():
    assert get_order(connect(), 999) is None


def test_list_orders_for_customer():
    conn = connect()
    first = create_order(conn, "goldy@umn.edu", ITEMS)
    create_order(conn, "someone@else.edu", ITEMS)
    second = create_order(conn, "goldy@umn.edu", ITEMS)
    assert list_orders_for_customer(conn, "goldy@umn.edu") == [first, second]
