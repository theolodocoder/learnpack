def is_allowed(check, user: str) -> bool:
    """Return True only if check(user) is exactly True. Any problem means no."""
    try:
        return check(user) is True
    except Exception:  # a real app would also log this
        return False
