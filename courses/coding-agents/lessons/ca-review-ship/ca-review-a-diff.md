# Review a diff in the right order

It's 4:50 pm. An agent has finished Chairtime's booking history: 400 lines across nine files, all tests green. If you read from the top, your best attention goes to a renamed variable, and you'll be tired when you reach the database query. The order you read in decides what you find.

## Green isn't enough

METR, a research nonprofit, asked four maintainers of three open-source projects to review 296 AI-written pull requests. All of them had passed the benchmark's automated tests. The maintainers would have merged only about half, after allowing for how often they turn down human code too. The agents dated from mid-2024 to late 2025, and they had no chance to respond to feedback, so newer tools in a normal workflow may do better. The point still holds: passing tests and being ready to merge are different things.

## The order

1. **Does it match the brief?** Read the list of changed files before any code. A file you didn't expect is your first question.
2. **Tests and config.** Were any tests changed, removed or skipped? Any change to the CI settings? This decides how much the green tick is worth.
3. **The riskiest path.** Money, login, permissions, deletes, database queries. Read every line.
4. **Everything else.** Skim for names, duplicates and leftovers.

```bash
git diff --stat main...                # 1. which files, how big?
git diff main... -- '*test*' .github/  # 2. tests and CI
git diff main... -- store.py           # 3. the riskiest file
git diff main...                       # 4. the rest
```

If the answer to step 1 is no, stop. There's no point in polishing the wrong change.

## Trace one path with real values

Reading code and nodding finds little. Pick a value and follow it through. Here's an agent's pagination:

```python
def paginate(items, page, size):
    start = page * size
    return items[start : start + size]

bookings = ["Mon", "Tue", "Wed", "Thu", "Fri"]
print(paginate(bookings, 1, 2))
# ['Wed', 'Thu']
```

It looks tidy. Trace page 1 with a size of 2: `start` is 2, so the first two bookings never appear. Whoever wrote it was counting pages from 0.

Four values find a lot of bugs:

- **Zero** or empty
- **One**, or the first
- **The maximum**, or one past it
- **Not allowed**: a negative number, or somebody else's booking

## Look closely at input that reaches a database

Text from a user must never become part of a command:

```python
import sqlite3

conn = sqlite3.connect(":memory:")
conn.execute("CREATE TABLE customers (id INTEGER, name TEXT)")
conn.execute("INSERT INTO customers VALUES (1, 'Thandi')")

name = "x' OR '1'='1"
unsafe = conn.execute(f"SELECT * FROM customers WHERE name = '{name}'").fetchall()
safe = conn.execute("SELECT * FROM customers WHERE name = ?", (name,)).fetchall()
conn.close()
print(unsafe)   # [(1, 'Thandi')]   the name changed the query
print(safe)     # []                it's only a name
```

This is **SQL injection**. A test that looks up "Thandi" passes on both versions. The same care applies to shell commands, file paths and HTML.

## Search for every new helper

GitHub's 2026 guide to reviewing agent pull requests warns about duplicates: agents often write a helper that the project already has under another name. For each new function, search for one that does the job:

```bash
git grep -nE "def .*(money|cents|price|format)"
```

If `format_cents` already exists, ask for `to_money` to be removed. Two versions will drift apart, and the next agent may copy either one.

## Get a second reader

A fresh agent session can review the diff. It hasn't seen the reasoning that led to the code, so it's less likely to go along with it. Keep the request narrow:

```text
Review the diff between main and this branch against brief.md.
Report only problems that would give a wrong result, lose data or
break security. For each, give the file, the line and an input that shows it.
Don't comment on style.
```

Asking for an input that shows the problem makes each finding easy to check. Some will be wrong, and some bugs will be missed. It's an extra reader. You still decide.

## When it's too big

If you can't review it properly, say so and send it back to be split. That's a better answer than a tired approval.

## Common mistakes

- **Reading in file order.** The list is alphabetical, and risk isn't.
- **Reviewing the description instead of the diff.** The description says what the author meant to do.
- **Approving because it's green.** First check what the tests check.

## Remember

- Brief, then tests and config, then the riskiest path, then the rest.
- Trace real values: zero, one, the maximum, not allowed.
- Search for an existing version of every new helper.
- A second agent helps you look. The decision is yours.
