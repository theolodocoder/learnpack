class Throttle:
    """Blocks an account after `limit` failures within `window` seconds."""

    def __init__(self, limit: int, window: int):
        self.limit = limit
        self.window = window
        # TODO: remember the times of failures for each account

    def allowed(self, account: str, now: float) -> bool:
        """Return False while the account has too many recent failures."""
        # TODO: count the failures less than `window` seconds old
        return True

    def fail(self, account: str, now: float) -> None:
        """Record a failed login."""
        # TODO

    def success(self, account: str) -> None:
        """Forget the account's failures."""
        # TODO


if __name__ == "__main__":
    throttle = Throttle(limit=2, window=60)
    throttle.fail("amina", 0)
    throttle.fail("amina", 1)
    print(throttle.allowed("amina", 2))  # want False
