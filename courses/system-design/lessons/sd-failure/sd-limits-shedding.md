# Limit and shed load

A shop writes a script that checks Seatly for new shows. It has a bug and sends 2,000 requests a second. Real visitors now wait eight seconds for a page. A week later there is no script at all, only a very popular show and more honest visitors than the servers can handle. The first problem needs a rate limit and the second needs load shedding, and they are different tools.

## Two different questions

- **Rate limiting** asks: is this *client* sending more than its share? It is about fairness.
- **Load shedding** asks: is the *whole system* full? It is about survival.

A rate limit does not help when 100,000 well-behaved clients arrive together. Shedding does not help when one client takes a third of your capacity every day while you are not yet full.

## The token bucket

Picture a bucket for each client. It holds up to `capacity` tokens and gains `rate` tokens each second. A request takes one token. When the bucket is empty, the request is refused.

```python
class Bucket:
    def __init__(self, rate, capacity):
        self.rate, self.capacity = rate, capacity
        self.tokens, self.last = capacity, 0

    def allow(self, now):
        self.tokens = min(self.capacity, self.tokens + (now - self.last) * self.rate)
        self.last = now
        if self.tokens >= 1:
            self.tokens -= 1
            return True
        return False

bucket = Bucket(rate=1, capacity=3)
print([bucket.allow(now=0) for _ in range(4)])   # [True, True, True, False]
print([bucket.allow(now=2) for _ in range(3)])   # [True, True, False]
```

`capacity` allows a short burst, which is normal: opening a page can send ten requests at once. `rate` sets the long-term average. No timer is needed, because each call works out what has arrived since the last one.

The simpler "100 requests per minute" counter that resets each minute has a gap. A client can send 100 at 11:59:59 and 100 more at 12:00:00.

Identify clients by API key or user id when you can. By IP address, everyone in one office or on one mobile network can look like a single client.

## Tell clients what to do

| Situation | Status | Also send |
|---|---|---|
| This client is over its limit | 429 Too Many Requests | `Retry-After: 3` |
| The whole service is overloaded | 503 Service Unavailable | `Retry-After` if you know |

A good client waits as asked. Without a hint, clients guess, and many guess "right now".

## With several servers, share the count

If each of four servers keeps its own buckets, a client gets four times its limit. Keep the buckets somewhere shared. Redis is the usual choice because it is fast and can run the read, the sum and the write as one step in a small script. Doing them as separate steps is the check-then-act race again.

Then ask: **what happens when Redis is down?**

- **Fail open:** let requests through. Stripe does this for its API limiter, so that a broken limiter does not become an outage.
- **Fail closed:** refuse them. This suits a limit that protects against attack, such as login attempts, where letting everything through allows unlimited password guesses. A middle way is a small, strict limit in each server's memory.

Choose for each limit, and write it down.

Stripe also described in 2017 how it introduces a limit: run it first without blocking, log what it *would* have refused, and look at who that is. This is called a **dark launch**. It prevents the bad morning when your limit blocks your biggest customer.

## Shed load before you fall over

An overloaded server does more than slow down. Requests queue, clients time out and retry, and the server spends its time on answers that nobody is waiting for any more. The useful work it completes (its **goodput**) drops towards zero.

Refusing the extra requests at once, before doing any work, keeps the rest fast. If you can serve 1,000 a second and 1,500 arrive, it is better to serve 1,000 well and refuse 500 quickly than to serve all 1,500 too late.

Which ones do you refuse? Decide the order in advance:

1. **Critical:** checkout, payment, showing a ticket at the door.
2. **Normal:** search, event pages.
3. **Low:** analytics, exports, recommendations.

Drop from the bottom. Someone who cannot load recommendations will hardly notice. Someone who cannot show a ticket at the door will.

A simple signal for "full" is the number of requests being handled right now. Set a maximum per server, a little below the point where response times start to climb in a load test.

For a planned rush, such as a huge show going on sale, a **waiting room** is kinder than errors: hold people in a line and let them in at a rate the system can serve.

## Common mistakes

- **One limit for everything.** A search costs far more than reading one event. Set limits per kind of request, or charge more tokens for expensive ones.
- **Answering 200 with an error message when limiting.** Clients cannot tell, so they do not slow down.
- **Checking the limit after the expensive work.** Refuse first, cheaply.
- **Never testing the limiter's failure.** You find out whether it fails open or closed during an outage.

## Remember

- Rate limits are for fairness per client, and shedding protects the whole system.
- A token bucket allows bursts and holds an average.
- 429 with `Retry-After` for one client, 503 for overload.
- Share the count between servers, and decide what happens when the shared store is down.
- Drop the least important work first, before doing it.
