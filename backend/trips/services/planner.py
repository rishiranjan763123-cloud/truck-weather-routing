from . import checkpoints, geocoding, heatmap, recommendation, risk, routing, weather


def _thin(points, limit=1500):
    """Fewer vertices for the map; checkpoints still use the full line."""
    step = max(1, -(-len(points) // limit))
    thinned = points[::step]
    if thinned[-1] != points[-1]:
        thinned.append(points[-1])
    return thinned


def plan_trip(origin, destination, departure, load_weight_lb, spacing_miles):
    start, end = geocoding.locate(origin), geocoding.locate(destination)
    raw = routing.get_routes(start, end, departure, load_weight_lb)

    routes = [{
        "id": index + 1,
        "distance_miles": round(r["miles"], 1),
        "duration_seconds": r["seconds"],
        "geometry": _thin(r["points"]),
        "checkpoints": checkpoints.build(
            r["points"], r["miles"], r["seconds"], departure, spacing_miles),
    } for index, r in enumerate(raw)]

    # Sampled independently of the chosen spacing, so the corridor has no gaps.
    corridor = heatmap.corridor([{"checkpoints": checkpoints.build(
        r["points"], r["miles"], r["seconds"], departure, 15)} for r in raw])
    samples = [(c["lat"], c["lng"]) for r in routes for c in r["checkpoints"]]
    forecasts = weather.fetch(samples + corridor)

    for route in routes:
        for c in route["checkpoints"]:
            conditions = weather.at(forecasts, (c["lat"], c["lng"]), c["eta"])
            c["weather"] = conditions
            c["level"] = risk.classify(conditions, load_weight_lb)
            c["risk"] = risk.label(c["level"])
        route["arrival"] = route["checkpoints"][-1]["eta"]
        route.update(recommendation.summarize(route["checkpoints"]))

    best, reason = recommendation.recommend(routes)
    warnings = [] if len(routes) == 3 else [f"Only {len(routes)} distinct route(s) found."]
    return {
        "origin": start,
        "destination": end,
        "routes": routes,
        "recommended_route_id": best,
        "reason": reason,
        "warnings": warnings,
        "heatmap": heatmap.build(corridor, forecasts, departure, load_weight_lb),
    }
