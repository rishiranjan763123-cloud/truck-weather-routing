import { useMemo } from "react";
import { COLORS, LEVELS } from "../utils/format.js";
import useLayer, { collection, feature } from "./useLayer.js";

const LAYER = {
  type: "circle",
  paint: {
    "circle-color": ["get", "color"],
    "circle-radius": ["interpolate", ["exponential", 2], ["zoom"], 3, 7, 9, 448],
    "circle-blur": 1,
    "circle-opacity": 0.55,
  },
};

export default function HeatmapLayer({ heatmap, hour }) {
  // Build all 49 frames once so moving the slider only swaps data.
  const frames = useMemo(
    () => heatmap.frames.map((levels) =>
      collection(levels.map((level, i) => {
        const [lat, lng] = heatmap.points[i];
        return feature("Point", [lng, lat], { color: COLORS[LEVELS[level] ?? "Unknown"] });
      }))),
    [heatmap],
  );
  useLayer("heat", "slot-route", LAYER, frames[hour]);
  return null;
}
