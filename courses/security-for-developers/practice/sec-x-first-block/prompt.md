# Find where the chain breaks

An attack is a chain of steps. Write a function that says which step your defences stop first.

```python
def first_block(steps: list[str], controls: list[str], stops: dict[str, list[str]]) -> int | None: ...
```

- `steps`: the attack, in order.
- `controls`: the controls that are switched on.
- `stops`: for each control, the steps it can stop.

Rules:

- Return the index (starting at 0) of the **earliest step** that any switched-on control stops.
- The order of `controls` must not change the answer.
- Return `None` if nothing stops the attack.
- A name in `controls` that isn't in `stops` is ignored.
- A control that is in `stops` but not in `controls` is switched off, so it stops nothing.

## Example

```python
steps = ["phishing email", "log in with stolen password", "read customer table", "copy data out"]
stops = {
    "passkeys": ["log in with stolen password"],
    "outbound filter": ["copy data out"],
}
first_block(steps, ["outbound filter", "passkeys"], stops)  # 1
first_block(steps, ["outbound filter"], stops)              # 3
first_block(steps, [], stops)                               # None
```
