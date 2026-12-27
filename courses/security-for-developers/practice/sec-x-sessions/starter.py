import secrets


class Sessions:
    """Server-side sessions with an idle limit and an absolute limit, both in seconds."""

    def __init__(self, idle: int, absolute: int):
        self.idle = idle
        self.absolute = absolute
        self.sessions = {}  # TODO: token -> user, created time, last activity

    def create(self, user: str, now: float) -> str:
        """Start a session and return its token."""
        # TODO: use secrets.token_urlsafe(32)
        return user

    def get(self, token: str, now: float) -> str | None:
        """Return the user, or None if the token is unknown or expired."""
        # TODO: check both limits, then record the activity
        return token

    def rotate(self, token: str, now: float) -> str | None:
        """Replace a live token with a new one. The old one stops working."""
        # TODO
        return token

    def logout(self, token: str) -> None:
        """End the session on the server."""
        # TODO


if __name__ == "__main__":
    sessions = Sessions(idle=600, absolute=3600)
    token = sessions.create("amina", now=0)
    print(sessions.get(token, now=700))  # want None
