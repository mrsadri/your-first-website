# Skill 09: State and interactivity with hooks

Phase 3 · Building interfaces with React. Prerequisite: [Skill 08, React fundamentals](08-react-fundamentals.md). Next: [Skill 10, Fetching data in React](10-fetching-data-in-react.md).

The components in Skill 08 were static: they drew data and stopped. This skill makes them come alive — remember things, respond to clicks and typing, and redraw themselves when something changes. The mechanism is **state**, accessed through **hooks**, and it is where React's real model clicks into place.

## Why this matters for a product designer

The daily.dev hiring guide says a Design Engineer needs "technical depth to architect component APIs and manage state." Cursor's role is built on making interactive product UI quickly. "Manage state" is the phrase that recurs, and it is precisely what this skill is. A component that cannot hold state is a picture; a component that can is a product.

For a designer, state is a concept you already own under a different name. Every prototype you have made in Figma has states — default, hover, loading, error, selected. You draw the states and the transitions between them. React state is the same idea, made real: the component holds which state it is in, and re-renders itself when that changes. This skill is where "I designed the interaction" becomes "I built the interaction."

## What "state" means, precisely

**State** is data a component remembers between renders, and that — when it changes — causes the component to redraw. The count in a counter, the text in a search box, whether a menu is open, which forecast is loaded: all state.

The crucial mental shift from Phase 0: in vanilla JavaScript you *reached into the page and changed it* — `results.innerHTML = html`, `status.textContent = "Loading"`. You commanded the DOM directly. React works the opposite way. You do not touch the page. You change the *state*, and React works out what the page should look like for that state and updates it for you. You describe the destination; React drives.

This is why React is called *declarative*. You declare "for this state, the UI looks like this," and React keeps the screen in sync. It is exactly how you think as a designer — you define what each state looks like, not the step-by-step DOM surgery to get there.

## `useState`: the first hook

A **hook** is a special function React provides, always named starting with `use`, that lets a component tap into React features. The first and most important is `useState`.

```tsx
import { useState } from "react";

function Counter() {
  const [count, setCount] = useState(0);

  return (
    <button onClick={() => setCount(count + 1)}>
      Clicked {count} times
    </button>
  );
}
```

Read `useState` carefully, because this one line is the heart of React.

- `useState(0)` declares a piece of state with an initial value of `0`.
- It returns an array of exactly two things, which you destructure (Skill 01): the **current value** (`count`) and a **function to change it** (`setCount`). The naming convention is always `[thing, setThing]`.
- You never assign to `count` directly. You call `setCount(newValue)`. Calling the setter does two things: it updates the value, and it tells React to re-render the component. On the new render, `count` holds the new value, and the button text updates.

That last point is the whole trick. `count = count + 1` would change a variable and nothing would happen on screen — React would not know. `setCount(count + 1)` changes the state *and* triggers the redraw. State is the only thing you are allowed to change; everything visible follows from it.

## Handling events

You wire up interaction with event props on JSX elements — `onClick`, `onChange`, `onSubmit`. They take a function to run when the event happens. You met `addEventListener` in Phase 0; this is the same idea, attached declaratively in the markup.

A controlled text input — the pattern behind your weather app's search box — ties the input's value *to state*:

```tsx
function SearchBar() {
  const [city, setCity] = useState("");

  return (
    <div>
      <input
        value={city}
        onChange={(e) => setCity(e.target.value)}
        placeholder="Berlin"
      />
      <p>You typed: {city}</p>
    </div>
  );
}
```

This is a **controlled input**: the input's `value` comes *from* state, and every keystroke fires `onChange`, which updates state, which re-renders with the new value. The state is the single source of truth for what is in the box. It feels circular at first, and then it feels inevitable — because now the rest of your component can read `city` and trust it is exactly what is on screen.

## The rules of hooks

Two rules, and breaking them causes confusing bugs, so learn them now:

1. **Only call hooks at the top level of a component** — never inside an `if`, a loop, or a nested function. React tracks hooks by call order, so it must be the same every render.
2. **Only call hooks inside React components** (or inside other hooks). Not in plain functions.

Your editor's React linter enforces both and will warn you. Follow the warnings.

## `useEffect`: reaching outside React

Sometimes a component needs to do something beyond rendering: set the page title, start a timer, or — the big one, next skill — fetch data. These are called **side effects**, and the hook for them is `useEffect`. You are meeting it here so the concept is not new when you fetch data in Skill 10.

```tsx
import { useState, useEffect } from "react";

function Title() {
  const [count, setCount] = useState(0);

  useEffect(() => {
    document.title = `Clicked ${count} times`;
  }, [count]);   // <- the dependency array

  return <button onClick={() => setCount(count + 1)}>Click</button>;
}
```

`useEffect` takes a function to run, and a **dependency array** (`[count]`). The function runs after render, and re-runs only when something in the array changes. `[count]` means "run this whenever `count` changes." An empty array `[]` means "run once, after the first render" — which is exactly what you want for fetching initial data. Understanding the dependency array is understanding `useEffect`; that is the piece to slow down on.

## A worked example

A small unit-toggle forecast panel using state, events and a derived value. Drop it into `src/App.tsx` in a Vite React-TS app.

```tsx
import { useState } from "react";

interface Day { date: string; celsius: number; }

const week: Day[] = [
  { date: "Mon", celsius: 25 },
  { date: "Tue", celsius: 26 },
  { date: "Wed", celsius: 19 },
  { date: "Thu", celsius: 31 },
  { date: "Fri", celsius: 22 },
];

type Unit = "C" | "F";

export default function App() {
  const [unit, setUnit] = useState<Unit>("C");   // state: which unit

  // a value derived from state — not stored, computed each render
  const toDisplay = (c: number) =>
    unit === "C" ? `${c}°C` : `${Math.round(c * 9 / 5 + 32)}°F`;

  return (
    <main style={{ fontFamily: "system-ui", maxWidth: 480, margin: "40px auto" }}>
      <h1>Seven Day Weather</h1>

      <button onClick={() => setUnit(unit === "C" ? "F" : "C")}>
        Show in {unit === "C" ? "Fahrenheit" : "Celsius"}
      </button>

      <ul>
        {week.map((d) => (
          <li key={d.date}>{d.date}: {toDisplay(d.celsius)}</li>
        ))}
      </ul>
    </main>
  );
}
```

Press the button. Every temperature flips between Celsius and Fahrenheit. Look at *why*: you never touched a single `<li>`. You changed one piece of state — `unit` — and React re-rendered the whole list, recomputing each temperature through `toDisplay`. That is the entire model: change state, and the UI that depends on it redraws itself. Notice also `useState<Unit>("C")` — the TypeScript from Skill 07, telling React this state is one of exactly two allowed values. This is the Phase 0 "add a unit switch" challenge from Chapter 9, now trivial, because state does the work that `innerHTML` juggling used to.

## Common mistakes

**Nothing updates when you change a variable** — you assigned to a plain variable instead of calling a state setter. Only `setState` triggers a re-render.

**"Too many re-renders"** — you called a setter directly in the render body (`setCount(count + 1)` not inside a handler), creating a loop. Setters belong in event handlers or effects, never in the render itself.

**The input will not let you type** — you set `value={city}` but forgot `onChange`, so state never updates and the box is frozen at its initial value. A controlled input needs both.

**`useEffect` runs endlessly** — you left out the dependency array, so it runs after every render, and if it sets state it loops. Add the array, with the right dependencies.

**Called a hook inside an `if`** — breaks the rules of hooks. Move it to the top level and put the condition inside.

## Resources

- **Written — [react.dev: Adding Interactivity](https://react.dev/learn/adding-interactivity)**. The official guide to state, events and rendering, with live editable examples. Chosen because it explains the "change state, not the DOM" mental model directly, which is the one thing that must click.
- **Video — [Basic React Hooks Crash Course (Web Dev Simplified)](https://www.youtube.com/watch?v=qRkSWHbGkEU)**. A tight tour of `useState` and `useEffect` from a teacher known for clear explanations. Chosen because it focuses on exactly the two hooks you need now, without drowning you in the dozen you do not yet.

## Exercise

Build a small interactive component that manages its own state.

Acceptance criteria — you are done when:

- [ ] You have a component using `useState` where clicking or typing visibly updates the UI.
- [ ] You have at least one **controlled input** (its `value` from state, updated via `onChange`).
- [ ] You render something that is **derived** from state (computed during render, like the Celsius/Fahrenheit conversion) rather than stored as separate state.
- [ ] You use `useEffect` with a dependency array to do one side effect (e.g. update `document.title` when state changes) and can explain when it runs.
- [ ] Your state has a TypeScript type, and there are no rules-of-hooks warnings in the console.

## By now you should be able to

- [ ] Explain the difference between changing the DOM directly and changing state.
- [ ] Use `useState` and describe what its two returned values are.
- [ ] Wire up `onClick` and a controlled `onChange` input.
- [ ] Explain what `useEffect` and its dependency array do.
- [ ] State the two rules of hooks.

## My notes

*Fill these in by hand as you go.*

- **Date learned:**
- **What clicked:**
- **Still unclear:**
