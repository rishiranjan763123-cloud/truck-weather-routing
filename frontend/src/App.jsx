import { useState } from "react";
import CheckpointDetails from "./components/CheckpointDetails.jsx";
import ForecastSlider from "./components/ForecastSlider.jsx";
import RiskLegend from "./components/RiskLegend.jsx";
import RouteList from "./components/RouteList.jsx";
import TripForm from "./components/TripForm.jsx";
import useTripPlan from "./hooks/useTripPlan.js";
import CheckpointLayer from "./map/CheckpointLayer.jsx";
import HeatmapLayer from "./map/HeatmapLayer.jsx";
import MapView from "./map/MapView.jsx";
import RouteLayer from "./map/RouteLayer.jsx";

export default function App() {
  const { data, error, loading, plan } = useTripPlan();
  const [selection, setSelection] = useState({});
  const [hour, setHour] = useState(0);

  const routeId = selection.routeId ?? data?.recommended_route_id ?? data?.routes[0].id;
  const route = data?.routes.find((r) => r.id === routeId);
  const checkpoint = route?.checkpoints[selection.index];

  const submit = (values) => {
    setSelection({});
    setHour(0);
    plan(values);
  };

  return (
    <main className="layout">
      <aside className="panel">
        <header>
          <h1>Truck weather routing</h1>
        </header>
        <TripForm onSubmit={submit} loading={loading} />
        {error && <p className="notice error" role="alert">{error}</p>}
        {data && (
          <>
            <RouteList data={data} selectedId={routeId} onSelect={(id) => setSelection({ routeId: id })} />
            <CheckpointDetails
              route={route}
              selected={selection.index}
              onSelect={(index) => setSelection({ routeId, index })}
            />
          </>
        )}
      </aside>
      <section className="stage">
        <MapView bounds={route?.geometry} focus={checkpoint}>
          {data && (
            <>
              <HeatmapLayer heatmap={data.heatmap} hour={hour} />
              <RouteLayer routes={data.routes} selectedId={routeId} />
              <CheckpointLayer
                routes={data.routes}
                selectedId={routeId}
                onSelect={(id, index) => setSelection({ routeId: id, index })}
              />
            </>
          )}
        </MapView>
        <RiskLegend />
        {data && <ForecastSlider hour={hour} onChange={setHour} departure={route.checkpoints[0].eta} />}
      </section>
    </main>
  );
}
