# Get to know a codebase before changing it

Priya asks you to make Chairtime's price parser accept commas, because the salon now sells a hair unit for `$1,299.50`. You've never opened that file. An agent could edit it in a minute, but you'd have no idea what else depends on it. Spend fifteen minutes on a map first.

## Run the tests before anything else

Make this the first prompt in any project that already exists:

```text
First run the tests. Tell me the command you used, how many ran,
and what failed. Don't change anything.
```

You learn three things from the answer: whether the project works on your machine, how it's tested, and roughly how big it is. You also learn what was broken **before** you arrived, so you don't waste time blaming your own change. Simon Willison, who writes about working with agents, opens sessions on existing projects this way.

## Ask for one path, not a tour

"Explain this codebase" gets you a page of general statements. Ask about one feature, from the outside in:

```text
Walk me through what happens when a customer books a chair,
from the web request to the database write.
For each step give the file, the line number and the function.
Don't change anything.
```

A useful answer looks like this:

```text
1. web/routes.py:42      create_booking()  reads the form
2. pricing.py:4          parse_price()     turns "$35" into 3500 cents
3. bookings.py:14        add_booking()     rejects overlapping times
4. store.py:88           save()            INSERT into bookings
```

## Check the claims

An explanation from an agent is a claim, and it can be wrong in a confident voice. Line numbers make it checkable. Open two or three of them yourself, and pick the ones your change depends on. If `pricing.py:4` holds something else, ask again and check more.

## Find every caller

Before you change a function, list everything that calls it. That list is your blast radius: if you change what `parse_price` returns, each of those places can break.

A text search is a good start:

```bash
git grep -n "parse_price"
```

It also returns comments, strings and the definition. The exercise below uses Python's `ast` module, which reads code as a structure and reports only real calls. An editor's "find references" does similar work.

No search is complete. Python can look a function up by name while the program runs, and other projects may import yours:

```python
import types

pricing = types.SimpleNamespace(parse_price=lambda text: 3500)

name = "parse_" + "price"
print(getattr(pricing, name)("$35"))
# 3500, and a search for "parse_price(" won't find this call
```

So when an agent says "this function is unused", look for calls by name in config files, templates, scheduled jobs and other repos before you delete it.

## Record what the code does today

Sometimes the code you must change has no tests. Write a few that record its current behaviour, right or wrong. These are called **characterisation tests**, and they tell you when a change moves something you didn't mean to move.

```python
def parse_price(text):
    dollars, _, cents = text.strip().lstrip("$").partition(".")
    return int(dollars) * 100 + int(cents.ljust(2, "0"))

def test_what_parse_price_does_today():
    assert parse_price("$35") == 3500
    assert parse_price("35.5") == 3550
    assert parse_price("$1.999") == 1099  # odd: nearly $2 becomes $10.99

test_what_parse_price_does_today()
```

The last result is surprising. Record it anyway and raise it with Priya. Someone may rely on it, or it may be a real bug. Either way, it should be fixed on purpose and not by accident.

An agent is good at drafting these. Ask it to run the function and write down the results, and tell it not to change the function. The expected values come from the code's own output here, which is fine because the aim is to record. When you test **new** code, that habit is a mistake, as "Write tests that catch wrong code" explains.

## Common mistakes

- **Asking for a change in the first message.** The agent starts editing before either of you knows whether the tests even run.
- **Trusting a tidy explanation.** Open the lines it names.
- **Changing a shared function after checking one caller.** List them all.

## Remember

- First prompt: run the tests and change nothing.
- Ask for one feature's path with files and line numbers, then check a few.
- The list of callers is your blast radius.
- No tests? Record today's behaviour before you touch it.
