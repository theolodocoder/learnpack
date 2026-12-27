# Stay inside the folder

Traders download receipts by name. Make sure a name can't reach any other file.

```python
def safe_path(base: Path, user_path: str) -> Path: ...
```

- Join `user_path` to `base`, then resolve the result to a full path with `..` and links worked out.
- Return the resolved path if it is **inside** `base`. Subfolders are fine. The file doesn't have to exist.
- Raise `ValueError` if it is outside `base`, or if it is `base` itself (for example `""` or `"."`).
- `base` may not be resolved yet, so resolve it too before you compare.

## Example

```python
base = Path("/srv/kasuwa/uploads")
safe_path(base, "receipt.png").name       # 'receipt.png'
safe_path(base, "2026/dec/a.png").name    # 'a.png'
safe_path(base, "../config.txt")          # raises ValueError
safe_path(base, "../uploads-secret/key")  # raises ValueError
```
