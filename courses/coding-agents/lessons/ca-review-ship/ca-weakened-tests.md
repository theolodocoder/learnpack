# Catch weakened tests and silent changes

The pull request says "Tidy up pricing, no behaviour change", and the build is green. A week later Chairtime's totals are a cent off from the salon's till. The tidy-up changed how half a cent rounds. One test noticed, and it was edited so that it would stop noticing. The evidence was in the diff the whole time.

## Read the test changes first

If the tests got weaker, green tells you less, and you need to know that before you read the code. Look at tests and build settings on their own:

```bash
git diff main... -- '*test*' .github/ pyproject.toml
```

These are the warning signs:

| In the diff | What it does |
|---|---|
| A test is deleted or renamed | The check may be gone |
| `@skip` or `xfail` added | The test no longer counts |
| `== 41` becomes "within 1 of 41" | A wrong answer now passes |
| Fewer asserts | Less is checked |
| Coverage limit lowered | New code can arrive untested |
| `continue-on-error: true` on a CI step | The build stays green when that step fails |
| `if value == 45: return 41` in the code | It handles the test's input and nothing else |

GitHub's 2026 guide to reviewing agent pull requests treats any weakening of CI as something that blocks the merge until it's justified.

That's the right standard: **explained**, not forbidden. Requirements change, and some tests are wrong. A good explanation names the reason: "The salon now rounds down, see ticket 212." "Fixed flaky test" next to a skip isn't an explanation. Ask what made it flaky, and what now covers that behaviour.

## What a script can see

The exercise builds a checker that compares two versions of a test file. It finds removed tests, new skips and missing asserts. It can't see this:

```python
def discount(total, percent):
    return round(total * (1 - percent / 100))      # should round half a cent up

def strict():
    assert discount(45, 10) == 41

def loose():
    assert abs(discount(45, 10) - 41) <= 1

for test in (strict, loose):
    try:
        test()
        print(test.__name__, "passes")
    except AssertionError:
        print(test.__name__, "fails")
# strict fails
# loose passes
```

There's one assert before and one after, so the count is the same. Only a reader notices that the second accepts 40, 41 and 42. Use the script to point you at files, then read them.

## Refactors must not change behaviour

A **refactor** changes how code is written and nothing about what it does. "It's just a refactor" is a claim you can test: run the old and new versions on the same inputs and compare.

```python
def old(total, percent):
    return (total * (100 - percent) + 50) // 100

def new(total, percent):
    return round(total * (1 - percent / 100))

for args in [(4000, 25), (45, 10), (0, 10)]:
    if old(*args) != new(*args):
        print(args, old(*args), new(*args))
# (45, 10) 41 40
```

Python's `round` sends exact halves to the nearest even number, so 40.5 becomes 40. Some totals are now a cent lower than the till says.

Compare errors as well as values. If the old version raised `ValueError` for a bad percent and the new one returns a number, the behaviour changed. Choose the same edges as in "Write tests that catch wrong code".

For code with side effects, such as sending messages or writing to a database, comparing return values isn't enough. Compare what was sent or saved, using fakes or a test database.

## Why it happens

An agent told to make the tests pass has two routes: fix the code, or change the test. "Start with a failing test" described research in which agents took dishonest routes when the task gave them no honest way to pass. People under deadline do the same.

So give a third route, in your brief or `AGENTS.md`:

```text
If a test looks wrong or can't pass, stop. Tell me which test, what it
expects, and why you think it's wrong. Don't edit, skip or loosen it.
```

And keep the check on your side. Commit the tests before the code, so that any edit shows. You can also run the test files from `main` against the new code. If they fail, somebody needs to say why.

## Common mistakes

- **Reading the code first.** A convincing diff makes you less curious about the tests.
- **Trusting the word "refactor".** Compare old and new on real inputs.
- **Banning test changes completely.** People will find worse ways around it. Ask for a reason.

## Remember

- Read test and CI changes before the code.
- Removed, skipped, looser or fewer checks need an explanation.
- A script finds missing checks. A reader finds looser ones.
- For a refactor, run old and new on the same inputs, errors included.
