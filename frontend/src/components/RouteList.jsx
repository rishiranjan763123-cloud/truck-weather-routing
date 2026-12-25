import RouteCard from "./RouteCard.jsx";

export default function RouteList({ data, selectedId, onSelect }) {
  return (
    <section>
      <p className={data.recommended_route_id ? "notice" : "notice error"}>{data.reason}</p>
      {data.warnings.map((warning) => <p key={warning} className="muted">{warning}</p>)}
      {data.routes.map((route) => (
        <RouteCard key={route.id} route={route} selected={route.id === selectedId}
          recommended={route.id === data.recommended_route_id} onSelect={() => onSelect(route.id)} />
      ))}
    </section>
  );
}
