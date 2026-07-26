# Skill 10: Fetching data in React

Phase 3 · Building interfaces with React. Prerequisite: [Skill 09, State and interactivity with hooks](09-react-state-and-hooks.md). Next: [Skill 11, React with TypeScript](11-react-with-typescript.md).

This is the skill where the whole curriculum loops back on itself. You are going to rebuild your Phase 0 weather app — the `fetch`, the loading state, the error handling, all of it — but as React components with state. Nothing about the API changes. Everything about how you handle the response does. When this clicks, you will understand what React was *for*.

## Why this matters for a product designer

Every product-facing React role assumes you can fetch data and render it: a list of orders, a user profile, search results, a forecast. It is so fundamental that postings rarely spell it out — it is inside "build features in React." This skill also carries forward the thing Phase 0 Chapter 9 singled out as the mark of real skill: handling the empty, loading and error states, not just the happy path. Doing that *in React* is a distinct technique, and it is the technique product teams use daily.

You already built this once in plain JavaScript. Rebuilding it in React is the clearest possible demonstration — to yourself and to an interviewer — that you have crossed from "can follow a tutorial" to "can build the same thing properly in the tool the job requires."

## The shape of the problem

Fetching data has an awkward property: it takes time. You met this in Phase 0 as *asynchronous* code — `async`, `await`, `fetch`, promises. All of that still applies; go reread Chapter 5 if it is hazy.

What is new is that fetching is a **side effect** — it reaches outside React to talk to a server — so it belongs in `useEffect` (Skill 09). And because the data is not there instantly, your component must handle *three or four distinct states over time*:

1. **Loading** — the request is out, no data yet.
2. **Success** — data arrived, show it.
3. **Error** — something failed, say so.
4. (Sometimes **idle** — nothing has been requested yet.)

These are the exact states from Phase 0 Chapter 6. In React, you represent each one as state, and you *render different UI for each*. That is the pattern. Learn it once and it applies to every data-fetching component you ever write.

## The three pieces of state

A data-fetching component almost always holds three pieces of state:

```tsx
const [data, setData] = useState(null);      // the result, or null before it arrives
const [loading, setLoading] = useState(false); // is a request in flight?
const [error, setError] = useState(null);    // an error message, or null
```

Then your JSX chooses what to show based on them:

```tsx
if (loading) return <p>Loading…</p>;
if (error)   return <p className="error">{error}</p>;
if (!data)   return <p>Search for a city.</p>;
return <ForecastList days={data} />;
```

That cascade — loading, then error, then empty, then the real thing — is the React version of everything Chapter 6 taught. Each state renders its own UI. There is no juggling of `innerHTML` or hidden elements; you simply describe what each state looks like and let React switch between them as the state changes.

## Fetching in `useEffect`

To fetch data when a component first appears, put the fetch in a `useEffect` with an empty dependency array (`[]`), which you learned means "run once, after the first render":

```tsx
useEffect(() => {
  async function load() {
    setLoading(true);
    setError(null);
    try {
      const response = await fetch(url);
      if (!response.ok) throw new Error("Request failed");
      const json = await response.json();
      setData(json);
    } catch (err) {
      setError("Could not load the forecast. Try again.");
    } finally {
      setLoading(false);
    }
  }
  load();
}, []);   // [] = run once when the component mounts
```

This is Phase 0's `handleSearch`, restructured around state. The `try/catch/finally` is the same error-handling shape from Chapter 6: try the request, catch any failure into `error`, and in `finally` turn `loading` off no matter what. The difference is the ending — instead of writing to `innerHTML`, you call `setData`, and React redraws with the result. Note the small dance at the top: set `loading` true and clear any old `error` before starting, so a retry looks right.

## Fetching in response to a click

Fetching once on load is common, but your weather app fetches when the user searches. For that, you do not need `useEffect` at all — you fetch inside the click handler, then set state:

```tsx
async function handleSearch() {
  if (city.trim() === "") return;
  setLoading(true);
  setError(null);
  try {
    const place = await findCity(city);       // reuse Phase 0's functions
    const daily = await getForecast(place.latitude, place.longitude);
    setData(daily);
  } catch {
    setError("City not found. Check the spelling.");
  } finally {
    setLoading(false);
  }
}
```

A useful rule of thumb, and one interviewers like to hear: fetch in `useEffect` when data should load automatically as the screen appears; fetch in an event handler when data should load in response to a user action. Your weather search is the second kind.

## A worked example

The Phase 0 weather app, rebuilt as a single React component with proper loading and error states. Paste into `src/App.tsx` in a Vite React-TS app. It calls the same Open-Meteo endpoints as the tutorial.

```tsx
import { useState } from "react";

interface Day { date: string; high: number; low: number; }
type Status = "idle" | "loading" | "success" | "error";

const GEO = "https://geocoding-api.open-meteo.com/v1/search";
const FORECAST = "https://api.open-meteo.com/v1/forecast";

export default function App() {
  const [city, setCity] = useState("");
  const [days, setDays] = useState<Day[]>([]);
  const [placeName, setPlaceName] = useState("");
  const [status, setStatus] = useState<Status>("idle");

  async function handleSearch() {
    if (city.trim() === "") return;
    setStatus("loading");
    try {
      // 1. name -> coordinates
      const geoRes = await fetch(`${GEO}?name=${encodeURIComponent(city)}&count=1`);
      const geo = await geoRes.json();
      if (!geo.results || geo.results.length === 0) throw new Error("not found");
      const place = geo.results[0];

      // 2. coordinates -> forecast
      const fRes = await fetch(
        `${FORECAST}?latitude=${place.latitude}&longitude=${place.longitude}` +
        `&daily=temperature_2m_max,temperature_2m_min&forecast_days=7&timezone=auto`
      );
      const f = await fRes.json();

      const result: Day[] = f.daily.time.map((date: string, i: number) => ({
        date,
        high: f.daily.temperature_2m_max[i],
        low: f.daily.temperature_2m_min[i],
      }));

      setPlaceName(`${place.name}, ${place.country}`);
      setDays(result);
      setStatus("success");
    } catch {
      setStatus("error");
    }
  }

  return (
    <main style={{ fontFamily: "system-ui", maxWidth: 640, margin: "40px auto" }}>
      <h1>Seven Day Weather</h1>

      <div style={{ display: "flex", gap: 8 }}>
        <label htmlFor="city" style={{ position: "absolute", left: -9999 }}>City</label>
        <input
          id="city"
          value={city}
          onChange={(e) => setCity(e.target.value)}
          placeholder="Berlin"
          onKeyDown={(e) => e.key === "Enter" && handleSearch()}
        />
        <button onClick={handleSearch}>Show forecast</button>
      </div>

      {/* one branch per state — the Chapter 6 pattern, in React */}
      <div aria-live="polite" style={{ marginTop: 24 }}>
        {status === "loading" && <p>Loading forecast…</p>}
        {status === "error" && <p style={{ color: "#a11b1b" }}>City not found. Check the spelling.</p>}
        {status === "success" && (
          <>
            <p style={{ fontWeight: 600 }}>{placeName}</p>
            <div style={{ display: "grid", gridTemplateColumns: "repeat(auto-fit, minmax(90px, 1fr))", gap: 12 }}>
              {days.map((d) => (
                <div key={d.date} style={{ background: "#fff", borderRadius: 8, padding: 12, textAlign: "center" }}>
                  <p style={{ margin: "0 0 6px", fontWeight: 600, fontSize: 13 }}>
                    {new Date(d.date + "T12:00:00").toLocaleDateString("en-US", { weekday: "short" })}
                  </p>
                  <p style={{ margin: 0, fontSize: 20 }}>{Math.round(d.high)}°</p>
                  <p style={{ margin: 0, color: "#5b7280" }}>{Math.round(d.low)}°</p>
                </div>
              ))}
            </div>
          </>
        )}
      </div>
    </main>
  );
}
```

Run it, type Berlin, press Enter. It behaves exactly like your Phase 0 app — but now every state is a `status` value, and the UI is a set of branches that render for each state. Compare this to the Phase 0 `script.js`: no `getElementById`, no `innerHTML`, no manually showing and hiding elements. You describe what each state looks like; React shows the right one. The `Status` union type (Skill 07) even guarantees you cannot land in a state you did not design for — the same states you would draw in a Figma prototype, enforced by the compiler.

## Common mistakes

**The screen never leaves "Loading"** — a `setStatus` in one branch is missing, so the state never advances. Every path out of the fetch (success and error) must set a terminal status; `finally` or explicit branches are how you guarantee it.

**Fetch runs on every render / an infinite loop** — you put the fetch directly in the render body or in a `useEffect` with no dependency array. Use `[]` for "once on mount," or fetch in an event handler.

**`Cannot read properties of undefined`** — you rendered `data.something` before the data arrived, when it was still `null`. Guard with `if (!data) return ...` before touching it. This is the same class of bug as Phase 0's misspelled-city crash, and the fix is the same: check before you read.

**State updates but the UI is stale** — you read the old state right after calling its setter. Setters do not update the variable synchronously; the new value appears on the next render.

## Resources

- **Written — [react.dev: Synchronizing with Effects](https://react.dev/learn/synchronizing-with-effects)** (and its follow-up, *You Might Not Need an Effect*). The authoritative explanation of when data-fetching belongs in an effect and when it does not. Chosen because getting `useEffect` right is where most React learners stumble, and these pages are the clearest correction.
- **Video — [Learn useEffect In 13 Minutes (Web Dev Simplified)](https://www.youtube.com/watch?v=0ZJgIjIuY7U)**. A short, focused explanation of `useEffect` and the dependency array, with data fetching as the example. Chosen because it isolates the one hook this skill hinges on.

## Exercise

Rebuild your Phase 0 weather app as a React component with full state handling (do not paste the worked example — build it yourself).

Acceptance criteria — you are done when:

- [ ] The app fetches real data from Open-Meteo in response to a search, using `async/await` and `fetch`.
- [ ] It renders a distinct UI for **loading**, **error**, and **success** states, driven by state — plus an initial idle/empty state.
- [ ] A network or "city not found" failure shows a clear error message rather than crashing or showing `NaN`.
- [ ] The results render from data with `map` and stable `key`s, as reusable pieces.
- [ ] The status region uses `aria-live` (Skill 04) so state changes are announced.
- [ ] There are no infinite-render loops and no console warnings.

## By now you should be able to

- [ ] Model loading/error/success as state and render a branch for each.
- [ ] Fetch data inside `useEffect` (on mount) and inside an event handler (on action), and know when to use which.
- [ ] Use `try/catch/finally` to handle failure and always clear the loading state.
- [ ] Explain why React fetching feels different from Phase 0 even though `fetch` is identical.

## My notes

*Fill these in by hand as you go.*

- **Date learned:**
- **What clicked:**
- **Still unclear:**
