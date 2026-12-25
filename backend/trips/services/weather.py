import math
import os

import requests
from django.core.cache import cache

URL = os.getenv("WEATHER_URL", "https://api.open-meteo.com/v1/forecast")
BATCH = 100


def _key(point):
    return round(point[0], 1), round(point[1], 1)


def fetch(points):
    """Return {cache key: {unix hour: conditions}} for the given (lat, lng) points."""
    forecasts, missing = {}, []
    for key in {_key(p) for p in points}:
        cached = cache.get(f"wx:{key[0]}:{key[1]}")
        if cached is None:
            missing.append(key)
        else:
            forecasts[key] = cached

    for start in range(0, len(missing), BATCH):
        batch = missing[start:start + BATCH]
        response = requests.get(URL, params={
            "latitude": ",".join(str(p[0]) for p in batch),
            "longitude": ",".join(str(p[1]) for p in batch),
            "hourly": "wind_speed_10m,rain,showers,snowfall",
            "wind_speed_unit": "mph",
            "precipitation_unit": "inch",
            "timeformat": "unixtime",
            "forecast_days": 16,
        }, timeout=20)
        response.raise_for_status()
        data = response.json()
        for key, item in zip(batch, data if isinstance(data, list) else [data]):
            forecasts[key] = _parse(item["hourly"])
            cache.set(f"wx:{key[0]}:{key[1]}", forecasts[key], 1800)
    return forecasts


def _parse(hourly):
    rows = zip(hourly["time"], hourly["wind_speed_10m"], hourly["rain"],
               hourly["showers"], hourly["snowfall"])
    return {
        time: {"wind_mph": wind, "rain_in": round(rain + showers, 3), "snow_in": snow}
        for time, wind, rain, showers, snow in rows
        if None not in (wind, rain, showers, snow)
    }


def at(forecasts, point, when):
    """Conditions for the hour ending at or after `when`; None if not forecast."""
    hour = math.ceil(when.timestamp() / 3600) * 3600
    return forecasts.get(_key(point), {}).get(hour)
