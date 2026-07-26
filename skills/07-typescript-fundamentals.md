# Skill 07: TypeScript fundamentals

Phase 2 · Working like an engineer. Prerequisite: [Skill 06, The command line, Node and npm](06-command-line-node-npm.md). Next: [Skill 08, React fundamentals](08-react-fundamentals.md).

TypeScript is JavaScript with the types written down. That one sentence is the whole idea. Everything below is detail on why writing the types down is worth it, and how to do it — and for you specifically, this is a skill where your background helps, because you have already reasoned about types in Swift.

## Why this matters for a product designer

Cursor's Design Engineer posting lists "TypeScript, React" together, in that order. Aggregated UX Engineer listings ask for TypeScript to write "type-safe, efficient, and maintainable code." The daily.dev hiring stack lists it as a core requirement. On modern teams, React is written in TypeScript by default — the two are effectively one skill in the job market, which is why this comes right before the React phase.

For you, there is a specific advantage worth naming. Your iOS/Swift background means object-oriented, statically-typed thinking is already familiar. TypeScript will feel less alien to you than to a designer coming from pure JavaScript. The concepts — declaring the shape of a value, the compiler catching a mismatch before it runs — are things you have seen in Swift. This skill is largely about mapping what you already know onto JavaScript's syntax.

## What a type is, and the problem it solves

In plain JavaScript, a variable can hold anything, and nothing checks that you use it sensibly. This is freeing and dangerous. Consider a bug from the shape of your weather app:

```js
function formatTemp(temp) {
  return Math.round(temp) + "°";
}

formatTemp("24.8");   // returns "25°" by luck — or breaks subtly elsewhere
formatTemp();         // returns "NaN°" — silently wrong
```

Nothing warned you that `formatTemp` expects a number. The mistake surfaces later, as a `NaN` on screen, far from its cause — exactly the kind of "seven cards all showing NaN" bug the Phase 0 tutorial warned about.

A **type** is a written statement of what kind of value something is. TypeScript lets you declare that `temp` must be a number, and then *checks it before the code ever runs*:

```ts
function formatTemp(temp: number): string {
  return Math.round(temp) + "°";
}

formatTemp("24.8");   // Error, caught immediately: string is not a number
formatTemp();         // Error, caught immediately: expected 1 argument
```

The `: number` and `: string` are type annotations. TypeScript reads them, and the moment you misuse the function, your editor underlines it in red — before you run anything, before it reaches a user. That is the entire value proposition: **bugs move from runtime, where users find them, to your editor, where you find them.**

## The basic types

You will use a small set constantly.

```ts
let city: string = "Berlin";
let high: number = 25;
let isLoading: boolean = false;
let tags: string[] = ["sunny", "warm"];   // an array of strings
```

Two special ones matter early:

- **`any`** switches type-checking off for a value. It is an escape hatch, and using it defeats the point of TypeScript. You will be tempted; resist. Seeing `any` in your code is usually a sign you have not yet described the real shape.
- **`unknown`** is the safe version of `any`: a value you do not yet know the type of (like a fresh API response), which TypeScript forces you to check before using. This is what you should reach for when data comes in from outside.

Often you do not need to write the type at all, because TypeScript **infers** it:

```ts
let city = "Berlin";   // TypeScript already knows this is a string
```

Good TypeScript leans on inference and annotates mainly at the boundaries — function inputs and outputs, and data shapes. You do not have to label everything.

## Describing object shapes with `interface`

The most useful thing TypeScript does for a designer is let you describe the *shape* of your data — which is really a spec for your components. You do this with an `interface` (or a `type`; they are near-interchangeable for objects):

```ts
interface Place {
  name: string;
  country: string;
  latitude: number;
  longitude: number;
}
```

That is a contract: a `Place` is an object with exactly these four fields, of these types. Now anywhere you use a `Place`, the editor autocompletes its fields and stops you misspelling them:

```ts
function describe(place: Place): string {
  return `${place.name}, ${place.country}`;
}

describe({ name: "Berlin", country: "Germany", latitude: 52.52, longitude: 13.41 }); // ok
describe({ name: "Berlin" });   // Error: missing country, latitude, longitude
```

Recall the Phase 0 weather bug where `data.results[0]` was undefined for a misspelled city. TypeScript makes you handle exactly that: if a field might be absent, you mark it optional with `?`, and then the compiler *forces* you to check for it before using it:

```ts
interface Forecast {
  high: number;
  low: number;
  description?: string;   // may be missing
}
```

This is TypeScript quietly teaching you to handle the failure cases — the very thing Phase 0 Chapter 9 said separates people who have coded a while from people who have not.

## Union types

A **union** says a value is one of several specific options, written with `|`:

```ts
type Status = "idle" | "loading" | "success" | "error";

let status: Status = "loading";
status = "loadng";   // Error: not one of the allowed values
```

This is enormously useful and maps directly to product thinking. Your weather app has exactly those four states — the empty, loading, success and error states from Phase 0 Chapter 6. A union type makes those states official: the compiler will not let you set a state that does not exist, and it can force you to handle every one. You have been designing state machines in Figma; this is how you write them down so the code cannot drift from the design.

## How you actually run it

TypeScript does not run in a browser directly; it is *compiled* down to plain JavaScript first (the tools in later skills do this automatically). To try it yourself, the fastest route needs no setup at all: the official [TypeScript Playground](https://www.typescriptlang.org/play) runs it in your browser and shows errors live. For a real project, you install it with the npm skills you just learned:

```bash
npm install -D typescript
npx tsc --init      # creates a tsconfig.json, the TypeScript settings file
npx tsc             # compiles your .ts files to .js
```

The `-D` marks it a *dev dependency* — a tool used while building, not shipped to users. You rarely run `tsc` by hand on real projects, because React and Next.js run it for you, but knowing what it does removes the mystery.

## A worked example

The weather app's data, typed properly. Paste this into the [TypeScript Playground](https://www.typescriptlang.org/play) and watch it check your work.

```ts
// The shape of a place returned by the geocoding API
interface Place {
  name: string;
  country: string;
  latitude: number;
  longitude: number;
}

// One day's forecast
interface Day {
  date: string;
  high: number;
  low: number;
  description?: string;   // optional — may not always be present
}

// The four states the UI can be in
type Status = "idle" | "loading" | "success" | "error";

// A function whose inputs and output are all described
function summarise(place: Place, days: Day[]): string {
  const hottest = days.reduce((max, d) => (d.high > max.high ? d : max), days[0]);
  return `${place.name}, ${place.country}: hottest day is ${Math.round(hottest.high)}°`;
}

const berlin: Place = { name: "Berlin", country: "Germany", latitude: 52.52, longitude: 13.41 };

const week: Day[] = [
  { date: "2026-07-24", high: 24.8, low: 14.1 },
  { date: "2026-07-25", high: 31.2, low: 20.7, description: "sunny" },
  { date: "2026-07-26", high: 19.4, low: 12.0 },
];

console.log(summarise(berlin, week));

// Now try breaking it and watch the editor catch you:
// summarise(berlin, "not an array");          // Error
// summarise({ name: "Berlin" }, week);        // Error: missing fields
// let s: Status = "done";                      // Error: not a valid status
```

Uncomment the three lines at the bottom one at a time. Each is a bug that, in plain JavaScript, would have reached a user as a broken screen. In TypeScript it is a red underline you fix in seconds. That is the day-to-day feel of the language: a strict, tireless reviewer sitting beside you.

## Common mistakes

**Reaching for `any` when TypeScript complains** — it silences the error without fixing the problem, and gives up the safety you added the types for. Describe the real shape instead, or use `unknown` and check it.

**Fighting the compiler instead of reading it** — TypeScript errors are wordy but precise; the fix is almost always in the message. Read to the end before guessing.

**Annotating everything** — you do not need `: string` on every obvious variable; let inference do it. Annotate function boundaries and data shapes.

**Forgetting optional (`?`) fields exist** — if an interface field is optional, the compiler makes you check it. That is not the tool being annoying; it is catching a real "what if it's missing" bug.

## Resources

- **Written — [The TypeScript Handbook: The Basics](https://www.typescriptlang.org/docs/handbook/2/basic-types.html)**. The official, authoritative introduction, kept current with the language. Chosen because it is precise and short, and the accompanying Playground lets you try every example live.
- **Video — [Learn TypeScript — Full Course for Beginners (freeCodeCamp)](https://www.youtube.com/watch?v=SpwzRDUQ1GI)**. A complete from-scratch course covering types, interfaces and unions. Chosen because it moves at a beginner's pace and connects each feature to the JavaScript problem it solves, which suits a designer strengthening the language.

## Exercise

Type a real slice of your weather app in the TypeScript Playground.

Acceptance criteria — you are done when:

- [ ] You have written an `interface` describing an API response object with at least four fields, including one optional (`?`) field.
- [ ] You have a `type` union describing the possible UI states of your app (at least three), and the compiler rejects an invalid state.
- [ ] You have a function with typed parameters and a typed return value, and the editor flags an error when you call it with the wrong argument type.
- [ ] You handled the optional field correctly (checked it before using it) so the compiler is satisfied with no `any` anywhere in your code.
- [ ] You can explain, in one sentence, the difference between `any` and `unknown`.

## By now you should be able to

- [ ] Say what TypeScript is in one sentence, and why moving errors to compile time matters.
- [ ] Annotate variables and function signatures with basic types.
- [ ] Describe an object's shape with an `interface`, including optional fields.
- [ ] Model a set of states with a union type.
- [ ] Read a TypeScript error and fix it without resorting to `any`.

## My notes

*Fill these in by hand as you go.*

- **Date learned:**
- **What clicked:**
- **Still unclear:**
