import logging

import requests
from rest_framework.decorators import api_view
from rest_framework.response import Response

from .serializers import TripSerializer
from .services import geocoding, planner
from .services.errors import TripError

log = logging.getLogger(__name__)


def _safely(action):
    try:
        return Response(action())
    except TripError as exc:
        return Response({"error": str(exc)}, status=422)
    except requests.RequestException as exc:
        # Drop the query string, which holds the API key.
        res = exc.response
        if res is not None:
            log.error("Upstream %s returned %s", res.url.split("?")[0], res.status_code)
        else:
            log.error("Upstream request failed: %s", type(exc).__name__)
        return Response({"error": "A map or weather service is unavailable."}, status=502)


@api_view(["GET"])
def geocode(request):
    query = request.query_params.get("q", "").strip()[:200]
    return _safely(lambda: {"results": geocoding.search(query) if len(query) >= 3 else []})


@api_view(["POST"])
def plan(request):
    serializer = TripSerializer(data=request.data)
    serializer.is_valid(raise_exception=True)
    return _safely(lambda: planner.plan_trip(**serializer.validated_data))
