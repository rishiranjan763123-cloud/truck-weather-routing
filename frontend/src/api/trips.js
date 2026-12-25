const BASE = import.meta.env.VITE_API_URL ?? "https://truck-weather-routing-hkyh.onrender.com";

async function request(path, options) {
  const response = await fetch(`${BASE}/api/${path}`, options).catch((error) => {
    if (error.name === "AbortError") throw error;
    throw new Error("Cannot reach the server. Check your connection and try again.");
  });
  const body = await response.json().catch(() => ({}));
  if (!response.ok) {
    // DRF field errors look like { field: ["message"] }.
    const detail = body.error ?? body.detail ?? Object.values(body).flat().join(" ");
    throw new Error(detail || "The request failed. Try again.");
  }
  return body;
}

export const planTrip = (values, signal) =>
  request("trips/plan", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(values),
    signal,
  });

export const geocode = (query, signal) =>
  request(`geocode?q=${encodeURIComponent(query)}`, { signal });
