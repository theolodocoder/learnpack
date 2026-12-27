from datetime import date, timedelta


def patch_queue(findings: list[dict], today: date) -> list[str]:
    """Return one line per finding, earliest due date first, no deadline last."""
    def due(finding):
        days = finding["days"]
        return date.max if days is None else finding["found"] + timedelta(days=days)

    lines = []
    for finding in sorted(findings, key=due):  # sorted keeps the order of ties
        left = (due(finding) - today).days
        if finding["days"] is None:
            lines.append(f"{finding['id']} next upgrade")
        elif left < 0:
            lines.append(f"{finding['id']} overdue {-left}d")
        else:
            lines.append(f"{finding['id']} due {left}d")
    return lines
