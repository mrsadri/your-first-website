# Skill 08: Thinking in components, and React fundamentals

Phase 3 · Building interfaces with React. Prerequisite: [Skill 07, TypeScript fundamentals](07-typescript-fundamentals.md). Next: [Skill 09, State and interactivity with hooks](09-react-state-and-hooks.md).

React is the single most-named technical skill in the postings this curriculum is built from. It is also, once the idea lands, the most natural thing in the world for a designer — because React is built on the exact concept you organise every Figma file around: **components**.

## Why this matters for a product designer

Cursor, Amazon, Perplexity, the daily.dev hiring stack and the UXPin Design System Engineer guide all name React (or its category, "React/Angular/Vue," with React as the default). It is the framework the industry standardised on for building product interfaces. If a Design Engineer job lists one framework, it is almost always this one.

Here is the part that should reassure you: you already think in components. Every design system you have built has a Button component with variants, a Card, an Input — reusable pieces with defined properties, composed into screens. React is that idea made runnable. A React component is a reusable piece of UI with defined properties (called props, exactly like Figma component properties). Learning React is largely learning the syntax for a mental model you already have. This is the phase where the transition stops being aspirational and starts being real — you build product UI the way the product team builds it.

## The idea: interfaces are trees of components

Look at any screen and you can decompose it, the way you would in Figma. A forecast page is a `WeatherApp` containing a `SearchBar` and a `ForecastList`, and the `ForecastList` contains many `DayCard`s. Each of those is a component: a self-contained piece that knows how to render itself, reused wherever you need it.

This matters for two reasons. First, **reuse**: define `DayCard` once, render it seven times with different data. Second, **isolation**: each component is a small, understandable unit you can build and reason about on its own — which is why Storybook (Skill 13) can develop components in isolation at all. Composing small components into big ones is the whole game, and it is identical to composing a design system into screens.

## Setting up a React project

You do not hand-write React into an HTML file for real work. You scaffold a project with a tool called Vite, using the npm skills from Skill 06:

```bash
npm create vite@latest my-first-react-app -- --template react-ts
cd my-first-react-app
npm install
npm run dev
```

The `react-ts` template gives you React *and* TypeScript together — the combination the jobs want, and the reason Skill 07 came first. `npm run dev` starts a local development server and prints a URL (usually `http://localhost:5173`). Open it: you have a running React app that reloads instantly every time you save. That live-reload loop is the modern version of the "edit, save, reload" habit from Phase 0, minus the manual reload.

## Your first component

A React component is a JavaScript function that returns markup. Here is the smallest real one:

```tsx
function Greeting() {
  return <h1>Hello from React</h1>;
}
```

Two things to notice. The function name is **capitalised** — React requires it, so it can tell your components apart from plain HTML tags. And it returns something that looks like HTML sitting inside JavaScript. That is **JSX**.

## JSX: HTML inside JavaScript

**JSX** lets you write markup directly in your JavaScript. It looks like HTML, with a few deliberate differences, and it is the thing that makes React feel like designing rather than string-concatenating. Compare it to Phase 0, where you built HTML as text with `+` and `innerHTML` — fragile, easy to break, a security caveat attached. JSX replaces all of that:

```tsx
function DayCard() {
  const day = "Thu";
  const high = 31;
  return (
    <div className="day">
      <p className="day-name">{day}</p>
      <p className="day-high">{high}°</p>
    </div>
  );
}
```

The rules that catch everyone once:

- **`className`, not `class`.** `class` is a reserved word in JavaScript, so JSX uses `className` for the HTML `class` attribute. This is the single most common early stumble.
- **`{ }` drops JavaScript into markup.** Anything inside curly braces is evaluated as JavaScript. `{high}°` prints the value of `high`. This is how data gets onto the screen — cleaner than template literals, and safe by default (JSX escapes text, so the `innerHTML` security caveat from Phase 0 simply does not apply).
- **One root element.** A component must return a single top-level element. If you need siblings with no wrapper, use an empty `<>...</>` (a "fragment").
- **Self-closing tags need the slash:** `<input />`, `<img />`.

## Props: passing data in

A component is only reusable if you can feed it different data. **Props** (properties) are how a parent passes data to a child — and they are the direct equivalent of Figma component properties. You declare what a component accepts, and TypeScript (from Skill 07) lets you describe their shape precisely:

```tsx
interface DayCardProps {
  day: string;
  high: number;
  low: number;
}

function DayCard({ day, high, low }: DayCardProps) {
  return (
    <div className="day">
      <p className="day-name">{day}</p>
      <p className="day-high">{Math.round(high)}°</p>
      <p className="day-low">{Math.round(low)}°</p>
    </div>
  );
}
```

Notice the destructuring from Skill 01 (`{ day, high, low }`) and the interface from Skill 07 (`DayCardProps`). Every foundation skill is paying off here at once. Now the parent renders `DayCard` like an HTML tag, passing props as attributes:

```tsx
<DayCard day="Thu" high={31.2} low={20.7} />
```

Strings go in quotes; anything else (numbers, booleans, variables) goes in braces. This is precisely how you set a Figma component's properties, in code.

## Rendering a list

The weather app shows seven cards. In Phase 0 you built them with a `for` loop and string concatenation. In React you `map` over the data (Skill 01 again) and return a component for each item:

```tsx
interface Day { date: string; high: number; low: number; }

function ForecastList({ days }: { days: Day[] }) {
  return (
    <ul className="day-list">
      {days.map((d) => (
        <li key={d.date}>
          <DayCard day={d.date} high={d.high} low={d.low} />
        </li>
      ))}
    </ul>
  );
}
```

The one new rule: each item in a mapped list needs a **`key`** — a unique, stable identifier (here the date). React uses keys to track which item is which when the list changes, so it can update efficiently. Forget the key and React warns you; use the array index and you will get subtle bugs when the list reorders. Use a real unique value.

## A worked example

A complete, runnable App that composes everything above. In a fresh Vite React-TS app, replace the contents of `src/App.tsx` with this:

```tsx
interface Day {
  date: string;
  high: number;
  low: number;
}

interface DayCardProps {
  day: string;
  high: number;
  low: number;
}

function DayCard({ day, high, low }: DayCardProps) {
  return (
    <div className="day" style={{ border: "1px solid #ddd", borderRadius: 8, padding: 12, textAlign: "center" }}>
      <p style={{ fontWeight: 600, margin: "0 0 8px" }}>{day}</p>
      <p style={{ fontSize: 22, margin: 0 }}>{Math.round(high)}°</p>
      <p style={{ color: "#5b7280", margin: 0 }}>{Math.round(low)}°</p>
    </div>
  );
}

const week: Day[] = [
  { date: "Mon", high: 24.8, low: 14.1 },
  { date: "Tue", high: 26.1, low: 15.6 },
  { date: "Wed", high: 19.4, low: 12.0 },
  { date: "Thu", high: 31.2, low: 20.7 },
  { date: "Fri", high: 22.4, low: 13.3 },
];

export default function App() {
  return (
    <main style={{ fontFamily: "system-ui, sans-serif", maxWidth: 640, margin: "40px auto" }}>
      <h1>Seven Day Weather</h1>
      <div style={{ display: "grid", gridTemplateColumns: "repeat(auto-fit, minmax(90px, 1fr))", gap: 12 }}>
        {week.map((d) => (
          <DayCard key={d.date} day={d.date} high={d.high} low={d.low} />
        ))}
      </div>
    </main>
  );
}
```

Save it and look at the browser. You have rebuilt the weather app's forecast display as React components — the same visual result as Phase 0, but now `DayCard` is a reusable, typed, self-contained piece, rendered from data with `map`. Change the `week` array and the screen updates. This is the whole promise: describe the UI as a function of your data, and let React draw it. (The `style={{...}}` is inline styling shown here for a self-contained example; on a real project you would use CSS classes and the tokens from Skill 03.)

## Common mistakes

**`class` does nothing / a warning about `className`** — JSX uses `className`, not `class`.

**"Adjacent JSX elements must be wrapped"** — you returned two sibling elements. Wrap them in one parent or a fragment `<>...</>`.

**"Each child in a list should have a unique key"** — you mapped without a `key`, or used the array index. Give each item a stable, unique `key`.

**Component renders nothing** — you probably wrote `function daycard` (lowercase). Component names must be capitalised.

**`{high}°` prints `[object Object]`** — you put an object in the braces where a string or number was expected. Reach into it for a primitive value.

## Resources

- **Written — [react.dev: Describing the UI](https://react.dev/learn/describing-the-ui)**. The official React docs, and genuinely excellent — interactive, modern, and organised around understanding rather than recipes. Chosen because this exact section covers components, JSX, props and lists in the right order, and it is the reference you will keep returning to.
- **Video — [React Tutorial Full Course — Beginner to Pro (React 19)](https://www.youtube.com/watch?v=TtPXvEcE11E)**. A current, complete course starting from components and JSX. Chosen because it is up to date with modern React (function components and hooks, no outdated class syntax) and builds real UI as it goes.

## Exercise

Scaffold a fresh Vite React-TS app and rebuild a piece of UI you have designed as components.

Acceptance criteria — you are done when:

- [ ] You created and ran a React project with `npm create vite@latest ... --template react-ts` and `npm run dev`.
- [ ] You built at least one reusable component that accepts **props**, with the props typed via a TypeScript interface.
- [ ] You render that component multiple times from an array of data using `map`, with a correct, stable `key` on each item.
- [ ] Data flows from a parent component into children via props (no hard-coded values inside the reusable component).
- [ ] The app runs with no warnings in the browser console (fix any missing-key or `class`/`className` warnings).

## By now you should be able to

- [ ] Decompose a screen into a tree of components, the way you would in Figma.
- [ ] Write a function component that returns JSX.
- [ ] State the JSX rules: `className`, `{ }`, one root, self-closing tags.
- [ ] Define and type props, and pass them from parent to child.
- [ ] Render a list with `map` and a proper `key`.

## My notes

*Fill these in by hand as you go.*

- **Date learned:**
- **What clicked:**
- **Still unclear:**
