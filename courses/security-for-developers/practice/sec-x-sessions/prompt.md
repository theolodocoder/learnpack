# Sessions that end when they should

Build the server side of "stay logged in".

```python
class Sessions:
    def __init__(self, idle: int, absolute: int): ...
    def create(self, user: str, now: float) -> str: ...
    def get(self, token: str, now: float) -> str | None: ...
    def rotate(self, token: str, now: float) -> str | None: ...
    def logout(self, token: str) -> None: ...
```

- `create` makes a new token with `secrets.token_urlsafe(32)`, remembers the user, and returns the token.
- `get` returns the user, or `None` if the token is unknown or expired. A successful `get` counts as activity.
- A session is expired when `idle` seconds **or more** have passed since its last activity, or `absolute` seconds **or more** since it was created.
- `rotate` swaps a live token for a new one and returns the new one. The old token stops working at once. The session keeps its user and its **original creation time**, so rotating can't extend the absolute limit. Rotating counts as activity. An unknown or expired token returns `None`.
- `logout` ends the session on the server. An unknown token is ignored.

Creating a session also counts as its first activity.

## Example

```python
sessions = Sessions(idle=600, absolute=3600)
old = sessions.create("amina", now=0)
sessions.get(old, now=500)          # 'amina'
new = sessions.rotate(old, now=600)
sessions.get(old, now=601)          # None
sessions.get(new, now=601)          # 'amina'
sessions.logout(new)
sessions.get(new, now=602)          # None
```
