# Turn team rules into checks

Chairtime now has four developers, and all of them use agents. The team agreed that nobody edits old database migrations. It's in `AGENTS.md`, and it's in the wiki. On Thursday a migration changed anyway, and nobody could say how. A rule that lives only in a document depends on everyone, and every agent, remembering it.

## Three levels

| Level | Where it lives | How strong is it? |
|---|---|---|
| **Guidance** | `AGENTS.md`, the brief | Usually followed |
| **Local checks** | Hooks and deny rules on your machine | Blocks what it recognises. Can be switched off |
| **The gate** | CI plus a protected main branch | Applies to everyone, whoever wrote the code |

Put each rule at the lowest level that's strong enough. Style preferences can be guidance. "Tests must pass" belongs at the gate.

## Hooks: quick feedback on your machine

A **hook** is a small program that your agent tool runs at a set moment, such as just before a file is edited. If the program finishes with exit code 2, the action is blocked, and your message can go back to the agent. All three tools in the table in "Set up so mistakes are cheap" work this way.

```python
import posixpath

def check_edit(path, protected=("migrations",)):
    path = posixpath.normpath(path)
    for folder in protected:
        if path == folder or path.startswith(folder + "/"):
            return 2, f"Blocked: {path} is protected. Add a new migration instead."
    return 0, ""

print(check_edit("src/../migrations/001.sql"))
# (2, 'Blocked: migrations/001.sql is protected. Add a new migration instead.')
print(check_edit("migrations_guide.md"))
# (0, '')
```

Two details matter. The path is tidied first, or `src/../migrations` would slip past. And the message says what to do instead, because an agent that hears only "no" will look for a way round.

A hook on the edit tool doesn't see a shell command that changes the same file. That's why it's the middle level. It gives quick feedback and catches honest mistakes. It isn't a security boundary.

## The gate: CI and a protected branch

CI runs your checks on a server for every pull request. A **protected branch** refuses a merge until those checks pass. Together they apply to everybody, including someone who has never opened an agent.

This is a complete workflow for GitHub:

```yaml
# .github/workflows/check.yml
name: check
on: pull_request
permissions:
  contents: read
jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v6
      - uses: actions/setup-python@v5
        with:
          python-version: "3.13"
      - run: python -m unittest
```

`permissions: contents: read` means that the job can't change the repo, even if something in it misbehaves.

Then, in the repository settings, protect `main`: require a pull request, require the `test` check, and turn off bypassing for administrators. GitHub offers protected branches free on public repositories. Private ones need a paid plan.

## Keep the enforced list short

Four checks cover most teams:

1. Tests
2. Types or lint (a tool that flags likely mistakes)
3. A secrets scan
4. Protected folders

Every check costs time on every change. If one often fails for no good reason, people learn to ignore it. Fix it or remove it.

## Decide what always needs a person

In September 2026 The Pragmatic Engineer reported that several teams, including ones at OpenAI and Anthropic, now sort changes by blast radius: high-risk changes must have a human review, and some low-risk ones don't. This is what some teams do, not a proven best practice. If your team is new to agents, have a person review everything first and relax later, when you have a record to look at.

A sensible "always a person" list:

- login and permissions
- money
- database changes and deletes
- servers and deployment
- CI settings, hooks and the agent's own rules

Look at the last line closely. An agent that can edit the checks can switch them off, so changes to the gate need the strictest review. On GitHub, a `CODEOWNERS` file can require a review from named people for chosen folders.

## Who is responsible

Two rules keep this simple:

- **Whoever opens the pull request owns it.** "The agent wrote it" doesn't explain a bug to a customer.
- **An agent never approves its own work and never holds production keys.** A second agent's review is useful input, and it doesn't replace the person who answers for a high-risk change.

## Common mistakes

- **Writing twenty rules in `AGENTS.md` and enforcing none.** Pick the three that would hurt and make them checks.
- **Treating the hook as the gate.** Someone can work on a machine without it.
- **Letting an agent fix CI by editing CI.** The build goes green, and the check is gone.

## Remember

- Guidance asks, hooks catch, and CI with a protected branch decides.
- Enforce a few checks that everyone trusts.
- Money, login, data, deployment and CI changes need a person.
- The person who opens the pull request owns it.
