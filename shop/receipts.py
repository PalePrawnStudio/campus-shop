"""Plain-text receipts."""
from shop.orders import get_order


def format_cents(cents):
    return f"${cents // 100}.{cents % 100:02d}"


def format_receipt(conn, order_id):
    """Build the receipt text that is emailed to the customer."""
    order = get_order(conn, order_id)
    if order is None:
        raise LookupError(f"order {order_id} not found")

    lines = [f"Receipt for order #{order['id']}", f"Customer: {order['customer_email']}", ""]
    for item in order["items"]:
        line_total = item["unit_price_cents"] * item["quantity"]
        lines.append(f"{item['quantity']} x {item['name']:<20} {format_cents(line_total)}")
    lines.append("")
    lines.append(f"Total (incl. tax): {format_cents(order['total_cents'])}")
    return "\n".join(lines)
