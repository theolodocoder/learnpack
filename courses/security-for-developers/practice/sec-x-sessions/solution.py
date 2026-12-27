import secrets


class Sessions:
    """Server-side sessions with an idle limit and an absolute limit, both in seconds."""

    def __init__(self, idle: int, absolute: int):
        self.idle = idle
        self.absolute = absolute
        self.sessions: dict[str, dict] = {}

    def create(self, user: str, now: float) -> str:
        """Start a session and return its token."""
        return self._store({"user": user, "created": now, "seen": now})

    def get(self, token: str, now: float) -> str | None:
        """Return the user, or None if the token is unknown or expired."""
        session = self.sessions.get(token)
        if session is None:
            return None
        if now - session["seen"] >= self.idle or now - session["created"] >= self.absolute:
            del self.sessions[token]
            return None
        session["seen"] = now
        return session["user"]

    def rotate(self, token: str, now: float) -> str | None:
        """Replace a live token with a new one. The old one stops working."""
        if self.get(token, now) is None:
            return None
        return self._store(self.sessions.pop(token))

    def logout(self, token: str) -> None:
        """End the session on the server."""
        self.sessions.pop(token, None)

    def _store(self, session: dict) -> str:
        token = secrets.token_urlsafe(32)
        self.sessions[token] = session
        return token
