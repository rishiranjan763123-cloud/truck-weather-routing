# Weather-Aware Truck Routing

A React + Django app that helps a truck driver choose the safest route based on weather, load weight and travel time.

- **Live app:** `ADD_VERCEL_URL`
- **API:** `ADD_RENDER_URL`
- **Loom walkthrough:** `ADD_LOOM_LINK`

## Features

- Up to 3 truck route options between an origin and a destination
- Weather checkpoints every 10, 25 or 50 miles, forecast at the truck's estimated arrival time
- Risk level per checkpoint, including load-weight rules
- A recommended route with a short reason
- Map with routes, checkpoints, ETAs and route summaries
- Weather risk heatmap along the corridor with a 0–48 hour slider

## Tech stack

| Part | Tool |
| --- | --- |
| Frontend | React, Vite, MapLibre GL, OpenFreeMap tiles |
| Backend | Django, Django REST Framework |
| Routing and geocoding | TomTom (truck mode) |
| Weather | Open-Meteo hourly forecast |
| Hosting | Vercel (frontend), Render (backend) |

## Run locally

You need Python, Node.js (LTS) and a TomTom API key from [developer.tomtom.com](https://developer.tomtom.com).

**Backend**

```bash
cd backend
pip install -r requirements.txt
cp .env.example .env          # Windows: copy .env.example .env
# set TOMTOM_API_KEY in .env
python manage.py runserver
```

**Frontend** (second terminal)

```bash
cd frontend
npm install
cp .env.example .env          # Windows: copy .env.example .env
npm run dev
```

Open `http://localhost:5173`.

**Tests**

```bash
cd backend
python manage.py test trips
```

## Environment variables

| Variable | Where | Purpose |
| --- | --- | --- |
| `TOMTOM_API_KEY` | backend | Routing and geocoding |
| `DJANGO_SECRET_KEY` | backend | Required when `DEBUG=false` |
| `DEBUG` | backend | `true` locally, `false` in production |
| `ALLOWED_HOSTS` | backend | Backend host name, without `https://` |
| `CORS_ORIGINS` | backend | Frontend URL, without a trailing slash |
| `VITE_API_URL` | frontend | Backend URL, without a trailing slash |

## Deployment

**Render:** root directory `backend`, build `pip install -r requirements.txt`, start `gunicorn config.wsgi --timeout 90`.

**Vercel:** root directory `frontend`, framework Vite, set `VITE_API_URL`.

## API

- `GET /api/geocode?q=dallas`
- `POST /api/trips/plan`

```json
{
  "origin": "Dallas, TX",
  "destination": "Chicago, IL",
  "departure": "<ISO 8601 time, up to 15 days ahead>",
  "load_weight_lb": 30000,
  "spacing_miles": 25
}
```

## Risk rules

| Condition | Low | Moderate | High | Severe | No Travel |
| --- | --- | --- | --- | --- | --- |
| Wind (mph) | <25 | 25 to <35 | 35 to <45 | 45 to <55 | ≥55 |
| Rain (in/hr) | <0.10 | 0.10 to <0.25 | 0.25 to <0.50 | 0.50 to 1.00 | >1.00 |
| Snow (in/hr) | <0.5 | 0.5 to <1.0 | 1.0 to <2.0 | 2.0 to 3.0 | >3.0 |

- Wind 45 to <55 mph with a load over 30,000 lb is **No Travel**.
- Wind 35 to <45 mph with a load over 40,000 lb is **Severe**.
- A checkpoint takes the worst level of wind, rain and snow.

## Route recommendation

Routes are compared in this order; each step only breaks ties from the one before:

1. Fewest No Travel miles
2. Fewest Severe miles
3. Fewest High miles
4. Fewest miles without a forecast
5. Lowest average risk, weighted by miles
6. Shortest travel time

Each segment between checkpoints takes the worse level of its two ends. If every route has No Travel miles, the app recommends delaying departure.

## Project structure

```
backend/
  config/            Django settings and URLs
  trips/
    services/        geocoding, routing, checkpoints, weather,
                     risk, recommendation, heatmap, planner
    tests/           risk, checkpoint and recommendation tests
frontend/
  src/
    api/             backend requests
    components/      form, route cards, checkpoint list, slider, legend
    map/             map and its layers
    hooks/           trip planning state
```

## Performance choices

- All 49 forecast hours arrive with the trip, so moving the slider makes no API calls.
- Weather requests are batched and cached for 30 minutes.
- Route lines are simplified before being sent to the browser.

## Assumptions

- An empty truck weighs 35,000 lb. This is added to the load for routing only.
- Wind means sustained speed, not gusts.
- Each checkpoint uses the first forecast hour at or after its ETA.
- Times are shown in the viewer's browser timezone.
- Heatmap hour 0 is the departure time.

## Limitations

- The routing API may return fewer than 3 routes. The app then tries via-points, which can produce less natural routes.
- Truck height, width, length and hazardous cargo are not considered.
- Forecasts change, so this app is a planning aid. Drivers should check official road and weather alerts.