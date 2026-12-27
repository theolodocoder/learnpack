# Debug with evidence

Wanjiru, who runs the salon, reports that the cart crashes on the new hair unit. You paste the error into an agent, and thirty seconds later the cart works. The next day the deposit page crashes with the same error. The agent fixed the place in the report. The cause is in a function that both pages share.

## Reproduce it first

A bug you can't trigger is a bug you can't show is fixed. Turn the report into the smallest failing example:

```python
def parse_price(text):
    dollars, _, cents = text.strip().lstrip("$").partition(".")
    return int(dollars) * 100 + int(cents.ljust(2, "0"))

try:
    parse_price("$1,299.50")
except ValueError as error:
    print(error)
# invalid literal for int() with base 10: '1,299'
```

Make that a test. It's red now, and it'll tell you when you're finished.

## Ask for causes before fixes

A model will usually offer a cause, and it'll sound sure. In a July 2026 write-up, an engineer at ClickHouse, a database company, describes using agents on a hard bug. They produced many false but convincing theories, and it took an experienced engineer to filter them. The same write-up reports good results on simpler, well-defined fixes.

So ask for several, with evidence:

```text
The deposit page crashes on "$1,299.50". Don't change any code yet.
Give me three possible causes. For each one, say what we'd see in the
output if it were true, and the smallest command that would check it.
```

Then run the checks and cross theories off:

| Theory | If it's true, we'd see | Result |
|---|---|---|
| The price is empty | `parse_price("")` gives the same message | The message differs. Ruled out |
| The `$` isn't removed | `"$35"` fails too | `"$35"` works. Ruled out |
| The comma breaks `int()` | `int("1,299")` fails | It fails. **This is the cause** |

If the code runs somewhere you can't watch, add a log line that prints the value, trigger the bug, and read the result. Take the logging out afterwards, or keep it if it's safe and useful. Never log passwords, keys or card numbers.

## Fix the cause

A **symptom** is where the bug shows. The **root cause** is what has to change so that it can't happen.

```python
# Symptom: one caller works, and every other caller still crashes
def cart_total(prices):
    return sum(parse_price(price.replace(",", "")) for price in prices)

# Cause: every caller works
def parse_price(text):
    dollars, _, cents = text.strip().lstrip("$").replace(",", "").partition(".")
    return int(dollars) * 100 + int(cents.ljust(2, "0"))

print(parse_price("$1,299.50"), parse_price("$35"))
# 129950 3500
```

Before you accept a fix, ask who else calls this code. If the patch sits in one caller, the others are probably still broken. The list of callers from "Get to know a codebase before changing it" answers that.

Be careful with fixes that hide the error:

```python
def price_or_zero(text):
    try:
        return parse_price(text)
    except ValueError:
        return 0            # the crash is gone, and the item is now free

print(price_or_zero("call us"))
# 0
```

Catching an error is fine when you know what should happen next, such as showing "Please check the price". Swallowing it turns a loud bug into a quiet one.

## "It used to work"

When something broke at an unknown point, let history find it. If the last release worked and today's version doesn't, test the commit in the middle. That rules out half the range. Repeat, and 1,000 commits take about 10 checks.

Git does the bookkeeping:

```bash
git bisect start
git bisect bad                 # the current version is broken
git bisect good v1.4           # this one worked
git bisect run python ../check_price.py
git bisect reset               # return to where you started
```

`git bisect run` tests each step for you: exit code 0 means good, and most other codes mean bad. The check has to exist at every version Git visits, so keep a new one outside the repo, as here. You can hand the whole job to an agent, because the result is easy to check: look at the one commit it names.

## Common mistakes

- **Pasting an error and accepting the first patch.** Ask what causes it and who else is affected.
- **Changing three things at once.** If it works, you don't know why. Change one, then run the test.
- **Arguing with a wrong theory.** Ask for a check that would prove it wrong, then run the check.

## Remember

- Reproduce the bug as a failing test before any fix.
- Ask for several causes, and what you'd see if each were true.
- Fix it where every caller benefits. Don't hide the error.
- For "it used to work", halve the range of commits.
