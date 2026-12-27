# Check a new password the modern way

Write the check that runs when someone picks a password.

```python
def password_problems(password: str, username: str, blocklist: set[str], has_mfa: bool) -> list[str]: ...
```

Return the problems found, in this order. An empty list means the password is fine.

| Problem text | When |
|---|---|
| `"too short"` | fewer than 15 characters, or fewer than 8 if `has_mfa` is `True` |
| `"too common"` | the password is in `blocklist`, ignoring upper and lower case |
| `"contains username"` | the username appears anywhere in the password, ignoring case |

- `blocklist` entries are all lower case.
- If `username` is empty, skip the username check.
- Add **no other rules**: no required capitals, digits or symbols, and no maximum length.

## Example

```python
blocklist = {"password", "qwertyuiopasdfgh"}
password_problems("four goats cross the road", "amina", blocklist, False)  # []
password_problems("tomatoes", "amina", blocklist, True)                    # []
password_problems("Password", "amina", blocklist, False)                   # ['too short', 'too common']
```
