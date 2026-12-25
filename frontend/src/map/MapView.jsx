import maplibregl from "maplibre-gl";
import { createContext, useEffect, useRef, useState } from "react";

export const MapContext = createContext(null);

export default function MapView({ bounds, focus, children }) {
  const container = useRef(null);
  const [map, setMap] = useState(null);

  useEffect(() => {
    const instance = new maplibregl.Map({
      container: container.current,
      style: "https://tiles.openfreemap.org/styles/positron",
      center: [-97, 39],
      zoom: 3.5,
    });
    instance.addControl(new maplibregl.NavigationControl(), "top-right");
    instance.on("load", () => {
      // Empty layers fix the drawing order: heatmap, then routes, then checkpoints.
      for (const id of ["slot-heat", "slot-route", "slot-point"]) {
        instance.addLayer({ id, type: "background", paint: { "background-opacity": 0 } });
      }
      setMap(instance);
    });
    return () => instance.remove();
  }, []);

  useEffect(() => {
    if (!map || !bounds) return;
    const box = new maplibregl.LngLatBounds();
    bounds.forEach(([lat, lng]) => box.extend([lng, lat]));
    map.fitBounds(box, { padding: 70 });
  }, [map, bounds]);

  useEffect(() => {
    if (map && focus) map.easeTo({ center: [focus.lng, focus.lat], zoom: Math.max(map.getZoom(), 7) });
  }, [map, focus]);

  return (
    <div className="map" ref={container}>
      {map && <MapContext.Provider value={map}>{children}</MapContext.Provider>}
    </div>
  );
}
