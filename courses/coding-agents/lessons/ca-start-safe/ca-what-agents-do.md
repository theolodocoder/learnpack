# What a coding agent does, and what to hand over

You maintain Chairtime, a booking app for a hair salon in Harare. This morning's list has four jobs: add tests for the price formatter, change how deposits are charged, fix a typo, and learn async Python for an exam. A coding agent could attempt all four. Only two of them are good to hand over, and this page shows you how to tell.

## What happens when you press Enter

A **coding agent** is a language model (a program that predicts text) connected to tools that read files, edit files and run commands. The model can only ask for a tool to be used. A program on your machine does the work and sends the result back.

```
you: "The deposit test fails. Fix it."
        |
        v
  model asks for a tool  <-----------------+
        |                                  |
        v                                  |
  program checks your rules, runs it       |
        |                                  |
        v                                  |
  result goes back to the model -----------+
        |
        v
  no more tool requests: it writes an answer and stops
```

Three things follow from this loop:

- **It stops when the work looks done.** If nothing in the loop can fail, "looks done" is all it has. Give it a test to run and it has something firmer.
- **It knows only what it has read.** Your files are invisible until a tool opens them.
- **Your rules sit between the asking and the doing.** That's where you control risk, and the next lesson sets it up.

## Three ways to work

| Way of working | What you do | Good for |
|---|---|---|
| **Delegate** | Hand over the task, then check the result | Low risk and easy to check |
| **Pair** | Stay with it, approve the approach, read each change | High risk, or hard to check |
| **By hand** | Do it yourself | Learning the skill |

Two questions decide between delegating and pairing.

**How bad is a mistake?** This is the **blast radius**: how much breaks, and how hard it is to undo. A wrong label is a small one. Login, payments, database migrations (scripts that change the shape of stored data) and deleting data are large ones.

**Can you check the result cheaply?** A failing test that should pass is cheap to check. "Make the code cleaner" isn't, because nobody can say when it's finished.

Here is the morning's list again:

| Task | Risk | Easy to check? | Choice |
|---|---|---|---|
| Tests for the price formatter | Low | Yes | Delegate |
| Change how deposits are charged | High | Yes | Pair |
| Fix a typo | Low | Yes | Delegate, or just fix it |
| Learn async Python | Low | Yes | By hand |

Deposits are easy to check and still need you close by. The check tells you whether it did what you tested. With money, the cases you forgot to test matter too.

## When the goal is to learn

In a trial published by Anthropic in 2026, 52 mostly junior engineers learned a Python library that was new to them. The group with an AI assistant averaged 50% on a quiz straight afterwards. The group that coded by hand averaged 67%, and the widest gap was in debugging questions. The AI group finished about two minutes sooner, which wasn't a statistically significant difference.

One small trial with one library can't settle the question. It did find a useful pattern: people who asked the AI for explanations and follow-ups remembered more than people who only took the code. So when you're learning, write it yourself, and use the agent as a tutor.

## Does it make you faster?

Nobody has a trustworthy number yet. METR, a research nonprofit, has measured it twice:

- **Early 2025:** experienced open-source developers took 19% longer with AI on their own projects (range: 2% to 39% longer).
- **From August 2025, reported in February 2026:** time fell by 18% for ten returning developers and by 4% for 47 new ones. Both ranges include "no change at all".

METR calls the second result very weak evidence for the size of any speedup. Many developers didn't want to do tasks without AI, so the tasks where AI helps most were probably missing. It still thinks developers are likely faster now than in early 2025.

For your own work, time a few similar tasks both ways. Include the time you spend checking and fixing.

## Common mistakes

- **Delegating by size.** A two-line change to login is small and still dangerous. Judge by damage, not length.
- **Delegating something you can't check.** If you couldn't tell a good answer from a bad one, stay close or learn enough to judge first.
- **Using the agent to finish coursework.** You get the grade for the homework and lose the skill it was meant to build.

## Remember

- An agent is a model using tools in a loop. It stops when the work looks done.
- Learning: do it by hand, and ask for explanations.
- High blast radius, or no cheap check: pair.
- Low risk and easy to check: delegate.
