import { useMemo } from "react";
import useLayer, { collection, feature } from "./useLayer.js";

const LAYER = {
  type: "line",
  layout: { "line-cap": "round", "line-join": "round", "line-sort-key": ["get", "order"] },
  paint: { "line-color": ["get", "color"], "line-width": ["get", "width"] },
};

export default function RouteLayer({ routes, selectedId }) {
  const data = useMemo(
    () => collection(routes.map((r) => {
      const on = r.id === selectedId;
      return feature("LineString", r.geometry.map(([lat, lng]) => [lng, lat]),
        { color: on ? "#0B4F5C" : "#8FA9AF", width: on ? 6 : 3, order: on ? 1 : 0 });
    })),
    [routes, selectedId],
  );
  useLayer("routes", "slot-point", LAYER, data);
  return null;
}
