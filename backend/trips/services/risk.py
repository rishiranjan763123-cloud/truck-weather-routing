LOW, MODERATE, HIGH, SEVERE, NO_TRAVEL = range(5)
LABELS = ["Low", "Moderate", "High", "Severe", "No Travel"]


def wind_risk(mph, load_lb):
    if mph >= 55:
        return NO_TRAVEL
    if mph >= 45:
        return NO_TRAVEL if load_lb > 30_000 else SEVERE
    if mph >= 35:
        return SEVERE if load_lb > 40_000 else HIGH
    return MODERATE if mph >= 25 else LOW


def _precip_risk(value, moderate, high, severe, no_travel_above):
    if value > no_travel_above:
        return NO_TRAVEL
    if value >= severe:
        return SEVERE
    if value >= high:
        return HIGH
    return MODERATE if value >= moderate else LOW


def classify(conditions, load_lb):
    """Worst level across wind, rain and snow. None means unknown."""
    if conditions is None:
        return None
    return max(
        wind_risk(conditions["wind_mph"], load_lb),
        _precip_risk(conditions["rain_in"], 0.10, 0.25, 0.50, 1.00),
        _precip_risk(conditions["snow_in"], 0.5, 1.0, 2.0, 3.0),
    )


def label(level):
    return "Unknown" if level is None else LABELS[level]
