from .risk import HIGH, LABELS, NO_TRAVEL, SEVERE, label


def summarize(checkpoints):
    """Miles per risk level; each segment takes the worse of its two ends."""
    miles = {name: 0.0 for name in [*LABELS, "Unknown"]}
    weighted = known = 0.0
    for a, b in zip(checkpoints, checkpoints[1:]):
        levels = [c["level"] for c in (a, b) if c["level"] is not None]
        level = max(levels, default=None)
        if len(levels) < 2 and level == 0:
            level = None  # half-unknown is never reported as Low
        length = b["mile"] - a["mile"]
        miles[label(level)] += length
        if level is not None:
            weighted += level * length
            known += length
    return {
        "risk_miles": {name: round(value, 1) for name, value in miles.items()},
        "average_risk": round(weighted / known, 3) if known else None,
    }


def _rank(route):
    miles, average = route["risk_miles"], route["average_risk"]
    return (miles[LABELS[NO_TRAVEL]], miles[LABELS[SEVERE]], miles[LABELS[HIGH]],
            miles["Unknown"], 9 if average is None else average, route["duration_seconds"])


def recommend(routes):
    ordered = sorted(routes, key=_rank)
    best = ordered[0]
    if best["risk_miles"]["No Travel"] > 0:
        return None, "Every route has No Travel conditions. Delay your departure."
    if best["average_risk"] is None:
        return None, "No forecast is available for this trip yet."
    names = ["No Travel miles", "Severe miles", "High miles", "unforecast miles",
             "average risk", "travel time"]
    reason = "Only route available."
    if len(ordered) > 1:
        reason = "Routes are equal; first option chosen."
        for name, first, second in zip(names, _rank(best), _rank(ordered[1])):
            if first != second:
                reason = f"Best on {name}."
                break
    return best["id"], reason
