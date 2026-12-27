import ipaddress
from urllib.parse import urlsplit


def check_url(url: str, allowed_hosts: set[str], resolve) -> list[str]:
    """Return the public addresses to connect to, or raise ValueError."""
    # TODO: searching the raw text is easy to fool. Parse the URL and check each part.
    if not any(host in url for host in allowed_hosts):
        raise ValueError("host not allowed")
    # TODO: check every address before returning them
    return resolve(urlsplit(url).hostname)


if __name__ == "__main__":
    hosts = {"prices.supplier.example"}
    print(check_url("https://prices.supplier.example/list.csv", hosts, lambda h: ["10.0.0.5"]))  # should raise
