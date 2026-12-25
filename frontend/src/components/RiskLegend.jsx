import { COLORS } from "../utils/format.js";

export default function RiskLegend() {
  return (
    <ul className="legend">
      {Object.entries(COLORS).map(([name, color]) => (
        <li key={name}><i className="dot" style={{ background: color }} />{name}</li>
      ))}
    </ul>
  );
}
