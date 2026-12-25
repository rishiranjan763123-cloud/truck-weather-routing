
import requests
from django.conf import settings
from django.utils import timezone

from .errors import TripError

URL = "https://api.tomtom.com/routing/1/calculateRoute/{}/json"
TRUCK_EMPTY_LB = 35_000  # assumed tractor + trailer weight
METERS_PER_MILE = 1609.344


def _request(origin, destination, departure, load_lb, via=None, alternatives=0):
    stops = [(origin["lat"], origin["lng"])]
    if via:
        stops.append(via)
    stops.append((destination["lat"], destination["lng"]))
    params = {
        "key": settings.TOMTOM_API_KEY,
        "travelMode": "truck",
        "vehicleCommercial": "true",
        "vehicleWeight": round((load_lb + TRUCK_EMPTY_LB) * 0.453592),
    }
    # TomTom rejects a departure time in the past.
    if departure > timezone.now():
        params["departAt"] = departure.isoformat(timespec="seconds")
    if not via:  # alternatives are not requested together with waypoints
        params["maxAlternatives"] = alternatives
    path = ":".join(f"{lat:.5f},{lng:.5f}" for lat, lng in stops)
    response = requests.get(URL.format(path), params=params, timeout=20)
    response.raise_for_status()
    return [_parse(route) for route in response.json().get("routes", [])]


def _parse(route):
    points = [(p["latitude"], p["longitude"]) for leg in route["legs"] for p in leg["points"]]
    summary = route["summary"]
    return {"points": points, "miles": summary["lengthInMeters"] / METERS_PER_MILE,
            "seconds": summary["travelTimeInSeconds"]}


def _via_points(a, b):
    """Points on either side of the trip's midpoint, used to force different roads."""
    mid_lat, mid_lng = (a["lat"] + b["lat"]) / 2, (a["lng"] + b["lng"]) / 2
    d_lat, d_lng = b["lat"] - a["lat"], b["lng"] - a["lng"]
    for factor in (0.15, -0.15, 0.3, -0.3):
        yield mid_lat - d_lng * factor, mid_lng + d_lat * factor


def get_routes(origin, destination, departure, load_lb, count=3):
    args = (origin, destination, departure, load_lb)
    routes = _request(*args, alternatives=count - 1)
    if not routes:
        raise TripError("No truck route found between these places.")
    for via in _via_points(origin, destination):
        if len(routes) >= count:
            break
        try:
            extra = _request(*args, via=via)
        except requests.HTTPError:
            continue
        # Skip duplicates and unreasonable detours.
        if extra and extra[0]["miles"] <= routes[0]["miles"] * 1.6:
            if all(abs(extra[0]["miles"] - r["miles"]) > 2 for r in routes):
                routes.append(extra[0])
    return routes[:count]
