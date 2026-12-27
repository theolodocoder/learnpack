# Write a brief the agent can finish

You type "add discounts to Chairtime" and go for tea. You come back to 600 changed lines: discount codes, an admin page, a new database table. The salon wanted to take 25% off on Tuesdays. The agent filled every gap in your request with a guess, and now you have to review the guesses.

## Four parts

A good brief answers four questions. OpenAI's Codex guide uses the same four, and they work with any agent.

| Part | The question it answers |
|---|---|
| **Goal** | What should be different, and for whom? |
| **Context** | Which files, errors or examples matter? |
| **Constraints** | What must stay the same, and what is out of scope? |
| **Done when** | What can we run to see that it's finished? |

Here is the discount request again:

```text
Goal
  Let the salon take a percentage off a booking total.

Context
  Prices are whole cents. Look at pricing.py and test_pricing.py.
  Follow the style of format_cents.

Constraints
  Add apply_discount(total_cents, percent) to pricing.py.
  Half a cent rounds up. A percent outside 0 to 100 raises ValueError.
  Change only those two files. If you need another, stop and ask.
  Out of scope: discount codes, admin pages, database changes.

Done when
  These pass, and so do the existing tests:
    apply_discount(4000, 25)  -> 3000
    apply_discount(45, 10)    -> 41     (exactly 40.5, rounds up)
    apply_discount(4000, 100) -> 0
  Show me the test command and its output.
```

It takes about five minutes to write, and it's short enough to review in one.

## "Done when" must be something you can run

| Vague | Checkable |
|---|---|
| "Discounts work properly" | `apply_discount(4000, 25)` returns `3000` |
| "Make the bookings page fast" | The page makes one database query, and a test counts them |
| "Handle bad input" | A percent of `150` raises `ValueError` |

If you can't write a check, you haven't decided what you want yet. Finding that out now is much cheaper than finding it out in review.

## Examples settle arguments

One precise example beats a paragraph. "Round sensibly" can mean several things. `(45, 10) -> 41` means one.

Pick examples where a likely mistake gives a different answer:

```python
def rounds_up(total, percent):
    return (total * (100 - percent) + 50) // 100

def drops_part_cents(total, percent):
    return total * (100 - percent) // 100

print(rounds_up(4000, 25), drops_part_cents(4000, 25))   # 3000 3000
print(rounds_up(45, 10), drops_part_cents(45, 10))       # 41 40
```

The first example can't tell the two versions apart. The second can. Include at least one ordinary case and one from an edge: zero, the maximum, or a value that needs rounding.

## Say what is out of scope

Agents like to be thorough. If you leave the edges open, you may get a renamed module and a new helper along with your feature, and each extra is something to review. Name the files it may change and the tempting extras to skip.

Leave one way out: tell it to stop and ask if the job turns out to need another file. A hard limit with no way out invites a strange workaround.

## When you don't know what you want

Ask to be interviewed:

```text
I want customers to be able to move a booking. Before any code,
ask me questions one at a time about cases I haven't covered.
Then write a one-page brief with goal, context, constraints and done when.
```

Read the result closely. The wording is the agent's, but the decisions have to be yours.

> **Try it:** take the last ticket you worked on and write only its "Done when". If that takes more than five minutes, the ticket wasn't ready.

## Match the brief to the job

A typo needs one sentence. A change to one function needs a few lines. Use the full brief when the work touches money, data or several files, or when a wrong guess would cost you an hour.

## Common mistakes

- **Describing the code instead of the result.** "Add a class called DiscountManager" fixes the design and still doesn't say what should happen.
- **Leaving rounding, limits and errors to chance.** The agent will choose something, and it may not mention it.
- **Asking for "all tests pass" as proof.** Ask for the command and its output.

## Remember

- Goal, context, constraints, done when.
- "Done when" is a command or an example with real values.
- Choose examples that a likely mistake would fail.
- Name what's out of scope, and let the agent ask.
