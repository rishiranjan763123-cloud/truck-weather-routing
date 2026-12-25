import { useEffect, useId, useState } from "react";
import { geocode } from "../api/trips.js";

export default function LocationInput({ label, name }) {
  const [value, setValue] = useState("");
  const [options, setOptions] = useState([]);
  const id = useId();

  useEffect(() => {
    if (value.length < 3) return;
    const controller = new AbortController();
    const timer = setTimeout(() => {
      geocode(value, controller.signal).then((r) => setOptions(r.results)).catch(() => {});
    }, 350);
    return () => {
      clearTimeout(timer);
      controller.abort();
    };
  }, [value]);

  return (
    <label>
      {label}
      <input name={name} list={id} value={value} required autoComplete="off"
        placeholder="City or address" onChange={(e) => setValue(e.target.value)} />
      <datalist id={id}>
        {options.map((o) => <option key={`${o.lat},${o.lng}`} value={o.label} />)}
      </datalist>
    </label>
  );
}
