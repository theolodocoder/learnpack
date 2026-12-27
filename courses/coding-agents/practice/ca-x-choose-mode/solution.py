def choose_mode(task):
    """Return "by_hand", "pair" or "delegate" for one task."""
    if task["learning"]:
        return "by_hand"
    if task["blast_radius"] == "high" or not task["can_verify"]:
        return "pair"
    return "delegate"
