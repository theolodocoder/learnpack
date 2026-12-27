# Write a log line nobody can fake

```python
def log_event(event: str, now: float, **fields) -> str: ...
```

Return one line of JSON with:

- `"time"`: the value of `now`
- `"event"`: the value of `event`
- every extra field, under its own name

Rules:

- The result is a single line, even if a value contains a line break. `json.dumps` does this for you.
- Values come back unchanged when the line is read with `json.loads`.
- If a field's **name**, in lower case, contains `password`, `token`, `secret` or `cookie`, its value is replaced with `"[redacted]"`.
- The order of the keys doesn't matter.

## Example

```python
log_event("login_failed", 1000, user="amina", ip="192.0.2.7")
# '{"time": 1000, "event": "login_failed", "user": "amina", "ip": "192.0.2.7"}'
log_event("login_ok", 1001, user="amina", session_token="s3cr3t")
# '{"time": 1001, "event": "login_ok", "user": "amina", "session_token": "[redacted]"}'
```
