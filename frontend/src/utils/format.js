export const COLORS = {
  Low: "#2E9E6B",
  Moderate: "#E9B949",
  High: "#EE8434",
  Severe: "#D64545",
  "No Travel": "#6B2147",
  Unknown: "#9AA5AB",
};
export const LEVELS = ["Low", "Moderate", "High", "Severe", "No Travel"];

export const formatTime = (value) =>
  new Date(value).toLocaleString([], {
    month: "short", day: "numeric", hour: "numeric", minute: "2-digit", timeZoneName: "short",
  });

export const formatDuration = (seconds) => {
  const minutes = Math.round(seconds / 60);
  return `${Math.floor(minutes / 60)} h ${minutes % 60} min`;
};
