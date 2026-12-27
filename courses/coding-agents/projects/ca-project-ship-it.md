Ship one real feature with a coding agent, and leave a trail that shows you were in charge of it. This is the project to show an employer: it demonstrates that you can direct an agent, check its work and explain the result.

## Requirements

1. A one-page **brief** with checkable "Done when" items.
2. A **plan** you edited, with at least three slices.
3. **Tests seen failing first**, with the output saved.
4. At least **two small PRs** with descriptions you wrote.
5. A **CI run** with tests and a secrets check, plus a protected main branch.
6. **Review notes**: problems you found, and suggestions you rejected.
7. A one-page **write-up**.

GitHub's protected branches are free on public repos. On a private repo without a paid plan, use this instead: CI is green on every PR, and you merged only through PRs.

## Steps

1. **Choose.** Pick a feature that somebody will use and that needs three to five slices. If it touches login, money or personal data, pair on those parts instead of delegating them.
2. **Set the gate first.** Add the workflow from "Turn team rules into checks". Open a PR with a test that fails on purpose and confirm that the merge is blocked. Close it, and keep the screenshot.
3. **Add a secrets check to CI.** Use a maintained scanner such as [Gitleaks](https://github.com/gitleaks/gitleaks), and read its page for the current setup. Turn on [push protection](https://docs.github.com/en/code-security/concepts/secret-security/push-protection) if your repo offers it.
4. **Write the brief and the plan.** Commit both, then commit your edits to the plan separately.
5. **For each slice:** new session, failing test, commit the test, code, your own review, PR.
6. **Keep notes as you go.** For each slice, note the time you spent, the usage or cost your tool shows, and anything you had to correct.
7. **Use the feature yourself.** Click through it, or run it on real data that isn't private.
8. **Write it up** in `SHIPPED.md`.

**No agent?** Do every step and write the code yourself. The brief, tests, small PRs, gate and review notes are the same work. In the write-up, say which parts you would have delegated, and how you'd have checked them.

## The write-up

Keep it to one page:

- What it does, and a link to try it
- What you delegated, what you did together, and what you did by hand, with a reason for each
- One thing the agent got wrong, how you noticed, and what you changed
- One suggestion you rejected, and why
- Rough time and cost, including review
- What you'd do differently

Be exact about numbers. "About four hours, one of them reviewing" is useful. "10x faster" isn't, unless you measured it.

## Check yourself

- Pick any line in the merged diff. Can you explain why it's there?
- Open the repo as a stranger. Can you follow the feature from brief to merge in five minutes?
- Try to merge something broken. Does the gate stop you?

## Stretch goals

- Add a hook that protects one folder, using your `pre_tool_use` exercise. Then show that CI catches a broken change on a machine without the hook.
- Run two independent slices in separate worktrees. Did it save any time once you count the reviews?
- Two weeks later, add a note on what broke, what you changed, and whether the brief could have prevented it.
