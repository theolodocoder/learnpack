# Do the maths that changes the decision

Seatly's founders have signed a radio deal and expect a million requests a day. Someone proposes a cluster of ten database servers. Five minutes of arithmetic shows that one ordinary machine would be mostly idle, and saves months of work.

## Requests per second

Servers care about seconds, not days. A day has 86,400 seconds.

```python
daily_requests = 1_000_000
average = daily_requests / 86_400
print(round(average, 1))        # 11.6
```

A million a day sounds like a lot and is about 12 per second.

Traffic is not even, though. Tickets sell in the evening, and a popular show sells in minutes. So multiply by a **peak factor**: how many times busier the busiest moment is than the average.

```python
peak_factor = 10                # an assumption, written down
print(round(average * peak_factor))   # 116
```

The peak factor is a guess until you have real traffic, so label it as one. For a site with ticket launches, ask what one launch looks like: 20,000 people in the first five minutes, each making 6 requests, is 400 requests per second. When you know about a specific event like that, use it and not the average.

## Storage

Storage is rows per day, times bytes per row, times days kept.

```python
rows_per_day = 20_000           # bookings
bytes_per_row = 500             # a generous guess, with indexes
days = 365 * 5
print(rows_per_day * bytes_per_row * days / 1e9, "GB")   # 18.25 GB
```

Five years of bookings fits on a phone. Images are different: 1,000 posters a day at 2 MB each is 730 GB a year, which is one reason files go to blob storage (cheap storage for whole files) and not into the database.

## Six numbers worth knowing

These are **orders of magnitude**: right to within a few times, not exact. They come from the public napkin-math project (measured October to December 2026) unless marked.

| Operation | Roughly |
|---|---|
| Network round trip in one data centre zone | 0.25 ms |
| Network round trip, US to Singapore | 200 ms |
| Random read from an SSD | 0.2 ms |
| Fetch one value from Redis | 0.025 ms, plus a round trip |
| Fetch one row by primary key from Postgres | 0.04 ms, plus a round trip |
| Write-heavy Postgres on 4 virtual CPUs | 2,700 to 6,300 transactions per second |

The last row is from PostgresBench, published by ClickHouse in July 2026. They sell one of the products they tested, each transaction was several statements, and the servers ran without a standby copy. Treat it as "thousands", not as a promise.

Look at the Redis and Postgres rows together. Including the network trip, they are nearly the same. A cache helps when a query is **expensive**, not because databases are slow.

## Compare, then decide

An estimate is useful when you put it next to a limit.

Seatly's peak is about 116 requests per second. Suppose every request were a write transaction, which is far worse than reality. The benchmark's lowest figure was 2,700. You would use about 4% of one small server.

Leave room, because your queries will be heavier than a benchmark's. Planning to use at most half of a measured figure is a reasonable start.

```python
peak, measured, headroom = 116, 2_700, 0.5
print(peak <= measured * headroom)   # True: one machine is enough
```

The decision: one database, no cluster. Write the numbers and the assumption next to it, so that whoever reads it later can see when it stops being true.

## When to skip the sum

If the answer cannot change the design, do not work it out. For an internal tool with 200 users, one server is enough under any assumption. Hello Interview, an interview preparation site written by former interviewers, gives the same advice for interviews: skip the upfront estimate unless the number changes what you will build.

Before each calculation, ask what you would do differently if the answer were ten times larger. If the answer is "nothing", move on.

> **Try it:** An app has 300,000 daily users who each make 40 requests. Work out the average and a 5× peak. (You should get about 139 and 694 per second.)

## Common mistakes

- **Designing for the daily total.** A large daily number can hide a small rate. Convert to seconds first.
- **Forgetting the peak.** The average is only a starting point. Systems fail at the busiest minute.
- **Too much precision.** "Peak is 115.74 per second" suggests knowledge you do not have. Say "about 120, assuming a 10× peak".
- **Trusting one benchmark.** Someone else's hardware, data and queries produced it. When a decision is close, test your own queries.

## Remember

- Requests per day ÷ 86,400 is the average per second. Multiply by a stated peak factor.
- Storage is rows per day × bytes per row × days kept.
- A million requests a day is about 12 per second.
- Compare the estimate with a measured limit, leave headroom, and write the decision down.
- If the number cannot change the design, skip it.
