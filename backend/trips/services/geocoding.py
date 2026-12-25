from urllib.parse import quote

import requests
from django.conf import settings

from .errors import TripError

URL = "https://api.tomtom.com/search/2/search/{}.json"


def search(query, limit=5):
    params = {"key": settings.TOMTOM_API_KEY, "limit": limit, "typeahead": "true"}
    response = requests.get(URL.format(quote(query, safe="")), params=params, timeout=10)
    response.raise_for_status()
    return [
        {"label": item["address"]["freeformAddress"],
         "lat": item["position"]["lat"], "lng": item["position"]["lon"]}
        for item in response.json().get("results", [])
    ]


def locate(query):
    results = search(query, limit=1)
    if not results:
        raise TripError(f"Could not find location: {query}")
    return results[0]
