import math
from datetime import timedelta

EARTH_MILES = 3958.8


def haversine(a, b):
    lat1, lng1, lat2, lng2 = map(math.radians, (*a, *b))
    h = (math.sin((lat2 - lat1) / 2) ** 2
         + math.cos(lat1) * math.cos(lat2) * math.sin((lng2 - lng1) / 2) ** 2)
    return 2 * EARTH_MILES * math.asin(math.sqrt(h))


def build(points, total_miles, total_seconds, departure, spacing):
    """Checkpoints every `spacing` miles, always including the start and end."""
    lengths = [haversine(a, b) for a, b in zip(points, points[1:])]
    scale = total_miles / (sum(lengths) or 1)  # match the routing API's road distance

    def checkpoint(point, mile):
        share = mile / total_miles if total_miles else 0
        return {"lat": point[0], "lng": point[1], "mile": round(mile, 1),
                "eta": departure + timedelta(seconds=total_seconds * share)}

    result = [checkpoint(points[0], 0)]
    done, target = 0.0, spacing
    for a, b, length in zip(points, points[1:], lengths):
        length *= scale
        while target <= done + length and target < total_miles - 0.5:
            t = (target - done) / length
            point = (a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t)
            result.append(checkpoint(point, target))
            target += spacing
        done += length
    result.append(checkpoint(points[-1], total_miles))
    return result
