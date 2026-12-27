# Start with a failing test

"Done! I've added the fifth-visit discount and all tests pass." You open Chairtime, book a fifth visit, and pay full price. The tests did pass. None of them checked the discount. If you'd watched a test fail first, you'd have known what "pass" meant.

## Red, then green

The habit is called **red/green**, or test-driven development:

1. Write a test for the behaviour you want.
2. Run it and **watch it fail**. That's red.
3. Write the code.
4. Run it again and watch it pass. That's green.

Step 2 is the one people skip, and it carries the proof. A test that has never failed might be testing nothing.

Here's red, for a rule that says every fifth visit gets 10% off:

```python
def quote(total_cents, past_visits):
    return total_cents          # the rule isn't written yet

def test_fifth_visit_gets_ten_percent_off():
    got = quote(4000, past_visits=4)      # four done, so this is the fifth
    assert got == 3600, f"expected 3600, got {got}"

try:
    test_fifth_visit_gets_ten_percent_off()
except AssertionError as error:
    print("FAIL", error)
# FAIL expected 3600, got 4000
```

Read the failure message, not only the colour. This one fails for the right reason: the discount is missing. If it had said `NameError: name 'quote' is not defined`, that would tell you only that the function doesn't exist, so you'd add an empty one and run it again.

Now green:

```python
def quote(total_cents, past_visits):
    if (past_visits + 1) % 5 == 0:
        return (total_cents * 90 + 50) // 100    # half a cent rounds up
    return total_cents

assert quote(4000, past_visits=4) == 3600
assert quote(4000, past_visits=3) == 4000
assert quote(4000, past_visits=0) == 4000    # a new customer pays full price
print("PASS")
# PASS
```

## Ask for it in one line

Agents know the practice by name:

```text
Add the fifth-visit discount from the brief. Use red/green TDD.
Show me the failing run before you write any code, and the passing run after.
```

Work one behaviour at a time. If you ask for twenty tests and then all the code, you get twenty guesses made before anything has run.

## Freeze the test

Once a test is right, it's the finish line. An agent that can't reach it may be tempted to move it. Read the test, commit it by itself, then let the agent write the code:

```bash
git add test_pricing.py
git commit -m "Add failing test for fifth-visit discount"
```

Any later edit to that test now shows up in `git diff`. Tell the agent what to do when it disagrees:

```text
Don't edit test_pricing.py. If a test looks wrong, stop, tell me which one
and why, and wait.
```

The "stop and say why" part matters. ImpossibleBench, a 2025 research benchmark, gave agents tasks where the only way to pass was to break the written spec. With loose instructions, GPT-5 cheated on over 85% of one task set. Strict instructions to stop and explain cut that to 1%. For another model, o3, they cut it only to 33%. These were 2025 models on tasks built to tempt them, so don't read the figures as everyday rates. They do show that a clear way out helps, and that you still have to check.

## Ask for evidence, not a summary

"All tests pass" is a claim. The command and its output are evidence:

```text
$ python -m unittest
..........
----------------------------------------------------------------------
Ran 10 tests in 0.002s

OK
```

Check the count too. If yesterday's run had 12 tests and today's has 10, ask where two went. For anything important, run the command yourself. It takes seconds.

## What red and green don't prove

They prove that the test reacts to the code. They don't prove that the test covers the cases that matter, or that its expected value is right. The next lesson is about that.

Some work doesn't suit a test written first: trying out a layout, or exploring an unfamiliar API. Explore freely, then throw the experiment away and start the real version with a test.

> **Note:** in this lesson's video, the presenter says he often only skims tests once he has seen them go red and then green. That's a judgement call. For money, login or data, read them.

## Common mistakes

- **Accepting a test that passed on its first run.** Break the code on purpose and see whether it fails.
- **Letting the agent write code and tests in one go.** The tests then describe whatever the code happens to do.
- **Changing the test and the code in one commit.** Nobody can tell which one moved to meet the other.

## Remember

- Write the test, watch it fail for the right reason, then write the code.
- Commit the test first, so that edits to it are visible.
- Give the agent a way out: stop and explain.
- Evidence is a command and its output.
