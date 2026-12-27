# AGENTS.md: write only what the repo can't say

Every new session on Chairtime starts the same way. The agent runs `pytest`, which fails, because this project uses `python -m unittest`. It edits `schema.sql`, which is generated. You correct it, and tomorrow you'll correct it again. Two lines in the right file would end that.

## What the file is

`AGENTS.md` is a plain Markdown file in the top folder of your repo. Agent tools load it at the start of a session. It has no required fields. The agents.md site says more than 60,000 open-source projects use it, and that a foundation under the Linux Foundation looks after it.

The site gives two rules for conflicts: the file nearest to the code being edited beats one higher up, and what you type in the chat beats both.

Some tools also have a file of their own. If you keep both, make one the source and import it so they can't drift apart. In Claude Code, a `CLAUDE.md` containing the line `@AGENTS.md` does that.

## What the evidence says

A 2026 study (arXiv 2602.11988) tested files like this with several agents and models. In general they **didn't** raise the share of tasks solved, and they added over 20% to the cost on average. Agents did follow the instructions. Overviews of the repository didn't help.

Some vendors' guides, including the one for Codex, still suggest listing the repo's layout. The study points the other way, and an agent can list folders by itself. So keep the file for things that are unusual about your project, and keep it short.

## The test for every line

Ask two questions: could the agent find this out by reading the code, and would it look? If both answers are yes, leave the line out.

| Line | Keep? | Why |
|---|---|---|
| "Run tests with `python -m unittest`" | Keep | Saves a wrong first guess |
| "`schema.sql` is generated. Edit `models.py` and run `make schema`" | Keep | Nothing in the file says so |
| "Prices are in US dollars, stored as whole cents" | Keep | A decision that lives in someone's head |
| "This is a Flask app with a `routes` folder" | Cut | Visible in seconds |
| "Write clean, maintainable code" | Cut | Changes nothing |

A complete file can be this short:

```markdown
# Chairtime

- Run tests with `python -m unittest`. Run one file with `python -m unittest test_pricing`.
- Money is whole cents in US dollars. Never use floats for it.
- `schema.sql` is generated. Edit `models.py`, then run `make schema`.
- If a test looks wrong, stop and say why. Don't edit it to make it pass.
```

## Add lines when something goes wrong

Start with almost nothing. When you correct the same mistake twice, add a line. When a line stops being true, delete it. Review the file in pull requests like any other code, since it steers everyone's agent.

Old lines do harm. If the file names `src/old_pricing.py` and that file is gone, the agent may spend time hunting for it, or create it. The exercise builds a checker for that. You could run one like it in **CI** (continuous integration: checks that run on a server for every change).

> **Try it:** ask your agent to draft the file, then apply the two questions to each line. Expect to delete most of it.

## Guidance isn't a lock

Models follow these instructions most of the time, which is not the same as always. That's fine for style. It isn't enough for "never edit a migration" or "never read `.env`".

- A preference goes in `AGENTS.md`.
- A rule with no exceptions goes in a deny rule or a hook, where a program enforces it. "Turn team rules into checks" covers those.

Writing IMPORTANT in capitals doesn't turn one into the other. If a rule is ignored one time in twenty and that one time matters, move it to something that can block.

## Common mistakes

- **Pasting in the README.** The agent can read the README. You pay for the copy in every session.
- **Keeping secrets in it.** The file is committed, and its text is sent to the model.
- **Never deleting anything.** A long file hides the four lines that matter.

## Remember

- Leave out anything the agent could find and would look for.
- Keep commands, traps, and decisions that aren't in the code.
- The measured benefit is small and the cost is real, so stay short.
- A rule with no exceptions belongs in a check, not in a sentence.
