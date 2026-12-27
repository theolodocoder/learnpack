**Goal:** a written plan that says, for every screen, where its data comes from on Seatly's busiest day, and what happens if the cache dies.

This is a design project. Deliver one Markdown file, `read-plan.md`. No code.

## The situation

A famous singer's show goes on sale at 18:00 on Friday. These are the expected figures for the first ten minutes:

| Screen | Requests/s | Database time per request today | Notes |
|---|---|---|---|
| Event page | 3,000 | 40 ms | six queries, the same for every visitor |
| Search | 400 | 180 ms | `WHERE city = ? ORDER BY starts_at`, no index |
| Seat availability, on the event page | 3,000 | 8 ms | changes every second |
| Seat check, during booking | 60 | 2 ms | must be exact |
| My bookings | 150 | 90 ms | `WHERE user_id = ? ORDER BY created_at DESC`, no index |
| Organiser dashboard | 5 | 900 ms | sums over all bookings of an event |

What you have today:

- 4 app servers with a pool of 15 connections each
- one Postgres primary with `max_connections = 100`, no replicas and no cache

## What to write

1. **How much work this is.** For each row, requests per second × database time ÷ 1,000 gives the number of connections it keeps busy. Add them up and compare with what you have.
2. **A decision per screen:** index, cache or replica, or a mixture. Give one sentence of reason for each, and use the cheapest option that works.
3. **Allowed staleness per screen,** in seconds, and why nobody is harmed by it.
4. **Cache details** for each cached item: the key, the TTL, what deletes it, and what prevents a stampede.
5. **The work again, after your changes.** State your assumptions, such as "with the index, search takes about 5 ms" or "the hit rate is 95%".
6. **The plan for a dead cache.** How many requests may reach the database, and what do the others see?
7. **Read-your-writes.** Which users must read from the primary, on which screens, and for how long?

## Plan

1. Do the sum in part 1 first. It shows which rows matter, and they may not be the ones you expect.
2. Fix the missing indexes on paper before you add anything new.
3. Mark the screens where old data does harm. They stay on the primary.
4. Choose for the rest, then do the sum again.
5. Write the cache failure plan last and check that its numbers fit your connections.

## Check yourself

- Part 1 should come to about **234 busy connections**, against the 60 that the app can open. The event page alone needs 120.
- The seat check during booking must not use a cache or a replica.
- The two missing indexes should appear before any cache for those screens.
- If your cache holds 95% of event page views, the database still gets 150 of them a second. With the cache gone it gets 3,000. Does your plan say who is refused?
- If you add replicas or app servers, count the connections again.

## Stretch goals

- Do the plan again for ten times the traffic. Which decision changes first?
- Design a waiting room: how many people per second do you let in, and which number in your plan sets that limit?
