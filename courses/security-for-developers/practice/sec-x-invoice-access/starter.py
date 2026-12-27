def get_invoice(user: dict | None, invoice_id: int, db: dict[int, dict]) -> dict | None:
    """Return the invoice if this user may see it, else None."""
    # TODO: this returns any invoice to anyone. Check who is asking.
    return db.get(invoice_id)


if __name__ == "__main__":
    db = {42: {"owner": "tunde", "total": 90000}}
    print(get_invoice({"id": "amina", "role": "customer"}, 42, db))  # want None
