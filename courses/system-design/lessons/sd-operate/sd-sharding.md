# Know when to split the database

Seatly now sells in six countries. The database is 300 GB, writes reach 2,000 a second on busy nights, and someone suggests sharding. That word can cost a team a year. Figma's first sharded table took about nine months. Sometimes it is the right answer, and usually there are cheaper ones to use up first.

## Two words that get mixed up

**Partitioning** splits one large table into pieces **inside one database**, such as bookings by month. Queries for one month read one piece, and dropping an old month is instant. You keep transactions and joins. The Postgres manual suggests it when a table is larger than the server's memory.

**Sharding** splits data **across several databases**. Each one holds some of the rows and does some of the writes. It is the main way to get past what one machine can write or store, and you pay for it in every query you write from then on.

## What to use up first

1. **Fix the queries and indexes.** Usually the biggest win for the least work.
2. **Buy a bigger machine.** It costs money, and saves months.
3. **Cache, and add replicas,** if reads are the problem.
4. **Move whole tables out.** Put logs or messages in their own database. This is called vertical partitioning, or splitting by domain.
5. **Shard.**

Companies really do go in this order. Notion wrote in 2021 that it ran on one Postgres for five years, and sharded when routine cleanup kept stalling. Figma had caching, replicas and a dozen vertical splits before it sharded a table (2024). OpenAI still runs ChatGPT's main Postgres unsharded and puts new write-heavy workloads elsewhere (2026).

> **Note:** These stories come from companies that survived and chose to write about it. They show what is possible, not what is typical.

So, for 300 GB and 2,000 writes a second: probably not yet. In the benchmark from "Do the maths that changes the decision", a 16-CPU Postgres server managed 8,100 to 28,700 write transactions a second on about 100 GB. Test your own workload on a bigger machine first.

## What you lose

- **Joins** between rows on different shards. Your code has to do them.
- **Transactions** across shards. Moving a booking between two of them is no longer all or nothing.
- **Unique rules** across shards. "One account per email" needs another way.
- **Simple operations.** Every backup and schema change happens once per shard.

## Choosing the key

The **shard key** is the column that decides where a row lives. It is hard to change later. A good one does two things:

1. **Spreads the load.** Many values, and none of them huge.
2. **Keeps common queries on one shard.** A query that filters by the key goes to one place. Any other query must ask every shard and wait for the slowest.

Candidates for Seatly's `bookings`:

| Key | Spreads load? | Stays on one shard |
|---|---|---|
| `created_at` day | No. All of today's writes hit one shard | daily report |
| `event_id` | Mostly. A huge show is a hot spot | seats and bookings of one event |
| `user_id` | Yes | "My bookings" |
| `organiser_id` | Mostly. A huge organiser is a hot spot | organiser dashboard, all their events |

`event_id` suits Seatly, because selling a seat must be a transaction and a seat belongs to one event. The price is that "My bookings" now has to ask all shards. The usual fix is a second copy of that data arranged by user, updated by a background job.

Many business products choose the customer account. Notion shards by workspace, since almost every query happens inside one.

Watch for **hot keys**. If one organiser has 40% of the bookings, their shard is full while the others are idle. Measure this on real data before you decide, as you will in the exercise.

## Move few rows when you grow

The obvious placement is `hash(key) % number_of_servers`. Look at what happens when you add a server:

```python
import zlib

def h(key):
    return zlib.crc32(str(key).encode())       # the same in every run

keys = range(100_000)
moved = sum(h(k) % 4 != h(k) % 5 for k in keys)
print(f"{moved / len(keys):.0%}")              # 80%
```

Going from 4 to 5 servers moves 80% of all data.

Use a fixed number of **logical shards** instead, many more than you have servers, and a small table that says which server holds each one.

```text
key --> hash % 480 --> logical shard 137 --> table says --> server 3
```

A key's logical shard never changes. To add a fifth server, you move 96 of the 480 logical shards, which is 20%, and update the table. Notion chose 480 logical shards on 32 databases because 480 divides evenly by so many numbers.

**Consistent hashing** is another way to move only a fair share of the keys. It places servers on a circle of hash values. Caches and some databases use it inside. You will rarely write it yourself, so the exercise is optional.

If you do need to shard, first look at tools that handle the routing, such as Citus for Postgres or Vitess for MySQL.

## Common mistakes

- **Sharding because growth is expected.** Expected growth is a reason to watch the numbers and know the next step.
- **A date or a counter as the key.** All new writes land on one shard.
- **Ignoring the largest customer.** The average is fine, and one shard is on fire.
- **`hash % servers`.** The first new server moves nearly everything.

## Remember

- Queries, bigger machine, cache and replicas, move tables out, then shard.
- Partitioning is inside one database. Sharding is across several, and costs you joins and transactions.
- A good key spreads the load and keeps common queries on one shard.
- Map many fixed logical shards to servers, so that growing moves only a fair share.
