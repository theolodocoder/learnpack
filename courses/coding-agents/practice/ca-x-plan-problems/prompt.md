# Check a plan before anyone builds it

Write `plan_problems(steps)`. It returns a list of `(id, problem)` pairs.

Each step is a dictionary:

```python
{"id": "parse", "files": ["pricing.py"], "check": "pytest test_pricing.py", "depends_on": []}
```

**The three problems, with the exact text to use:**

- `"no check"`: `check` is an empty string.
- `"too many files"`: the step has more than 3 files.
- `"wrong order"`: something in `depends_on` isn't the id of an **earlier** step. That includes ids that come later, ids that don't exist, and the step's own id. Report this once per step, however many bad ids it has.

Go through the steps in plan order. When one step has several problems, report them in the order above. A clean plan returns `[]`.

```python
plan_problems([
    {"id": "page", "files": ["page.py"], "check": "", "depends_on": ["parse"]},
    {"id": "parse", "files": ["pricing.py"], "check": "pytest", "depends_on": []},
])
# [("page", "no check"), ("page", "wrong order")]
```

Three files is this course's rule of thumb, not an industry standard.
