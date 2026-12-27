# Ship small pull requests

Mateo opens a pull request (a proposed change for others to review): 1,400 lines, titled "Update bookings". The description is a page of bullet points that an agent wrote about its own work. You're the reviewer. You don't know what it's for, which part is risky, or whether anybody has read it. You'll put it off until tomorrow, and so will everybody else.

## One purpose per PR

A useful test: can you write the title without the word "and"?

| Too much in one | Split into |
|---|---|
| "Add the fifth-visit discount and clean up pricing" | 1. Move the rounding into one function. 2. Add the discount |
| "Move bookings, fix the calendar, bump packages" | Three PRs |

Keep refactoring apart from behaviour changes. In a refactor, the reviewer asks "is everything still the same?" In a feature, they ask "is this change right?" Mixed together, neither question has a clean answer.

## Why size matters more with agents

An agent can write 1,000 lines in minutes. Nobody can review them in minutes.

A January 2026 study looked at 1,210 merged bug-fix PRs written by five agents in Python projects. The agents seemed to differ in how many quality issues they introduced, but most of the difference disappeared once PR size was taken into account. Bigger PRs carried more issues. The authors also found that being merged didn't reliably mean good quality. The issues were counted by an automated scanner, so read this as a trend and not a list of real bugs.

There's no agreed limit on lines. Ask whether a teammate could review it properly in one sitting. Small PRs also give you small undo buttons: if one breaks something, you revert that one.

## Splitting work that's already done

You have a branch with everything in it. Make a clean branch for the first piece, and bring over only the files it needs:

```bash
git switch main
git switch -c pricing-rounding
git restore --source=big-branch -- pricing.py test_pricing.py
python -m unittest
git add pricing.py test_pricing.py
git commit -m "Round discounts in one place"
```

Run the tests on each piece, because it has to work without the rest. If one file holds both changes, add `-p` to the restore command and choose parts of it. Better still, slice it before you build, as in "Plan first, then cut it into slices".

## Review it yourself first

Opening a PR says "I think this is ready". If you haven't read the code, you're asking a teammate to do your part of the job. Go through your own diff in the order from "Review a diff in the right order". It's quicker for you to fix a problem than for someone else to find it.

## Write the description yourself

Agents describe **what** changed, at length. The diff already shows that. A reviewer needs what the diff can't show:

```markdown
## Why
The salon gives 10% off every fifth visit. Staff work it out by hand today.

## What changed
`quote()` applies the discount when the customer has 4, 9, 14... past visits.
Nothing changes for other visits.

## How I tested it
- New tests for 0, 3, 4, 5 and 9 past visits. Seen failing before the code.
- `python -m unittest`: 14 passed
- Booked a fifth visit by hand on staging: $40.00 became $36.00

## Please look at
I'm not sure whether cancelled bookings should count as visits.
They do at the moment.
```

The last part is often the most useful. Saying where you're unsure sends the reviewer to the right place.

Let an agent draft it if you like. Then cut it, correct it, and add the parts only you know. If your team asks people to say when an agent wrote the code, say so.

## Bring proof

Match the evidence to the change:

| Change | Proof |
|---|---|
| Logic | Test output, including the test that failed first |
| Something visible | A screenshot, or before and after |
| A bug fix | How to trigger it before, and the same steps now |
| Speed | Numbers from both versions, with how you measured |
| Docs | A note that you previewed the page and tried the links |

## Common mistakes

- **"While I was in there" changes.** Put them in their own PR, even if it's three lines.
- **Pasting the agent's summary.** It may describe work that was planned and not done.
- **Hiding doubt.** Say "I'm not sure about X". The reviewer will find out anyway, only later.

## Remember

- One purpose per PR, with refactors kept apart.
- Bigger agent PRs carry more issues, and they're harder to review well.
- Read your own diff before anyone else has to.
- Describe why, how you tested it, and what you're unsure about.
