# Catch unsafe settings before release

Write a check that reads an app's settings and lists what's unsafe.

```python
def config_problems(config: dict) -> list[str]: ...
```

Return the problems that apply, in this order:

| Problem | When |
|---|---|
| `"debug is on"` | `config["debug"]` is `True` |
| `"default admin password"` | `config["admin_password"]`, in lower case, is `""`, `"admin"`, `"password"`, `"changeme"` or `"123456"` |
| `"cors allows any origin with credentials"` | `"*"` is in the list `config["cors_origins"]` **and** `config["cors_credentials"]` is `True` |
| `"insecure cookies"` | `cookie_secure` or `cookie_httponly` is anything other than `True`, or is missing |

- The first four settings are always present. Only the two cookie settings can be missing.
- `"*"` without credentials is fine. Public, read-only APIs do that on purpose.
- A clean config returns `[]`.

## Example

```python
config = {
    "debug": True, "admin_password": "Admin",
    "cors_origins": ["https://kasuwa.example"], "cors_credentials": True,
    "cookie_secure": True, "cookie_httponly": True,
}
config_problems(config)  # ['debug is on', 'default admin password']
```
