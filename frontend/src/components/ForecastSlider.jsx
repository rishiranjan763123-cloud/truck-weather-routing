import { formatTime } from "../utils/format.js";

export default function ForecastSlider({ hour, onChange, departure }) {
  const time = new Date(new Date(departure).getTime() + hour * 3600000);
  return (
    <div className="slider">
      <label htmlFor="hour">Weather at +{hour} h, {formatTime(time)}</label>
      <input id="hour" type="range" min="0" max="48" value={hour}
        onChange={(e) => onChange(Number(e.target.value))} />
    </div>
  );
}
