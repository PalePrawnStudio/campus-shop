"""Create and look up orders."""
from shop.pricing import apply_tax, calculate_subtotal


def create_order(conn, customer_email, items):
    """Store an order and its items. Returns the new order id."""
    if not items:
        raise ValueError("an order needs at least one item")

    total_cents = apply_tax(calculate_subtotal(items))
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
    """Return the order as a dict with its items, or None if it does not exist."""
    row = conn.execute("SELECT * FROM orders WHERE id = ?", (order_id,)).fetchone()
    if row is None:
        return None
    items = conn.execute(
        "SELECT name, unit_price_cents, quantity FROM order_items WHERE order_id = ?",
        (order_id,),
    ).fetchall()
    return {
        "id": row["id"],
        "customer_email": row["customer_email"],
        "total_cents": row["total_cents"],
        "items": [dict(item) for item in items],
    }


def list_orders_for_customer(conn, customer_email):
    """Return the ids of every order placed by one customer."""
    rows = conn.execute(
        "SELECT id FROM orders WHERE customer_email = ? ORDER BY id",
        (customer_email,),
    ).fetchall()
    return [row["id"] for row in rows]
