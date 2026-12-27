# Write tests that catch wrong code

Chairtime joins overlapping bookings to show when a stylist is busy. An agent wrote the function and four tests, and all four pass. Then a stylist with one long booking and a short one inside it shows as free at noon. The tests ran every line of the code. They just never asked the question that mattered.

## A good test fails on wrong code

Any test can pass on right code. `assert True` does. A useful test also **fails when the code is wrong**, so judge a test by the mistakes it would catch.

Here's a version with a bug. It joins bookings but forgets that an earlier one may end later:

```python
def merge(intervals):
    merged = []
    for start, end in sorted(intervals):
        if merged and start <= merged[-1][1]:
            merged[-1] = (merged[-1][0], end)      # bug
        else:
            merged.append((start, end))
    return merged

print(merge([(9, 11), (10, 12)]) == [(9, 12)])   # True: this test sees nothing wrong
print(merge([(9, 13), (10, 11)]) == [(9, 13)])   # False: this one catches the bug
print(merge([(9, 13), (10, 11)]))                # [(9, 11)]
```

Both tests are about overlapping bookings. Only the second puts a short one inside a long one.

## Where bugs hide

You don't need clever inputs. Go through this list for each function:

| Edge | For bookings |
|---|---|
| Empty | No bookings today |
| One item | A single booking |
| Exactly on the line | One ends at 11:00, the next starts at 11:00 |
| Out of order | The afternoon booking was added first |
| One inside another | 9 to 13, and 10 to 11 |
| Duplicates | The same booking twice |
| Not allowed | It ends before it starts |

"Exactly on the line" catches many bugs, because `<` and `<=` differ only there.

## Work out the answer yourself

An agent often writes a test by running the code and copying down the result. If the code is wrong, the test now protects the bug.

Get expected values from the rules, not from the program. Do it by hand: 10% off 45 cents is 40.5, and the salon rounds half a cent up, so the answer is 41. If the code says 40, the code is wrong.

This is the opposite of the characterisation tests in "Get to know a codebase before changing it". There you record what old code does. Here you decide what new code should do.

## Check what shouldn't change

A function can return the right answer and still damage something on the way:

```python
def busy_times(bookings):
    bookings.sort()          # sorts the caller's own list
    return bookings

queue = [(14, 15), (9, 10)]
result = busy_times(queue)
print(result)   # [(9, 10), (14, 15)]   correct
print(queue)    # [(9, 10), (14, 15)]   the caller's list changed too
```

To catch it, keep the input in a variable, call the function, then check that the variable is what it was.

## Coverage counts lines, not checks

**Coverage** is the share of your code that ran during the tests. It's useful for finding code that no test touches. It says nothing about whether anyone looked at the result:

```python
def deposit(cents):
    return cents * 2        # should be 20%

def test_deposit():
    deposit(4000)           # runs every line, checks nothing

test_deposit()
print("passed, with 100% coverage")
# passed, with 100% coverage
```

So "we're at 95%" answers a different question from "would we notice if this broke?"

## Break it on purpose

The quickest way to judge a test file is to damage the code and run it. Change `<=` to `<`, or `+` to `-`, or remove a line. If everything stays green, you've found a gap.

Tools can do this for you. It's called **mutation testing**, and `mutmut` is one for Python. It runs your tests many times, so it's best aimed at your most important modules.

You can ask an agent for the same thing:

```text
Make five small wrong versions of merge(), one at a time, and run the tests
against each. List the ones the tests didn't catch. Restore the original
code after each one.
```

The exercise works this way. You write the check, and four broken versions try to get past it.

## Common mistakes

- **Many tests of one ordinary case.** Ten overlapping pairs teach you less than one empty list.
- **Checking only that nothing crashed.** Assert the value.
- **Copying the expected value from the output.** Work it out from the rule.

## Remember

- A good test fails on wrong code.
- Look at the edges: empty, one, exact boundary, out of order, inside, invalid.
- Work out expected values by hand.
- Coverage shows what ran, not what was checked.
