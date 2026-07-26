# Skill 11: React with TypeScript

Phase 3 · Building interfaces with React. Prerequisite: [Skill 10, Fetching data in React](10-fetching-data-in-react.md). Next: [Skill 12, Design tokens — Figma to code](12-design-tokens-figma-to-code.md).

You have been writing React with TypeScript since Skill 08 — the `react-ts` template, typed props, `useState<Unit>`. This skill makes that deliberate. It gathers the patterns for typing React properly, because "React and TypeScript together" is not two skills a job wants; it is one skill, and this is where you consolidate it.

## Why this matters for a product designer

Cursor's Design Engineer posting lists "TypeScript, React" as a pair. The daily.dev stack lists both as core. On real product teams, React-without-TypeScript is now the exception — new codebases are TypeScript by default. So the question at work is never "React or TypeScript"; it is "here is our typed React codebase, can you contribute to it." This skill is what lets you answer yes.

There is a payoff that matters especially to a designer building a design system (which is Phase 4). Typed components are **self-documenting**. When you type a `Button`'s props, you have written its spec: which variants exist, which are required, what a `size` can be. A teammate using your `Button` gets autocomplete listing every prop and an error if they misuse it. Your components become as precise and discoverable as a well-built Figma component with named properties — the code equivalent of the thing you already do well.

## Typing props: the core skill

You have seen this. Here it is stated as the pattern you will use forever. Define an interface for the props, and annotate the component's parameter with it:

```tsx
interface ButtonProps {
  label: string;
  onClick: () => void;
  variant?: "primary" | "secondary";   // optional, with allowed values
  disabled?: boolean;
}

function Button({ label, onClick, variant = "primary", disabled = false }: ButtonProps) {
  return (
    <button className={`btn btn-${variant}`} onClick={onClick} disabled={disabled}>
      {label}
    </button>
  );
}
```

Several things worth naming:

- **`variant?: "primary" | "secondary"`** — an optional prop (Skill 07's `?`) whose type is a union (Skill 07 again). This is exactly a Figma component's variant property, in code: a fixed set of allowed options the editor enforces. Try `<Button variant="tertiary" />` and TypeScript stops you.
- **`onClick: () => void`** — this is how you type a function prop. `() => void` means "a function that takes no arguments and returns nothing." Event handlers passed as props look like this.
- **Default values via destructuring** — `variant = "primary"` gives the optional prop a default. The component is now safe to use with just the required props.

## Typing children

Components often wrap other content — a `Card` that renders whatever you put inside it. That content is a special prop called `children`, and React gives you a type for it, `ReactNode`:

```tsx
import { ReactNode } from "react";

interface CardProps {
  title: string;
  children: ReactNode;   // anything renderable: text, elements, other components
}

function Card({ title, children }: CardProps) {
  return (
    <section className="card">
      <h2>{title}</h2>
      {children}
    </section>
  );
}
```

Used like an HTML tag with content between the tags:

```tsx
<Card title="Forecast">
  <p>Anything here becomes `children`.</p>
  <ForecastList days={days} />
</Card>
```

`ReactNode` is the type to remember for "content that goes inside." It is one of the few React-specific types you will use often.

## Typing state

`useState` infers the type from its initial value, so `useState("")` is already a `string` and `useState(0)` a `number` — you often need no annotation. You annotate when the initial value does not tell the full story: when state can be one of several types, or starts empty but will hold something specific.

```tsx
const [city, setCity] = useState("");              // inferred: string
const [days, setDays] = useState<Day[]>([]);       // annotate: empty now, Day[] later
const [status, setStatus] = useState<Status>("idle"); // annotate: a union
const [place, setPlace] = useState<Place | null>(null); // annotate: null now, Place later
```

The `Place | null` pattern is the one to internalise for fetched data (Skill 10): the value is `null` until the request returns, then a `Place`. Typing it this way makes TypeScript *force* you to check for `null` before using `place` — which is precisely the guard that prevents the "read properties of undefined" crash. The type system turns a whole class of bug into a compile-time reminder.

## Typing events

Occasionally you need to type an event object, usually for an input's `onChange`. The type looks intimidating and then becomes muscle memory:

```tsx
function handleChange(e: React.ChangeEvent<HTMLInputElement>) {
  setCity(e.target.value);
}
```

`React.ChangeEvent<HTMLInputElement>` says "a change event coming from an `<input>`." You rarely write these from scratch — if you type the handler inline (`onChange={(e) => ...}`), TypeScript infers `e` for you. Recognise the pattern for when you extract a handler into its own function.

## A worked example

A small, fully-typed component set: a reusable `Button` and `Card`, composed in an `App`, with typed state. This is the shape of real design-system code. In a Vite React-TS app, split across files to show the module pattern from Skill 01.

`src/Button.tsx`:

```tsx
interface ButtonProps {
  label: string;
  onClick: () => void;
  variant?: "primary" | "secondary";
  disabled?: boolean;
}

export function Button({ label, onClick, variant = "primary", disabled = false }: ButtonProps) {
  const base = { border: "none", borderRadius: 8, padding: "8px 14px", cursor: "pointer", color: "#fff" };
  const bg = variant === "primary" ? "#0b6b8f" : "#5b7280";
  return (
    <button style={{ ...base, background: bg, opacity: disabled ? 0.5 : 1 }} onClick={onClick} disabled={disabled}>
      {label}
    </button>
  );
}
```

`src/Card.tsx`:

```tsx
import { ReactNode } from "react";

interface CardProps {
  title: string;
  children: ReactNode;
}

export function Card({ title, children }: CardProps) {
  return (
    <section style={{ background: "#fff", borderRadius: 12, padding: 20, maxWidth: 360 }}>
      <h2 style={{ marginTop: 0 }}>{title}</h2>
      {children}
    </section>
  );
}
```

`src/App.tsx`:

```tsx
import { useState } from "react";
import { Button } from "./Button";
import { Card } from "./Card";

type Unit = "C" | "F";

export default function App() {
  const [unit, setUnit] = useState<Unit>("C");
  const [count, setCount] = useState(0);

  return (
    <main style={{ fontFamily: "system-ui", padding: 40 }}>
      <Card title="Typed components">
        <p>Unit is {unit}. Toggled {count} times.</p>
        <Button
          label={`Switch to ${unit === "C" ? "Fahrenheit" : "Celsius"}`}
          variant="primary"
          onClick={() => { setUnit(unit === "C" ? "F" : "C"); setCount(count + 1); }}
        />
      </Card>
    </main>
  );
}
```

Now try to break it, and watch TypeScript defend the component's contract: `<Button label="Go" />` errors because `onClick` is required; `<Button variant="ghost" ... />` errors because `ghost` is not an allowed variant; `<Card title="Hi" />` errors because `children` is required. Every one of those is a mistake a teammate could make with your component — and each is caught in the editor, not in production. That is what "typed components are self-documenting" means in practice: the component tells its users how to use it, and stops them when they get it wrong.

## Common mistakes

**`Property 'x' does not exist on type '{}'`** — you used a prop you did not declare in the interface. Add it to the props type.

**`Type 'string | undefined' is not assignable...`** — an optional prop might be `undefined`, and you used it somewhere that needs a definite value. Give it a default in the destructuring, or handle the `undefined` case.

**Reaching for `any` on a fetched response** — tempting, and it throws away the safety. Define an interface for the response shape (Skill 07) and type it, or accept `unknown` and narrow it.

**Over-typing** — writing `React.FC<Props>` and annotating every inferred value. Modern React style types the props parameter directly (as shown) and lets inference handle the rest. Simpler is correct here.

## Resources

- **Written — [react.dev: Using TypeScript](https://react.dev/learn/typescript)** (with the community [React TypeScript Cheatsheet](https://react-typescript-cheatsheet.netlify.app/) as a lookup). The official guidance on typing props, state and hooks. Chosen because it is current and shows the modern, minimal style rather than the outdated `React.FC` patterns still floating around.
- **Video — [React Typescript for Beginners — Components, Props & useState](https://www.youtube.com/watch?v=bmfQCxwoFl0)**. A hands-on walk through typing exactly the things this skill covers. Chosen because it stays at the practical level you need — props, children, state — without detouring into advanced generics.

## Exercise

Build a small, fully-typed component library slice (this is a warm-up for Phase 4).

Acceptance criteria — you are done when:

- [ ] You have at least two reusable components, each with a props `interface`, including one optional prop with a **union type** (a variant) and one **function prop** typed as `() => void`.
- [ ] One component accepts and renders `children` typed as `ReactNode`.
- [ ] You have typed state using the `Type | null` pattern for a value that starts empty, and you handle the `null` case before using it.
- [ ] Deliberately misusing a component (wrong variant, missing required prop) produces a TypeScript error in the editor — confirm you can trigger and read it.
- [ ] There is no `any` anywhere in your code.

## By now you should be able to

- [ ] Type a component's props with an interface, including optional, union and function props.
- [ ] Type `children` with `ReactNode`.
- [ ] Decide when `useState` needs an explicit type and write it.
- [ ] Use `Type | null` for fetched state and let the compiler enforce the null-check.
- [ ] Explain why typed components are self-documenting, in design-system terms.

## My notes

*Fill these in by hand as you go.*

- **Date learned:**
- **What clicked:**
- **Still unclear:**
