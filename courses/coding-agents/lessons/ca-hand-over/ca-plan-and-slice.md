# Plan first, then cut it into slices

The salon wants customers to be able to move a booking. That touches the bookings page, the overlap check, the database and the text message that goes out. You give an agent one prompt and get one enormous change, and the third file rests on a wrong idea from the first. A plan would have shown you that idea in one line.

## When to plan

Most agent tools have a plan mode: the agent reads code and asks questions, but doesn't edit. The table in "Set up so mistakes are cheap" shows how to turn it on.

Use it when the change touches several files, when there's more than one sensible approach, or when you can't yet describe the result. Skip it for a one-line fix, where a plan costs more than the change.

## Read the plan like a reviewer

A plan is the cheapest place to fix a mistake. Changing a sentence takes seconds. Changing 400 lines doesn't. Look for three things:

1. **Wrong assumptions.** "Bookings are stored in local time." Are they?
2. **Missing cases.** What if the new time is taken? What if the booking is in the past?
3. **Extra scope.** "Also add email notifications." Nobody asked for that.

Here's a plan for moving a booking, with your notes:

```text
1. Add move_booking() to bookings.py
2. Update the page and the text message
      <- two things. Split them.
3. Delete the old booking, then add the new one
      <- if the add fails, the customer loses their slot.
         Check first, then change the time in one step.
4. Add a waiting list for busy times
      <- out of scope. Remove.
```

Send the notes back and ask for a new plan. Get each change into the plan itself, because the plan is what gets built.

## Cut it into slices

A **slice** is one behaviour that you can check by itself. Each one names its files, its check and what it depends on:

| Slice | Files | Check | Depends on |
|---|---|---|---|
| `move`: change the time if it's free | `bookings.py`, `test_bookings.py` | `move_booking` tests | – |
| `page`: a form that calls it | `routes.py`, `test_routes.py` | Posting a taken time shows an error | `move` |
| `text`: tell the customer | `messages.py`, `test_messages.py` | One message per move | `move` |

Build one, check it, commit it, then start the next. If slice two goes wrong, slice one is already safe.

Cut by behaviour, not by layer. "All the database work, then all the pages" gives you nothing to try until the end.

DORA, a long-running research programme on software teams, reported in 2026 that higher AI use goes with more work shipped and also with more instability. It recommends small batches as a countermeasure. That's a link seen across teams, so it doesn't prove that AI causes either one. Small steps help with or without an agent.

The exercise below flags slices with more than three files. That number is this course's rule of thumb. Some honest slices need four.

## When it goes wrong, go back

Halfway through, the agent has built the form around the wrong idea. You have two choices:

- **Keep correcting.** Each message adds to a conversation that already contains the wrong approach, and the code collects patches.
- **Go back.** Return to the last commit, fix the plan, run it again.

Going back is often faster. The docs for Grok Build and Claude Code both advise it, and Claude Code's puts a number on it: after two failed corrections, start a clean session with a better prompt instead of trying a third time.

```bash
git status --short   # look at what you're about to set aside
git stash -u         # put it away, new files included
```

`git stash -u` is safer than deleting, because `git stash pop` brings the work back if you change your mind.

Put what you learned in the new brief: "Change the time on the existing row. Don't delete and re-create it, because a failed insert loses the slot."

## Common mistakes

- **Approving a plan you skimmed.** If you couldn't explain step 3 to a teammate, ask about it.
- **Slices with no check.** "Set up the structure" can't fail, so it can't be finished either.
- **Building every slice before looking.** The errors stack up, and you lose the benefit of slicing.

## Remember

- Plan when it's several files or several possible approaches. Skip it for tiny fixes.
- Fix assumptions, gaps and extras in the plan, before any code.
- One slice is one behaviour with its own check and commit.
- Two failed corrections: go back, improve the brief, start clean.
