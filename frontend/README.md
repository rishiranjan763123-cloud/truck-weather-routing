# Frontend: Weather-Aware Truck Routing

    npm install
    cp .env.example .env
    npm run dev

Start the backend first. On Vercel, set `VITE_API_URL` to the backend URL and add
the Vercel URL to the backend's `CORS_ORIGINS`.

Map tiles: OpenFreeMap. The heatmap uses blurred circles colored by risk level,
so overlapping samples do not add up to a falsely higher risk.
