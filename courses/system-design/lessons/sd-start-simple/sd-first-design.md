# Turn a vague idea into a first design

A friend in Lagos asks you to build "an app for booking event tickets". Two people start coding. A month later one has built seat maps, the other has built a chat feature, and nobody can buy a ticket. An hour spent agreeing on what the app must do, and how well, would have prevented it.

This course designs that app. It is called **Seatly**, and it grows one problem at a time.

## Pick three things users must do

Write down the few actions that make the product worth using. These are its **functional requirements**: what the system does.

For Seatly:

1. An organiser publishes an event with numbered seats.
2. A visitor searches and views events.
3. A visitor books a seat and pays.

Then write what you are **not** building yet. This list stops arguments later.

- No resale between users.
- No seat map drawing. Seats are a simple list.
- No recommendations.

If someone asks for seat maps next week, you have a decision to change, in the open, instead of a surprise.

## Make quality targets measurable

"It must be fast and reliable" cannot be tested, so nobody can say whether you got there. A usable target has three parts: a **metric** (what you measure), a **number**, and a **unit**.

| Vague | Testable |
|---|---|
| Search is fast | Search answers in under 500 ms for 95% of requests |
| Never oversell | 0 seats sold to two people |
| Always up | 99.9% of booking requests succeed over 30 days |

"For 95% of requests" is usually written **p95**, the 95th percentile: 95 of every 100 requests are at least this fast. Averages hide the slow ones, as you will see in "Know when it is broken".

Two to four targets are enough. Choose the ones that would make you change the design. "0 seats sold twice" will shape the database. "Works in dark mode" will not.

## Entities, then the API, then boxes

Work in this order, because each step feeds the next.

**1. Entities:** the main things you store. For Seatly: `event`, `seat`, `booking`, `user`.

**2. API:** the calls that make the three actions possible.

```text
POST /events              publish an event
GET  /events?q=jazz       search
GET  /events/42           view one event and its seats
POST /bookings            book a seat
```

**3. Boxes:** the machines and programs that serve those calls.

```text
+---------+      +-----------+      +------------+
| Browser | ---> | Seatly app| ---> |  Postgres  |
+---------+      +-----------+      +------------+
```

People often draw the boxes first. Then they end up with a queue and a cache and no idea which user action needs them.

## The default first design

Start with one application and one **relational database** (tables with rules and links between them, such as Postgres). Run both on managed hosting so that somebody else handles backups.

This gets you far. OpenAI described in January 2026 how ChatGPT and its API run on one Postgres primary, the server that takes all writes, with nearly 50 read-only copies. Newer write-heavy workloads go to other systems, but that one database carried a very large product.

Keep the code in one application too. Martin Fowler's advice from 2015 is to start with a **monolith** (one program, deployed as one piece). The right places to split a system are hard to see early, and **microservices** (many small programs calling each other) carry a running cost that slows a small team.

Finish this simple design so that all three actions work from start to end. Only then look for weak points.

## Add a box only when you can name the target it fixes

For every addition, complete this sentence:

> We add **[component]** because **[target]** fails when **[situation]**.

- "We add a cache because search misses 500 ms at p95 when a big show goes on sale." That is a reason, and you can measure it before and after.
- "We add Kafka because it scales." No target, so leave it out.

Each new part has to be deployed, watched, paid for and repaired at night. The sentence makes sure you get something for that.

There are exceptions. If a target is known on day one, design for it on day one. A payment app needs protection against double charges from its first release, not after the first complaint.

> **Try it:** Take an app you use every day. Write its top three actions, two things it clearly chose not to do, and one testable target. It should take five minutes.

## Common mistakes

- **Listing ten features.** If everything is in version one, nothing has been decided. Three is a useful limit.
- **Targets with no number.** "Highly available" means different things to each person who reads it.
- **Copying the design of a huge company.** Their diagram answers problems you do not have, and leaves out the years they ran on something simpler.
- **Skipping the "not building" list.** People will assume the feature they want is included.

## Remember

- Three user actions, a short list of what you will not build, and two to four measurable targets.
- A target needs a metric, a number and a unit.
- Order: entities, API, boxes.
- Default: one app and one relational database, working from start to end.
- Every extra component must name the target it fixes.
