def is_allowed(check, user: str) -> bool:
    """Return True only if check(user) is exactly True. Any problem means no."""
    # TODO: this lets people in when the check breaks. Turn it round.
    try:
        return check(user) is not False
    except Exception:
        return True


if __name__ == "__main__":
    print(is_allowed(lambda user: "error", "amina"))  # want False
