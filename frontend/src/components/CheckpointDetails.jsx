import { useEffect, useRef } from "react";
import { COLORS, formatTime } from "../utils/format.js";

export default function CheckpointDetails({ route, selected, onSelect }) {
  const list = useRef(null);

  // A checkpoint picked on the map is scrolled into view inside the list only.
  useEffect(() => {
    const box = list.current;
    const item = box.children[selected];
    if (item) box.scrollTop = item.offsetTop - box.clientHeight / 2;
  }, [selected, route.id]);

  return (
    <section>
      <h2>Checkpoints on route {route.id}</h2>
      <ol className="checkpoints" ref={list}>
        {route.checkpoints.map((c, index) => (
          <li key={index}>
            <button aria-pressed={index === selected} onClick={() => onSelect(index)}>
              <i className="dot" style={{ background: COLORS[c.risk] }} />
              <span>Mile {Math.round(c.mile)}, {c.risk}</span>
              <span className="muted">{formatTime(c.eta)}</span>
              {index === selected && (
                <span className="muted full">
                  {c.weather
                    ? `Wind ${Math.round(c.weather.wind_mph)} mph, rain ${c.weather.rain_in.toFixed(2)} in/hr, snow ${c.weather.snow_in.toFixed(1)} in/hr`
                    : "No forecast for this time yet."}
                </span>
              )}
            </button>
          </li>
        ))}
      </ol>
    </section>
  );
}
