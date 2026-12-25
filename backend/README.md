# Backend: Weather-Aware Truck Routing

## Run
    python -m venv .venv && source .venv/bin/activate
    pip install -r requirements.txt
    cp .env.example .env    # add your TOMTOM_API_KEY
    python manage.py runserver
    python manage.py test trips

## Deploy (Render)
Build: `pip install -r requirements.txt`
Start: `gunicorn config.wsgi --timeout 90`
Set the variables from `.env.example`, with `DEBUG=false`.

## API
- `GET /api/geocode?q=dallas`
- `POST /api/trips/plan` with `origin`, `destination`, `departure` (ISO 8601),
  `load_weight_lb`, `spacing_miles` (10, 25 or 50)

## Assumptions
- Empty truck weighs 35,000 lb (used for routing only; risk uses load weight).
- Wind is sustained speed, not gusts.
- Shared boundaries go to the higher level (0.25 in/hr rain is High).
- Forecast hour is the first full hour at or after the ETA.
- Heatmap hour 0 is the departure time.
