# SSRF: when your server fetches a URL

Kasuwa gets a handy feature: paste your supplier's link and the app imports the price list. A visitor pastes `http://169.254.169.254/` instead. That address means nothing on their laptop. On Kasuwa's cloud server it answers with the server's own access keys, and the app helpfully shows them as "your price list".

## Your server can go where the visitor can't

A visitor outside can reach only your public site. Your server sits inside, and can also reach the database, admin pages and other services that trust anything on the internal network.

```
visitor --x--> [admin page 10.0.0.5]        blocked by the firewall

visitor -----> [Kasuwa app] -----> [admin page 10.0.0.5]      allowed
   "please fetch http://10.0.0.5/"
```

Making a server send requests for you is called **server-side request forgery**, or SSRF. In OWASP's Top 10:2025 it's part of the first category, broken access control.

Any feature that fetches an address a user can influence has this problem: link previews, webhooks (your server calling a customer's URL when something happens), "import from URL", avatars by link, and PDF export, where the page being printed may contain images from any address.

The address `169.254.169.254` is special because most large cloud providers use it for **metadata**: facts about the server, which can include temporary keys. Cloud providers offer safer settings for it, such as IMDSv2 on AWS. Turn those on.

## Checking the text isn't enough

A URL has more parts than people expect, and simple text checks fall for them:

```python
from urllib.parse import urlsplit

tricks = [
    "https://prices.supplier.example@evil.example/",
    "https://prices.supplier.example.evil.example/",
    "https://evil.example/?next=prices.supplier.example",
]
for url in tricks:
    print("prices.supplier.example" in url, urlsplit(url).hostname)
# True evil.example
# True prices.supplier.example.evil.example
# True evil.example
```

All three contain the good name and all three go elsewhere. In the first, everything before `@` is a username. So parse the URL and compare the **hostname**, exactly.

Blocking bad addresses by text fails as well. `127.0.0.1` can also be written as `localhost`, `[::1]` or, in many programs, `2130706433`. And anyone can register a normal-looking name that points to a private address.

## The check, in order

**1. Allow a list of hosts, if you can.** Kasuwa works with a handful of suppliers, so it lists them. This is by far the strongest control.

**2. Allow one scheme and port.** Usually `https` on 443. This removes `file://`, `ftp://` and odd internal ports.

**3. Look up the name and check every address.** DNS turns a name into one or more addresses. Even a name on your list could be pointed somewhere new. Python can tell public addresses from private ones:

```python
import ipaddress

for text in ["93.184.215.14", "10.0.0.5", "127.0.0.1", "169.254.169.254", "::1"]:
    print(text, ipaddress.ip_address(text).is_global)
# 93.184.215.14 True
# 10.0.0.5 False
# 127.0.0.1 False
# 169.254.169.254 False
# ::1 False
```

An IPv6 address can wrap an IPv4 one, so unwrap it before you test:

```python
address = ipaddress.ip_address("::ffff:10.0.0.5")
print(address.ipv4_mapped, address.ipv4_mapped.is_global)  # 10.0.0.5 False
```

If a name has five addresses and one is private, refuse the whole thing. You don't know which one the client will pick.

**4. Connect to the address you checked.** Many programs check the name and then hand the URL to an HTTP client, which looks the name up again. An attacker who runs the DNS can answer with a public address the first time and a private one the second. This is called **DNS rebinding**. Give the checked address to the client, while still using the original name for the certificate check.

**5. Handle redirects.** A good host can answer "go to `http://10.0.0.5/` instead", and most clients follow without asking. Turn redirects off, or run the full check again on each new address.

> **Note:** steps 4 and 5 are easy to get wrong by hand. For features that must accept any public URL, teams often send these requests through a separate **egress proxy**, a small service whose only job is to make outside requests and refuse private addresses.

## A second layer at the network

Ask what the app server needs to reach. Usually it's the database, a few APIs, and nothing else. Block other outbound traffic with firewall or cloud network rules. Then a gap in your code leads to a failed connection and an alert.

Also limit what comes back. Set a timeout and a maximum size, and don't show raw responses or detailed errors. "Connection refused" and "timed out" are enough for an attacker to map your internal network.

## When the host list isn't possible

Webhooks are the usual case, since every customer has a different address. Do steps 2 to 5 for each request, not only when the customer saves the URL. DNS can change the next day.

## Common mistakes

- **Checking once, fetching later.** A webhook saved in January and called in June needs its check in June.
- **Forgetting the redirect.** The first URL passes and the second is never looked at.
- **Assuming only "fetch" features count.** Image tools, PDF makers and document converters load addresses found inside files.

## Remember

- If a user influences an address your server fetches, you have an SSRF risk.
- Prefer a list of allowed hosts. Parse the URL and compare the hostname exactly.
- Check every resolved address, connect to the one you checked, and don't follow redirects blindly.
- Limit outbound traffic at the network as a second layer.
