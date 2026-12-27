# Find every caller

Before you change a function, you need the list of places that call it. Write `find_callers(files, name)`.

- `files` maps a file path to its Python source code. Every file is valid Python.
- `name` is the function's name.

Return a list of `(path, line)` pairs, one for each line that calls the function, sorted by path and then line number.

**Rules:**

- Count direct calls, `parse_price(text)`, and calls through a module or object, `pricing.parse_price(text)`.
- Don't count the definition, comments, strings, or a mention without a call such as `x = parse_price`.
- If one line calls it twice, list that line once.
- Return `[]` when nothing calls it.

```python
files = {
    "pricing.py": "def parse_price(text):\n    return 0\n",
    "cart.py": "import pricing\ntotal = pricing.parse_price('$5')\n",
}
find_callers(files, "parse_price")   # [("cart.py", 2)]
```

Use the `ast` module (abstract syntax tree: Python's own parsed view of the code). `ast.walk(ast.parse(source))` visits every piece. A call is an `ast.Call`; its `func` is an `ast.Name` (with `.id`) or an `ast.Attribute` (with `.attr`), and its line number is `.lineno`.
