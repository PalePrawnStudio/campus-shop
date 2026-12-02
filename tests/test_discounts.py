from shop.db import connect
from shop.discounts import add_discount_code, apply_discount, find_discount


def test_known_code_gives_percent_off():
    conn = connect()
    add_discount_code(conn, "WELCOME10", 10)
    assert find_discount(conn, "WELCOME10") == 10


def test_unknown_code_gives_nothing():
    assert find_discount(connect(), "NOPE") == 0


def test_apply_discount():
    conn = connect()
    add_discount_code(conn, "WELCOME10", 10)
    assert apply_discount(conn, 5000, "WELCOME10") == 4500
