# Check a URL before your server fetches it

Traders paste a link and Kasuwa imports the price list behind it. Write the check that runs before the request.

```python
def check_url(url: str, allowed_hosts: set[str], resolve) -> list[str]: ...
```

`resolve(hostname)` returns a list of address strings. It stands in for DNS, the system that turns names into addresses, so nothing here touches a network.

Return the addresses `resolve` gave, in the same order. Raise `ValueError` if any rule is broken:

1. The scheme is `https`.
2. There is no username or password in the URL (nothing before an `@`).
3. The port is missing or `443`.
4. The parsed hostname is exactly one of `allowed_hosts` (all lower case). `urlsplit(url).hostname` is already lower case.
5. `resolve` returns at least one address.
6. **Every** address is public: `ipaddress.ip_address(text).is_global` is `True`. If an IPv6 address wraps an IPv4 one, its `.ipv4_mapped` isn't `None`; test that inner address instead.

## Example

```python
hosts = {"prices.supplier.example"}
check_url("https://prices.supplier.example/list.csv", hosts, lambda h: ["93.184.215.14"])  # ['93.184.215.14']
check_url("https://prices.supplier.example/list.csv", hosts, lambda h: ["10.0.0.5"])       # raises ValueError
check_url("https://prices.supplier.example@evil.example/", hosts, lambda h: ["93.184.215.14"])  # raises ValueError
```
