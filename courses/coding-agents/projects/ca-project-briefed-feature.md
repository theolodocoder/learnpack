Take one small feature from a vague idea to a brief, a reviewed plan and a first slice. You'll finish the feature in project 4, so choose something you want to exist.

## Choosing the feature

Pick something that needs two to four slices and touches two to six files. Good examples: export to CSV, a search box, a reminder message, a new report. Avoid login and payments this time.

If you have no project of your own, use the Chairtime sample from project 3. The feature: customers can move a booking to another time.

## Requirements

- A one-page brief with goal, context, constraints and "Done when".
- At least three examples with real values, one of them an edge case.
- A plan with your edits visible.
- Two to four slices, each with its own check.
- An `AGENTS.md` of 15 lines or fewer.
- Only the first slice is built.

## Steps

1. **Map the code.** Ask the agent to run the tests, then to walk you through the part you'll change, with files and line numbers. Open three of those lines and check them.
2. **Write `docs/brief.md`.** Write "Done when" first. If it's hard to write, ask the agent to interview you, then edit the result.
3. **Get a plan.** Use plan mode, so that nothing is edited yet. Save it as `docs/plan.md` and commit it.
4. **Edit the plan.** Look for wrong assumptions, missing cases and extra scope. Change at least one thing, or write down why nothing needed changing. Commit again, so that the difference shows.
5. **Cut it into slices.** For each one, write the files, the check and what it depends on.
6. **Write `AGENTS.md`.** Ask two questions about each line: could the agent find this by reading the code, and would it look? Delete the line if both answers are yes.
7. **Build slice 1.** Start a clean session and give it the brief and the slice. Stop when its check passes.
8. **Read the diff.** Compare it with the brief before you commit.

**No agent?** Write the brief, plan, slices and `AGENTS.md` yourself, wait a day, then review the plan as if somebody else wrote it. Build slice 1 by hand, working only from the brief. Note every place where the brief didn't tell you enough.

## Check yourself

- Give the brief to someone who doesn't know the feature. Can they tell you how to check that it's done?
- Does the diff contain anything that the brief didn't ask for?
- Could you delete slice 1 and rebuild it from the documents alone?

## Stretch goals

- Run slice 1 twice in clean sessions with the same brief. Every difference between the results is something the brief left open.
- Run your `stale_refs` exercise on your own `AGENTS.md`.
