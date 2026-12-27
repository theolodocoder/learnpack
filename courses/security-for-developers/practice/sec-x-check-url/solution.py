import ipaddress
from urllib.parse import urlsplit


def is_public(text: str) -> bool:
    address = ipaddress.ip_address(text)
    return (getattr(address, "ipv4_mapped", None) or address).is_global


def check_url(url: str, allowed_hosts: set[str], resolve) -> list[str]:
    """Return the public addresses to connect to, or raise ValueError."""
    parts = urlsplit(url)
    if parts.scheme != "https":
        raise ValueError("only https is allowed")
    if parts.username is not None or parts.password is not None:
        raise ValueError("no username or password in the URL")
    if parts.port not in (None, 443):  # a port that isn't a number raises ValueError itself
        raise ValueError("port not allowed")
    if parts.hostname not in allowed_hosts:
        raise ValueError("host not allowed")
    addresses = resolve(parts.hostname)
    if not addresses or not all(is_public(a) for a in addresses):
        raise ValueError("host does not resolve to public addresses only")
    return addresses
