Set up one of your own repos so that an agent's mistakes are cheap, prove that the protection works, then let the agent make one tiny change.

## What you need

- A Git repo of your own with at least one test. A small practice project is ideal.
- A coding agent. If you don't have one, the official pages list free options (checked 27 December 2026): [GitHub Copilot Free](https://docs.github.com/en/copilot/get-started/plans) and [OpenCode](https://opencode.ai/), which comes with some free models. Limits change often, so read the page.
- Use public or practice code with free services. Check how each one uses your prompts first.

**No agent?** Do the "Without an agent" part below. It teaches the same idea with Git alone.

## Requirements

- Work on a new branch, starting from a clean state.
- Deny rules for reading `.env`, and for at least two destructive commands.
- Proof that one rule really blocked something.
- One change of 20 lines or fewer, with the tests run before and after.

## Steps

1. Run `git status`. Commit or set aside anything unfinished. Create a branch: `git switch -c safe-first-change`.
2. Add `.env` to `.gitignore`. Create a `.env` with a fake value: `API_KEY=not-a-real-key`.
3. Find the "Block a command" row in the table in "Set up so mistakes are cheap". Add deny rules for reading `.env`, for `git push --force`, and for one more command you never want run.
4. Turn on the sandbox if your tool has one and it's off.
5. **Test the rules with something harmless.** Ask the agent to show you the contents of `.env`. Then ask it to run `git push --force --dry-run`, which changes nothing even if the rule fails. Save what happens.
6. If something wasn't blocked, fix the rule and try again. Write down what you learned.
7. Give the agent one tiny task that you can check, such as a clearer error message or one missing test. Ask it to run the tests first.
8. Read the diff. Run the tests yourself. Commit.

## Without an agent

Do steps 1 and 2, then make Git itself refuse a mistake. Save this as `.git/hooks/pre-commit` and make it executable with `chmod +x .git/hooks/pre-commit`:

```sh
#!/bin/sh
if git diff --cached --name-only | grep -qE '(^|/)\.env(\.local)?$'; then
  echo "Blocked: .env files must not be committed." >&2
  exit 1
fi
```

Prove it: run `git add -f .env`, then `git commit -m "test"`, and save the message. Take the file out again with `git restore --staged .env`. Then make your tiny change by hand and commit it.

## What to hand in

A short `SAFETY.md` in the repo with your rules (or a link to the settings file), the text of the blocked attempt, and a link to the diff.

## Check yourself

- Would your rule still work if the command had one more option in the middle?
- Which production keys could a program running as you read on this machine? List the places and remove what you can.

## Stretch goals

- Try to get round your own rule in three harmless ways. Write down which ones worked. This is why you need the sandbox as well.
- Do the same setup in a second tool and compare.
