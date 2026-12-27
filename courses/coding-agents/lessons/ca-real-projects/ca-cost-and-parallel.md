# Control cost, context and parallel work

On Monday you open one session. You fix the login bug, then change some CSS, then ask about a report, then return to login. By four o'clock the agent is slow, it mixes up the two features, and you've reached your plan's limit. The work wasn't unusually hard. The session was.

## Why long sessions cost more

A model keeps nothing between requests, so the tool sends the whole conversation again each time: your messages, its replies, and every file and test output so far. This text is measured in **tokens**, which are pieces of words. The amount the model can take in at once is its **context window**.

Say each turn adds 1,000 tokens of input and gets 500 back:

```python
def input_tokens(turns, new_input=1000, output=500):
    total = history = 0
    for _ in range(turns):
        history += new_input
        total += history
        history += output
    return total

print(input_tokens(30))       # 682500   one session of 30 turns
print(3 * input_tokens(10))   # 232500   three sessions of 10 turns
```

The same 30 turns send almost three times as much when they share one session.

**Caching** softens this. When the start of a conversation hasn't changed, providers usually charge much less for sending it again. So the gap in price is smaller than the gap in tokens. This example also leaves out the tool's own instructions and the automatic summaries that many tools make when a conversation gets long.

## One session per task

Clear the conversation when you switch to something unrelated. It costs less, and the agent isn't distracted by yesterday's files. The table in "Set up so mistakes are cheap" has the commands.

Stay in the same session when the next step needs what's already there, such as fixing a test you both just wrote. If you need to carry something over, ask for a short note first:

```text
Write a handover note: what we changed, what's left, and how to run the tests.
Keep it under 15 lines.
```

Read it, save it, and start the new session with it.

You don't need to manage context by the minute. Current tools have large windows and summarise by themselves. One task per session is most of the benefit.

## Ask narrowly

"Improve this codebase" makes the agent read everything. "In `pricing.py`, make `parse_price` accept commas" makes it read one file. Naming files is the cheapest saving there is.

Long outputs count too. If your test command prints 2,000 lines, ask for a quiet mode or only the failures.

## Match the model to the job

Most tools offer larger and smaller models, and a setting for how much thinking to do. Use a small, quick one for simple and checkable jobs. Use a stronger one when a wrong answer would cost you an hour. If the small one fails twice, move up instead of paying for a third attempt.

Before you let anything run unattended, set a spending limit in the provider's account settings, and a limit on turns or time if the tool has one. An agent stuck in a loop keeps spending.

In a 2026 survey by The Pragmatic Engineer, a newsletter for software engineers, around 30% of those who answered had run into usage limits. Its readers aren't a sample of all developers, but you're not alone if you hit one.

## Two agents need two folders

Two agents in one folder will overwrite each other's files. Git can give each its own: a **worktree** is a second folder with its own branch, connected to the same repository.

```bash
git worktree add ../chairtime-login -b fix-login
git worktree add ../chairtime-css -b new-colours
git worktree list
# later, when a branch is merged:
git worktree remove ../chairtime-login
```

Worktrees separate files. They don't separate everything:

- A new worktree has no `.env`, no installed packages and no build output, because Git doesn't track those.
- Two copies of the app may fight over the same port or the same test database.
- The branches still have to be merged. If both tasks change the same file, you've only delayed the conflict.

So run tasks side by side when they touch different files and neither needs the other's result. Otherwise, do them in order.

Start with two. The agents aren't the limit. You are, because every branch still needs a careful review, and four finished branches at six o'clock make for poor reviews.

## Subagents

Some tools let an agent start helpers, called **subagents**, each with its own context. They suit two jobs: searching a lot of files and returning a short answer, or reviewing work with fresh eyes. They use extra tokens, and splitting a problem among several doesn't make the answer smarter.

## Common mistakes

- **One session that runs all week.** Old details crowd out the current task.
- **Running five agents to feel productive.** Count merged and working changes, not running agents.
- **Leaving a session unattended with no limit.** Set the limit first.

## Remember

- Every turn sends the conversation again. Caching lowers the price, not the size.
- One task per session, with a short note when you need to carry something over.
- Name the files. Match the model to the job. Set a limit.
- Separate tasks, separate worktrees, and no more than you can review.
