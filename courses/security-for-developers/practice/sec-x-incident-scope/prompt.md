# What did the stolen key touch?

A key leaked. Before you can tell anyone how bad it is, you need its history. The log stores a key's id, never the key.

```python
def incident_scope(events: list[dict], token_id: str) -> dict | None: ...
```

Each event has `"time"` (a number), `"token_id"`, `"ip"`, `"action"`, `"record"` and `"status"`.

Look only at events with this `token_id` and return:

| Key | Value |
|---|---|
| `"first"` | the earliest time |
| `"last"` | the latest time |
| `"ips"` | every address that used it, sorted, no repeats |
| `"records_read"` | records that were really read, sorted, no repeats |

- A record was read only if `"action"` is `"read"` **and** `"status"` is `200`. A refused request (such as 403) still counts for `first`, `last` and `ips`.
- Events can be in any order.
- If the token id never appears, return `None`.

## Example

```python
events = [
    {"time": 20, "token_id": "k7", "ip": "198.51.100.23", "action": "read", "record": "inv-42", "status": 200},
    {"time": 10, "token_id": "k7", "ip": "198.51.100.23", "action": "read", "record": "inv-99", "status": 403},
    {"time": 5, "token_id": "k1", "ip": "192.0.2.7", "action": "read", "record": "inv-41", "status": 200},
]
incident_scope(events, "k7")
# {'first': 10, 'last': 20, 'ips': ['198.51.100.23'], 'records_read': ['inv-42']}
incident_scope(events, "k9")  # None
```
