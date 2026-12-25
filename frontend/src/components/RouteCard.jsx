import { COLORS, formatDuration, formatTime } from "../utils/format.js";

export default function RouteCard({ route, selected, recommended, onSelect }) {
  const risks = Object.entries(route.risk_miles).filter(([, miles]) => miles > 0);
  return (
    <button className="route-card" aria-pressed={selected} onClick={onSelect}>
      <span className="row between">
        <strong>Route {route.id}</strong>
        {recommended && <span className="badge">Recommended</span>}
      </span>
      <span>{Math.round(route.distance_miles)} mi, {formatDuration(route.duration_seconds)}</span>
      <span className="muted">Arrives {formatTime(route.arrival)}</span>
      <span className="risk-bar" aria-hidden="true">
        {risks.map(([name, miles]) => <i key={name} style={{ flex: miles, background: COLORS[name] }} />)}
      </span>
      <span className="muted">{risks.map(([name, miles]) => `${name} ${Math.round(miles)} mi`).join(", ")}</span>
    </button>
  );
}
