# Load settings, or stop

An app that starts with a missing key fails later, in a confusing place. Check at startup instead.

```python
def load_config(env: dict[str, str], required: list[str]) -> dict[str, str]: ...
```

- Return a dict with **only** the names in `required` and their values from `env`.
- If any required name is missing, or its value is empty or only spaces, raise `ValueError`.
- The error message contains the name of **every** missing setting.
- The error message never contains any value from `env`, because error messages end up in logs.

In a real app you'd call it with `os.environ`.

## Example

```python
env = {"DB_URL": "sqlite://", "API_KEY": "k-123", "HOME": "/home/amina"}
load_config(env, ["DB_URL", "API_KEY"])   # {'DB_URL': 'sqlite://', 'API_KEY': 'k-123'}
load_config(env, ["DB_URL", "MAIL_KEY"])  # raises ValueError
```
