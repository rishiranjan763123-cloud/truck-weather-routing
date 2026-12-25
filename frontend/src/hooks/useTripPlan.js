import { useRef, useState } from "react";
import { planTrip } from "../api/trips.js";

export default function useTripPlan() {
  const [state, setState] = useState({ data: null, error: "", loading: false });
  const controller = useRef(null);

  async function plan(values) {
    controller.current?.abort();
    controller.current = new AbortController();
    setState({ data: null, error: "", loading: true });
    try {
      const data = await planTrip(values, controller.current.signal);
      setState({ data, error: "", loading: false });
    } catch (error) {
      if (error.name !== "AbortError") setState({ data: null, error: error.message, loading: false });
    }
  }

  return { ...state, plan };
}
