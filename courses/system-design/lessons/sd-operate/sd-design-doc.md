# Write the design down and defend it

Two engineers at Seatly agree in a call to "add a queue for tickets". A month later one has built a jobs table and the other has set up Kafka. They had agreed on a word and nothing more. One page, read by both on the first day, would have shown the difference in ten minutes.

## When to write one

A **design doc** is a short text that explains what you will build and why, before you build it. Write one when a change is hard to undo, touches several people's work, or has more than one sensible answer.

Skip it when there is nothing to decide. Malte Ubl, in an article on design docs at Google, puts the value in the trade-offs: if there are none, just write the code. A new column rarely needs a doc. Changing how payments are retried does.

## One page, seven sections

| Section | Answers |
|---|---|
| **Context** | What is happening, and why now? |
| **Goals** | What will be true afterwards? With numbers |
| **Non-goals** | What could be expected, but is left out on purpose? |
| **Design** | How does it work? One diagram, main tables, main calls |
| **Alternatives** | What else did you consider, and why not? |
| **Risks** | What can go wrong, what breaks first, what does it cost? |
| **Success measures** | How will you know that it works? |

**Non-goals** are often written badly. "The system will not lose bookings" is a goal with the word "not" in it. "Refunds stay manual for now" is a real non-goal: someone could reasonably expect automatic refunds, and you are telling them no.

**Alternatives** is the section reviewers read most closely. Include the option of doing nothing, and be fair to each one. If you cannot say when an alternative would be better, you have not understood it yet.

## Write each choice as a trade-off

Use this pattern for the two or three big choices:

> I chose **X** over **Y** because **Z**. It costs us **W**. I would change my mind if **V**.

A real one, from this course:

> I chose a jobs table in Postgres over Kafka because the booking and its job commit in one transaction, and we already run Postgres. It costs us extra load on the main database. I would change my mind if we passed about 1,000 jobs a second, or if several teams needed the same stream of events.

Compare that with "We chose Postgres because it is reliable and scales well." No alternative, no cost, and nothing that would prove it wrong. Every technology's website says the same.

If you cannot fill in **W**, keep looking. Every choice costs something: money, delay, extra work, or a feature you give up.

## Say what breaks first

Readers trust a design more when it admits its limits. Add three facts:

- **Cost:** rough dollars per month, with the source of each price.
- **First limit:** "At 10 times today's traffic, database connections run out first. The next step is a pooler."
- **Failure:** what the user sees when the database, the cache, or an outside service is down.

## Review, then keep it

Send it to the people who will run it and the people who depend on it. Ask a precise question, such as "Is five minutes of delay acceptable for ticket emails?" You get better answers than from "Any thoughts?"

After the decision, keep the doc next to the code. For smaller decisions, a short **architecture decision record** is enough: context, decision, consequences. Michael Nygard described the format in 2011. When you change your mind, write a new record that replaces the old one, so that the history stays readable.

## Explaining it aloud

The same structure works in a system design interview:

1. Ask about the users and agree on three features and a few targets.
2. Name the entities and the API.
3. Draw a simple design that works from start to end.
4. Go deeper where the targets are at risk, with a trade-off for each addition.

Finish the simple design before going deep. Hello Interview says that failing to deliver a complete working design is the most common reason mid-level candidates fail. Its advice is informed opinion from former interviewers who now sell preparation, and not any company's official rule. Interviews vary, and many entry-level jobs have no design round at all.

Think aloud, and when you do not know something, say how you would find out: "I would load-test this before choosing the pool size."

> **Try it:** Take the last technical decision you made. Fill in "I chose X over Y because Z. It costs us W. I would change my mind if V." If one part is hard, that is the part to think about.

The exercise checks that a doc has all seven sections with something in them. It checks structure only. Whether the design is good needs a person.

## Common mistakes

- **Writing it after the code.** Nobody can change anything any more, so the review is for show.
- **Ten pages.** People skim, and the important choice is on page seven. Put details in an appendix.
- **Alternatives nobody would choose.** They are there to make your option look good, and reviewers notice.
- **Goals without numbers.** "Faster" cannot be checked later.

## Remember

- Write a doc when there is a real choice to make.
- Context, goals, non-goals, design, alternatives, risks, success measures.
- X over Y, because Z, at the cost of W, unless V.
- Include the cost and what breaks first.
- Finish a simple, complete design before you go deep.
