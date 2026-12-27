# Set up so mistakes are cheap

In April 2026 a coding agent working for PocketOS, a software company, hit a login problem in its test environment. It searched for another way in, found an access token in an unrelated file, and used it to delete the production database along with its backups. That took nine seconds. The data was later recovered. The agent could reach a powerful token, and nothing stood between it and the delete.

You can arrange things so that the worst case is a deleted branch.

## Start clean, on a branch

```bash
git status                       # should say "nothing to commit, working tree clean"
git switch -c fix-deposit-test   # a new branch for this task
```

Now every change on screen belongs to the agent, and `main` is safe. Commit before each big step so that you have somewhere to go back to:

```bash
git add test_pricing.py
git commit -m "Add failing deposit test"
```

Don't count on the tool's own undo. Claude Code's documentation, for example, says a file changed only by a shell command isn't tracked by its undo. Git covers it, as long as you committed first.

## Two controls that do different jobs

- A **sandbox** limits what a running command can reach, whatever the command says: which files it can write, and whether it can use the network.
- **Approvals** decide whether a command runs at all: allow, ask you, or deny.

```
agent asks to run a command
   -> approval rules: allow, ask or deny?
        -> sandbox: which files and sites can it reach while it runs?
```

You want both. Approval rules usually read the text of a command, and the same action can be written many ways. A rule that denies `rm` won't notice a Python script that deletes files. A sandbox doesn't care how the command was written, but it's only as strict as its settings, and by default it may still let commands read many of your files.

Neither is perfect. The Claude Code and Grok Build docs both say plainly that parts of these controls aren't a security boundary. For code you don't trust, use a separate container or virtual machine with no keys in it.

## Don't rely on clicking "approve"

Anthropic reported in March 2026 that Claude Code users accepted 93% of permission prompts. After fifty harmless questions, people stop reading. So use prompts for the few things that need thought, and write your "never" list as deny rules:

- reading `.env` files and key folders
- `rm -rf`, `git push --force`, `git reset --hard`
- deploy, publish and database migration commands

Then try one blocked action to prove that the rule works. A rule with a typo may block nothing.

> **Note:** each tool in the table below has a mode that skips the checks. Use it only inside a throwaway container. On your own machine it gives the agent everything you can do.

## Keep production keys off the machine

The agent can use any credential it can read. Give it a test database and a limited key. If a production token has to exist on your laptop, keep it out of the project folder and in a password manager or system keychain. The PocketOS token had been made to manage web domains, but it could also delete databases, and its owner hadn't known.

## Where each control lives in three tools

These names change often. **Last checked: 27 December 2026**, against each tool's official docs. Cursor was renamed Grok Build in late 2026, and its settings folder is still `.cursor`. A dash means we couldn't confirm it.

| What you want | Claude Code | Codex | Grok Build (was Cursor) |
|---|---|---|---|
| Project instructions | `CLAUDE.md`, or `AGENTS.md` if there's no `CLAUDE.md` | `AGENTS.md` | `AGENTS.md`, or `.cursor/rules/*.mdc` |
| Draft that file | `/init` | `/init` | – |
| Plan before editing | `/plan` or Shift+Tab | `/plan` or Shift+Tab | Shift+Tab; also `/plan` in the terminal |
| Who approves actions | Permission modes; terminal and VS Code sessions start in auto mode, where a second model checks actions | Approval policy; by default it asks when a command needs to leave the sandbox | Run modes: Auto-review, Allowlist, Run Everything |
| Block a command | `permissions.deny` in `.claude/settings.json`, or `/permissions` | `prefix_rule()` with `forbidden` in `.codex/rules/` (experimental) | Terminal: deny rules in `config.toml`. Desktop: a `preToolUse` hook |
| Sandbox | `/sandbox`; off until you turn it on | On by default: writes only in the project, no network | `.cursor/sandbox.json`; network blocked by default |
| Review a diff | `/code-review` | `/review` | `/agent-review` |
| Start clean | `/clear` | `/new` or `/clear` | `/new` or `/clear` in the terminal |
| See usage | `/usage` | `/usage` or `/status` | `/usage` in the terminal |
| Undo | `/rewind`, plus Git | Git | Git |
| Hook that blocks | Exit code 2 | Exit code 2 | Exit code 2 |
| Separate checkout | `claude -w name` | **Worktree** in the desktop app | Worktrees in the Agents Window |

Later lessons refer back to this table instead of repeating commands.

## Common mistakes

- **Starting on `main` with unsaved work.** Your edits and the agent's get mixed, and you can't undo one without the other.
- **Writing "never touch production" in the instructions and stopping there.** The model usually follows text. A deny rule or a missing key doesn't depend on that.
- **Approving a script you haven't read.** Open it first, or say no.

## Remember

- New branch, clean state, commit before each big step.
- The sandbox limits what a command can reach. Approvals decide whether it runs.
- Put "never" in deny rules, then test one.
- A key the agent can't read is a key it can't misuse.
