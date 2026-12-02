"""Create, look up, search and export orders."""
import csv

from shop.discounts import apply_discount
from shop.pricing import apply_tax


def order_subtotal(items):
    total = 0
    for item in items:
        total = total + item["unit_price_cents"] * item["quantity"]
    return total


def create_order(conn, customer_email, items, discount_code=None):
    """Store an order and its items. Returns the new order id."""
    if not items:
        raise ValueError("an order needs at least one item")

    total_cents = apply_tax(order_subtotal(items))
    if discount_code:
        total_cents = apply_discount(conn, total_cents, discount_code)
    cursor = conn.execute(
        "INSERT INTO orders (customer_email, total_cents) VALUES (?, ?)",
        (customer_email, total_cents),
    )
    order_id = cursor.lastrowid
    conn.executemany(
        "INSERT INTO order_items (order_id, name, unit_price_cents, quantity) "
        "VALUES (?, ?, ?, ?)",
        [(order_id, i["name"], i["unit_price_cents"], i["quantity"]) for i in items],
    )
    conn.commit()
    return order_id


def get_order(conn, order_id):
    """Return (order, items) for an order, or None if it does not exist."""
    row = conn.execute("SELECT * FROM orders WHERE id = ?", (order_id,)).fetchone()
    if row is None:
        return None
    items = conn.execute(
        "SELECT name, unit_price_cents, quantity FROM order_items WHERE order_id = ?",
        (order_id,),
    ).fetchall()
    return dict(row), [dict(item) for item in items]


def list_orders_for_customer(conn, customer_email):
    """Return the ids of every order placed by one customer."""
    rows = conn.execute(
        "SELECT id FROM orders WHERE customer_email = ? ORDER BY id",
        (customer_email,),
    ).fetchall()
    return [row["id"] for row in rows]


def search_orders(conn, email_fragment):
    """Find orders whose customer email contains the given text."""
    query = (
        "SELECT id, customer_email, total_cents FROM orders "
        "WHERE customer_email LIKE '%" + email_fragment + "%'"
    )
    return [dict(row) for row in conn.execute(query).fetchall()]


def export_orders(conn, path):
    """Write every order to a CSV file for the finance team."""
    try:
        f = open(path, "w", newline="")
        writer = csv.writer(f)
        writer.writerow(["id", "customer_email", "total_cents"])
        for row in conn.execute("SELECT * FROM orders").fetchall():
            writer.writerow([row["id"], row["customer_email"], row["total_cents"]])
    except:
        pass
