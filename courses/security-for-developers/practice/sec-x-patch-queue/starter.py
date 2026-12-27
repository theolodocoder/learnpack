from datetime import date, timedelta


def patch_queue(findings: list[dict], today: date) -> list[str]:
    """Return one line per finding, earliest due date first, no deadline last."""
    # TODO: work out each due date, sort by it, then write the lines
    return [f"{f['id']} due {f['days']}d" for f in findings]


if __name__ == "__main__":
    findings = [{"id": "VPN-3", "found": date(2026, 12, 20), "days": 3}]
    print(patch_queue(findings, date(2026, 12, 27)))  # want ['VPN-3 overdue 4d']
