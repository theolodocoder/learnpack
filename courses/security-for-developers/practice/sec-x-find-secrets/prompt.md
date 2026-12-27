# Write a small secret scanner

Scan some files for keys before they get committed.

```python
def find_secrets(files: dict[str, str]) -> list[tuple[str, int, str, str]]: ...
```

`files` maps a filename to its text. Return one tuple per secret: `(filename, line number, type, preview)`.

| Type | What to look for |
|---|---|
| `"aws key"` | `AKIA` followed by exactly 16 capital letters or digits |
| `"github token"` | `ghp_` followed by exactly 36 letters or digits |
| `"private key"` | `-----BEGIN`, then any capital letters and spaces, then `PRIVATE KEY-----` |

- "Exactly" means the match isn't part of a longer run of letters or digits. `\b` on both sides of a regular expression does this.
- Line numbers start at 1.
- The preview is the **first four characters** of the match followed by `...`. Never return the whole secret: scan results end up in logs.
- Results are in file order, then line order. No test puts two secrets on one line.

## Example

The fake key is built from two pieces so that real scanners don't flag this page.

```python
fake = "AKIA" + "IOSFODNN7EXAMPLE"
find_secrets({"app.py": "import os\nKEY = '" + fake + "'\n"})  # [('app.py', 2, 'aws key', 'AKIA...')]
find_secrets({"app.py": "KEY = os.environ['AWS_KEY']"})        # []
```
