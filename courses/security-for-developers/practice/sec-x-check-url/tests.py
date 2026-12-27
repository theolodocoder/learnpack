from solution import check_url

HOST = "prices.supplier.example"
PUBLIC = ["93.184.215.14", "2606:4700:4700::1111"]


def check(url, addresses=PUBLIC):
    return check_url(url, {HOST}, lambda hostname: list(addresses))


def rejects(url, addresses=PUBLIC):
    try:
        got = check(url, addresses)
    except ValueError:
        return
    except Exception as e:
        raise AssertionError(f"{url} with {addresses} should raise ValueError, but it raised {type(e).__name__}")
    raise AssertionError(f"{url} with {addresses} should raise ValueError, got {got}")


def test_a_good_url_returns_every_address():
    for url in (f"https://{HOST}/list.csv", f"https://{HOST}:443/", "https://PRICES.Supplier.example/"):
        got = check(url)
        assert got == PUBLIC, f"{url} is fine, want {PUBLIC}, got {got}"


def test_other_schemes_and_ports_are_rejected():
    for url in (f"http://{HOST}/", f"ftp://{HOST}/", f"https://{HOST}:8080/"):
        rejects(url)


def test_lookalike_hosts_are_rejected():
    for url in (f"https://{HOST}@evil.example/", f"https://{HOST}.evil.example/", f"https://evil.example/?x={HOST}", f"https://not{HOST}/"):
        rejects(url)


def test_a_username_in_the_url_is_rejected():
    rejects(f"https://user@{HOST}/")
    rejects(f"https://user:pass@{HOST}/")


def test_private_and_metadata_addresses_are_rejected():
    for address in ("127.0.0.1", "10.0.0.5", "192.168.1.1", "169.254.169.254", "::1", "fd00::1", "::ffff:10.0.0.5"):
        rejects(f"https://{HOST}/", [address])


def test_one_bad_address_fails_the_whole_url():
    rejects(f"https://{HOST}/", ["93.184.215.14", "10.0.0.5"])
    rejects(f"https://{HOST}/", [])
