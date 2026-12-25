import LocationInput from "./LocationInput.jsx";

const toLocalInput = (date) =>
  new Date(date - date.getTimezoneOffset() * 60000).toISOString().slice(0, 16);

export default function TripForm({ onSubmit, loading }) {
  function handleSubmit(event) {
    event.preventDefault();
    const form = Object.fromEntries(new FormData(event.target));
    onSubmit({
      ...form,
      departure: new Date(form.departure).toISOString(),
      load_weight_lb: Number(form.load_weight_lb),
      spacing_miles: Number(form.spacing_miles),
    });
  }

  return (
    <form className="trip-form" onSubmit={handleSubmit}>
      <LocationInput label="Origin" name="origin" />
      <LocationInput label="Destination" name="destination" />
      <label>
        Departure
        <input type="datetime-local" name="departure" required
          defaultValue={toLocalInput(new Date(Date.now() + 3600000))} />
      </label>
      <div className="row">
        <label>
          Load weight (lb)
          <input type="number" name="load_weight_lb" min="0" max="100000" defaultValue="30000" required />
        </label>
        <label>
          Check weather every
          <select name="spacing_miles" defaultValue="25">
            {[10, 25, 50].map((m) => <option key={m} value={m}>{m} miles</option>)}
          </select>
        </label>
      </div>
      <button className="primary" disabled={loading}>{loading ? "Comparing routes…" : "Compare routes"}</button>
    </form>
  );
}
