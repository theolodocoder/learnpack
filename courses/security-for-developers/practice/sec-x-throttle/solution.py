class Throttle:
    """Blocks an account after `limit` failures within `window` seconds."""

    def __init__(self, limit: int, window: int):
        self.limit = limit
        self.window = window
        self.failures: dict[str, list[float]] = {}

    def allowed(self, account: str, now: float) -> bool:
        """Return False while the account has too many recent failures."""
        recent = [t for t in self.failures.get(account, []) if now - t < self.window]
        return len(recent) < self.limit

    def fail(self, account: str, now: float) -> None:
        """Record a failed login."""
        self.failures.setdefault(account, []).append(now)

    def success(self, account: str) -> None:
        """Forget the account's failures."""
        self.failures.pop(account, None)
