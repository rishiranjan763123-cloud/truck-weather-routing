import { useEffect, useMemo, useRef } from "react";
import { COLORS } from "../utils/format.js";
import useLayer, { collection, feature } from "./useLayer.js";

const LAYER = {
  type: "circle",
  layout: { "circle-sort-key": ["get", "order"] },
  paint: {
    "circle-color": ["get", "color"],
    "circle-radius": ["get", "radius"],
    "circle-stroke-color": "#FFFFFF",
    "circle-stroke-width": 1.5,
  },
};

export default function CheckpointLayer({ routes, selectedId, onSelect }) {
  const data = useMemo(
    () => collection(routes.flatMap((r) => r.checkpoints.map((c, index) => {
      const on = r.id === selectedId;
      return feature("Point", [c.lng, c.lat],
        { color: COLORS[c.risk], radius: on ? 7 : 4, order: on ? 1 : 0, routeId: r.id, index });
    }))),
    [routes, selectedId],
  );
  const map = useLayer("checkpoints", undefined, LAYER, data);
  const handler = useRef(onSelect);
  handler.current = onSelect;

  useEffect(() => {
    const click = (e) => {
      const { routeId, index } = e.features[0].properties;
      handler.current(routeId, index);
    };
    const enter = () => (map.getCanvas().style.cursor = "pointer");
    const leave = () => (map.getCanvas().style.cursor = "");
    map.on("click", "checkpoints", click);
    map.on("mouseenter", "checkpoints", enter);
    map.on("mouseleave", "checkpoints", leave);
    return () => {
      map.off("click", "checkpoints", click);
      map.off("mouseenter", "checkpoints", enter);
      map.off("mouseleave", "checkpoints", leave);
    };
  }, [map]);
  return null;
}
