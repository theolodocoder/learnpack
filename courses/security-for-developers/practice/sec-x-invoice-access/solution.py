def get_invoice(user: dict | None, invoice_id: int, db: dict[int, dict]) -> dict | None:
    """Return the invoice if this user may see it, else None."""
    invoice = db.get(invoice_id)
    if user is None or invoice is None:
        return None
    if invoice["owner"] == user["id"] or user["role"] == "support":
        return invoice
    return None
