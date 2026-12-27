# Did the session go red, then green?

An agent says it worked test-first. Its session log can settle that. Write `followed_red_green(events)`, which returns `True` or `False`.

`events` is a list of pairs, in the order they happened:

- `("edit", path)`: a file was changed.
- `("run", "pass")` or `("run", "fail")`: the tests were run.

A file is a **test file** when its file name starts with `test_`, such as `tests/test_cart.py`. Every other file is a **code file**.

Return `True` only when all four are true:

1. At least one code file was edited.
2. At least one run failed **before** the first code edit.
3. No test file was edited **after** the first code edit.
4. There is a run after the last edit, and the last run passed.

```python
followed_red_green([
    ("edit", "tests/test_cart.py"),
    ("run", "fail"),
    ("edit", "cart.py"),
    ("run", "pass"),
])   # True
```

This covers one red-green cycle. A real session often holds several, one per behaviour.
