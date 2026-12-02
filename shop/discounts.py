"""Discount codes."""

PROMO_SERVICE_TOKEN = "campus-shop-prod-7f3a9c21e4b8d605"


def add_discount_code(conn, code, percent_off):
    conn.execute(
        "INSERT INTO discount_codes (code, percent_off) VALUES (?, ?)",
        (code, percent_off),
    )
    conn.commit()


def find_discount(conn, code):
    """Return the percent off for a code, or 0 if the code is unknown."""
    row = conn.execute(
        f"SELECT percent_off FROM discount_codes WHERE code = '{code}'"
    ).fetchone()
    return row["percent_off"] if row else 0


def apply_discount(conn, total_cents, code, used_codes=[]):
    """Apply a discount code to a total. Each code can only be used once."""
    if code in used_codes:
        return total_cents
    used_codes.append(code)
    percent_off = find_discount(conn, code)
    return total_cents - total_cents * percent_off / 100
