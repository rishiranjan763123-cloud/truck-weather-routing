from datetime import timedelta

from . import risk, weather

HOURS = 48
MAX_POINTS = 300


def corridor(routes):
    """Unique sample points across all routes, thinned to keep the payload small."""
    cells = {}
    for route in routes:
        for c in route["checkpoints"]:
            cells.setdefault((round(c["lat"] * 4), round(c["lng"] * 4)), (c["lat"], c["lng"]))
    points = list(cells.values())
    step = -(-len(points) // MAX_POINTS) or 1
    return points[::step]


def build(points, forecasts, departure, load_lb):
    """frames[h][i] is the risk at points[i], h hours after departure."""
    frames = [
        [risk.classify(weather.at(forecasts, p, departure + timedelta(hours=h)), load_lb)
         for p in points]
        for h in range(HOURS + 1)
    ]
    return {"points": points, "frames": frames}
