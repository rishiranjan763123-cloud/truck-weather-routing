import { useContext, useEffect } from "react";
import { MapContext } from "./MapView.jsx";

/** Adds one GeoJSON source and layer, and keeps its data up to date. */
export default function useLayer(id, before, layer, data) {
  const map = useContext(MapContext);

  useEffect(() => {
    map.addSource(id, { type: "geojson", data: { type: "FeatureCollection", features: [] } });
    map.addLayer({ ...layer, id, source: id }, before);
    return () => {
      // The map may already be destroyed when the page unmounts.
      if (map.style && map.getLayer(id)) {
        map.removeLayer(id);
        map.removeSource(id);
      }
    };
  }, [map]);

  useEffect(() => {
    map.getSource(id).setData(data);
  }, [map, id, data]);

  return map;
}

export const collection = (features) => ({ type: "FeatureCollection", features });
export const feature = (type, coordinates, properties) => ({
  type: "Feature", geometry: { type, coordinates }, properties,
});
