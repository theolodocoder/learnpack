# Find the risky arrows

Your diagram is now data. Find the arrows that go from a less trusted place to a more trusted one without the checks they need.

```python
def risky_flows(trust: dict[str, int], flows: list[dict]) -> list[str]: ...
```

- `trust` gives each place a number. Higher means more trusted.
- Each flow is a dict with `"name"`, `"from"`, `"to"` and `"checks"` (a list of strings).

Rules:

- A flow crosses a trust boundary when the trust of `"to"` is **higher** than the trust of `"from"`.
- A crossing flow is safe only if its checks include **both** `"authn"` (who are you) and `"validate"` (is this input valid).
- Return the names of the crossing flows that miss either one, in the order given.
- Flows between equal places, or from high to low, are never returned.

## Example

```python
trust = {"browser": 0, "app": 5, "database": 8}
flows = [
    {"name": "create invoice", "from": "browser", "to": "app", "checks": ["authn", "validate"]},
    {"name": "upload receipt", "from": "browser", "to": "app", "checks": ["authn"]},
    {"name": "show invoice", "from": "app", "to": "browser", "checks": []},
]
risky_flows(trust, flows)  # ['upload receipt']
```
