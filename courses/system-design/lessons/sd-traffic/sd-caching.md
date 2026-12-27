# Add a cache, and survive losing it

A famous singer announces a show on Seatly, and 50,000 people open the same event page. Each view runs the same six queries and gets the same answer. A cache would answer nearly all of them from memory. Two months later that cache restarts at peak time, all the traffic falls on a database that no longer has the capacity for it, and Seatly is down for an hour. This lesson covers both halves of that story.

## First ask whether you need one

A **cache** keeps a copy of an answer so that you can skip the work next time. It also adds a second copy that can be wrong.

Try the cheaper fix first. By the numbers in "Do the maths that changes the decision", fetching a row by primary key costs about the same from Postgres as from Redis, because the network trip dominates. If a query is slow because an index is missing, add the index.

Cache when the answer is **expensive** (many joins, large sums), or when it is **asked so often** that the volume itself is the problem, and when it can be a little out of date.

| Data | Cache it? |
|---|---|
| Event title, description, poster | Yes, for minutes |
| Search results | Yes, for a short time |
| "About 40 seats left" on the event page | Yes, for a few seconds |
| Whether seat A1 is free, at checkout | No. Ask the database |
| A user's payment status | No |

The rule for the last two: never make a decision about money or stock from a cached value.

## Where to put it

The cheapest place to start is the app's own memory. There is no new server and no network trip. Each server has its own copy, so they can disagree for a while. When that matters, or when the data is too big, use a shared cache such as Redis.

> **Note:** Teams differ on whether to add a cache or read replicas (extra copies of the database) first. This course puts the cache first because one in memory is the cheapest thing to try.

## Cache-aside

The usual pattern is **cache-aside**. The app looks in the cache. On a miss, it reads the database and saves the answer with an expiry time, called the **TTL** (time to live).

```python
import time

cache = {}   # key -> (value, expires_at)
TTL = 60

def load_from_db(event_id):
    print("database read")
    return {"id": event_id, "title": "Jazz night"}

def get_event(event_id):
    if event_id in cache and time.monotonic() < cache[event_id][1]:
        return cache[event_id][0]
    event = load_from_db(event_id)
    cache[event_id] = (event, time.monotonic() + TTL)
    return event

get_event(42)   # database read
get_event(42)   # (prints nothing: it came from the cache)
```

**On a write, update the database, then delete the key.** The next read loads the new value. Deleting is safer than writing the new value into the cache, because two writes at once can reach the cache in the wrong order and leave the older value there.

Deleting can still go wrong. The app may crash between the two steps, or a slow reader may put back a value it read before the change. The TTL limits the damage: a wrong answer lasts at most that long. So give every entry a TTL, even when you also delete on write.

To choose a TTL, ask how long this may be wrong before somebody is harmed. For a description, ten minutes. For "seats left", five seconds.

## Stampedes

When a popular key expires, every request misses at the same moment, and all of them run the same expensive query. This is a **cache stampede**.

```text
key expires
  request 1 --> miss --> database
  request 2 --> miss --> database
  ...
  request 900 -> miss --> database
```

Let one request refill the key while the others wait for its answer, or serve them the old value meanwhile. Within one server this is a lock per key. Across servers it is a short lock in Redis. OpenAI describes using such a lock in its 2026 Postgres post, and Discord wrote in 2023 about merging identical reads in the same way in front of its message database.

Also add a little randomness to TTLs, such as 60 seconds plus or minus 10%, so that keys saved together do not all expire together.

## When the cache is gone

If the cache answers 95% of reads, the database sees 5% of them. When the cache fails, it suddenly sees 20 times as much. AWS warns about this in its guide to caching: a service can slowly come to depend on its cache until it cannot run without it.

Decide in advance what happens then:

- **Limit** how many requests may go to the database at once. The rest get an older copy or a quick "busy, try again".
- **Keep a small cache in app memory** in front of Redis, so that the hottest pages survive.
- **Test it.** Turn the cache off in a test environment under realistic load and see what happens.

Watch the **hit rate**, the share of reads answered from the cache. If it is 20%, most reads now pay for a cache lookup and a database query, and the cache may not be worth keeping.

## Common mistakes

- **Caching to hide a missing index.** The first reader after each expiry still waits.
- **No TTL.** One missed delete, and the wrong value stays for ever.
- **Caching per-user data under a shared key.** One user then sees another's bookings. Put the user id in the key.
- **Checking the cached seat count at checkout.** The cache may say 1 when the answer is 0.

## Remember

- Fix the query first. Cache what is expensive or very popular, and may be slightly old.
- Read: cache, then database, then save with a TTL. Write: database, then delete the key.
- Let one request refill a hot key.
- Know what happens when the cache is empty, and test it.
