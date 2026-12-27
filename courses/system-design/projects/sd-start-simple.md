**Goal:** a one-page design for the first version of Seatly that a teammate could start building tomorrow.

Work in Markdown, in a new repository. You will add to it in the next projects. No code yet.

## What to include

1. **Three features.** What an organiser or visitor must be able to do.
2. **Not building.** At least two things that someone could reasonably expect, and that you are leaving out.
3. **Two to four targets.** Each with a metric, a number and a unit. One of them must be about selling a seat twice.
4. **An estimate that leads to a decision.** Use the numbers below.
5. **Entities.** The main things you store, with their most important fields.
6. **Five endpoints.** Method, path, what it returns, and the most important error.
7. **A two-box diagram.** One app and one database.

## Numbers for the estimate

- 60,000 visitors a day, about 15 requests each.
- 4,000 bookings a day, about 500 bytes each, kept for 5 years.
- Friday evening is about 8 times busier than the average.

## Plan

1. Write the features and the "not building" list. Take 15 minutes at most.
2. Write the targets. Read each one and ask: could I write a test for this?
3. Work out average and peak requests per second, and storage. Finish with a sentence that starts "So we will...".
4. List the entities, then the endpoints that the three features need.
5. Draw the diagram in a code block, like the ones in the lessons.
6. Cut until it fits on one printed page.

## Check yourself

- Your averages should be close to **10 requests per second**, the peak close to **83**, and the bookings about **3.7 GB** after five years.
- Try each feature on your endpoints, step by step. Can a visitor get from "I want to see jazz" to "I have a ticket" using only those five?
- Does the create-booking endpoint take a `user_id` or a price from the body? It should not.
- What does it return when the seat has just been taken? It should be 409.
- Is there a cache, a queue or a second service in the diagram? If so, name the target that fails without it, or remove it.

## Stretch goals

- Give the page to a friend and ask them to explain the app back to you. Rewrite whatever they got wrong.
- Write the full request and response for `POST /bookings`, including two different errors.
