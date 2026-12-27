# Spot weakened tests

Write `weakened_tests(old_src, new_src)`. It compares two versions of a test file and returns a list of `(test_name, reason)` pairs.

A **test** is any function whose name starts with `test_`, including methods inside a class. Names are unique within a file.

For each test in the **old** file, report the first reason that applies:

1. `"removed"`: the new file has no test with that name.
2. `"skipped"`: in the new file it has a decorator containing the word `skip`, such as `@unittest.skip("flaky")`, and it had none in the old file.
3. `"fewer asserts"`: it has fewer checks than before. Count `assert` statements plus calls to methods whose name starts with `assert`, such as `self.assertEqual(...)`.

Return them in the order the tests appear in the old file. Ignore tests that exist only in the new file.

```python
old = "def test_total():\n    assert total([]) == 0\n    assert total([5]) == 5\n"
new = "def test_total():\n    assert total([]) == 0\n"
weakened_tests(old, new)   # [("test_total", "fewer asserts")]
```

`ast.unparse(node)` turns a decorator back into text. This finds missing checks. It can't see a check that became looser, so you still have to read the diff.
