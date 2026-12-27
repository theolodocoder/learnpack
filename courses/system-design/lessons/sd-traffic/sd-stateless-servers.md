# Add app servers without breaking logins or the database

Seatly's one server is at 90% CPU every Friday evening, so the team adds a second. Within an hour, users complain that they are logged out at random. That night, during a sale, the database starts refusing connections. Both problems come from adding a copy of an app that was written to be the only one.

## Any server must be able to answer any request

With several servers, a **load balancer** sits in front and gives each request to one of them.

```text
                     +---------+
                 +-> | app 1   | --+
+----------+     |   +---------+   |    +----------+
| load     | ----+                 +--> | Postgres |
| balancer |     |   +---------+   |    +----------+
+----------+     +-> | app 2   | --+
                     +---------+
```

If app 1 keeps your login session in its own memory, app 2 does not know you. You are logged in or out depending on which server gets the request.

The fix is to keep nothing on the server that the next request needs. This is called being **stateless**. State still exists. It lives somewhere all servers can reach.

| Kept on the server | Move it to |
|---|---|
| login sessions in memory | the database, Redis, or a signed cookie |
| uploaded posters on local disk | blob storage |
| a scheduled task inside the app | one job in a shared queue |
| counters and locks in memory | the database or Redis |

A cache in memory is allowed, as long as losing it only makes things slower.

Some load balancers offer **sticky sessions**, which send each user to the same server every time. That hides the problem until that server restarts, and then its users are all logged out. Every deployment restarts servers.

## Health checks

The load balancer calls an address such as `GET /health` on each server every few seconds, and stops sending traffic to servers that fail.

What should `/health` test? It is tempting to include the database. But all servers share one database. If it is slow for ten seconds, every server fails its check at the same moment and the load balancer removes them all. A short slowdown becomes a full outage.

So let the check that removes a server test only that server: the process is running and can answer. Report on the database separately, in your monitoring.

Load balancers can also protect you here. Amazon's guide to health checks describes **failing open**: when every server looks unhealthy, send traffic to all of them anyway, because the check is probably wrong. AWS's Application Load Balancer does this. The same guide warns not to depend on it without testing it.

## Every server opens database connections

Opening a connection takes time, so each server keeps a **pool**: a set of open connections that requests borrow and return.

Postgres accepts a fixed number of connections, typically 100 by default, and each one uses memory. Now count:

```python
servers, pool_size, max_connections, reserved = 4, 20, 100, 10
print(servers * pool_size, "of", max_connections - reserved)   # 80 of 90

servers = 8
print(servers * pool_size, "of", max_connections - reserved)   # 160 of 90
```

Doubling the app servers doubled the connections, and the database refused the extra ones. Keep some in reserve for migrations, backups, and the person who has to log in and find out what is wrong.

Raising the limit is rarely the first answer, because a database with hundreds of busy connections spends its time switching between them. Try these first:

1. Make each pool smaller.
2. Put a shared pooler such as **PgBouncer** between the apps and Postgres. Many app connections then share a few database connections.

OpenAI's 2026 post on scaling Postgres reports that a pooler cut their average connection time from 50 ms to 5 ms.

## How many connections do you need?

Fewer than most people think. While a query runs, it holds one connection. If queries take 20 ms, one connection finishes 50 per second, so ten finish at most 500 per second.

```python
connections, query_ms = 10, 20
print(connections * 1000 / query_ms)   # 500.0 queries per second at most
```

This is **Little's Law**: the number in use equals the rate multiplied by the time each one takes. Turn it round to size a pool: 300 queries per second at 20 ms keeps 300 × 0.02 = 6 connections busy on average. Double that for busy moments and 12 is plenty.

It also shows why slow queries hurt so much. If a missing index turns 20 ms into 200 ms, the same ten connections manage only 50 queries per second. Everyone else waits for a free connection, and the whole app looks down. More servers do not help with that. The index does.

## Common mistakes

- **Saving uploads to the server's disk.** They are missing on the other servers and gone after the next deployment.
- **Checking the shared database in the health check.** One slow moment removes every server.
- **Adding app servers when the database is the bottleneck.** That sends more work to the part that is already full.
- **Using a big pool "to be safe".** Pools multiply by the number of servers. Count the total.

## Remember

- Keep sessions, files and schedules outside the app process.
- A health check that removes a server should test only that server.
- Total connections = servers × pool size, and it must fit under the database's limit with some to spare.
- Connections × 1000 ÷ query time in ms = the most queries per second.
