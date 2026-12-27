# Spot a break-in in the logs

```python
def alerts(lines: list[str], threshold: int, window: int) -> set[tuple[str, str]]: ...
```

Each good line is a JSON object with `time` (seconds), `event` (`"login_failed"` or `"login_ok"`), `user` and `ip`. Lines are in time order. Return a set of alerts:

| Alert | When |
|---|---|
| `("brute force", user)` | one user has `threshold` or more failed logins within `window` seconds, from any address |
| `("spraying", ip)` | one address has failed logins for `threshold` or more **different** users within `window` seconds |
| `("break-in", user)` | a `login_ok` for this user, where in the `window` seconds before it either the **user** had `threshold` or more failures, or the **address** had failures for `threshold` or more different users |

- "Within `window` seconds" means: the later time minus the earlier time is `window` or less.
- Skip any line that isn't valid JSON, isn't an object, or lacks one of the four fields. Ignore other events.

A simple way: walk through the lines. At each one, look at the failures so far that are recent enough.

## Example

```python
import json
def line(time, event, user, ip):
    return json.dumps({"time": time, "event": event, "user": user, "ip": ip})

log = [line(t, "login_failed", "amina", "192.0.2.7") for t in (0, 10, 20)]
alerts(log, threshold=3, window=60)  # {('brute force', 'amina')}
log.append(line(30, "login_ok", "amina", "192.0.2.7"))
sorted(alerts(log, threshold=3, window=60))  # [('break-in', 'amina'), ('brute force', 'amina')]
```
