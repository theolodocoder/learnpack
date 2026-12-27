# Build a safe command

The app makes small pictures with a command-line tool. Build the argument list for it. Your function runs nothing.

```python
def thumb_args(filename: str) -> list[str]: ...
```

For an accepted name, return:

```python
["convert", "goat.png", "-resize", "200x200", "thumbs/goat.png"]
```

Accept a filename only if the **whole** string follows these rules. Otherwise raise `ValueError`.

- The first character is a letter or digit (A-Z, a-z, 0-9).
- Every other character is a letter, a digit, `.`, `_` or `-`.
- It ends in `.png` or `.jpg`, in lower case.

A newline at the end breaks the rules, like any other character that isn't listed.

## Example

```python
thumb_args("goat.png")          # ['convert', 'goat.png', '-resize', '200x200', 'thumbs/goat.png']
thumb_args("a.png; rm -rf .")   # raises ValueError
thumb_args("-x.png")            # raises ValueError
```
