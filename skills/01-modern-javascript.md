# Skill 01: Modern JavaScript (ES6+)

Phase 1 · Front-end foundations, properly. Prerequisite: Phase 0, the weather tutorial. Next: [Skill 02, Modern CSS layout](02-modern-css-layout.md).

In Phase 0 you wrote JavaScript by copying it and watching it work. That is the right way to start, and it is not enough to build with. This is where you learn to write the language yourself: to look at a screen full of data and know how to reshape it, and to read modern code without every third line being a small mystery.

## Why this matters for a product designer

Every framework a Design Engineer job asks for is JavaScript underneath. React is JavaScript. The design-token tooling is JavaScript. The prototypes you will spin up in Cursor or v0 are JavaScript. If the language itself is shaky, everything built on top of it feels like magic you cannot debug, and you stay dependent on someone else to finish your ideas.

Concretely: when a developer sends you a pull request and says "I mapped over the response and filtered out the archived items," you want to read that as an ordinary English sentence, not a wall. When you prototype a settings panel and need to show only the toggles a user has permission for, `filter` is the tool, and knowing it is the difference between building the idea tonight and filing a ticket for it. This skill is what turns "I can read JavaScript" into "I can write JavaScript," which is the line most of these postings are actually drawing.

## Variables that mean what they say: `let` and `const`

You have seen `const` and `let` in the weather app. Here is the rule, stated once, properly.

Use `const` by default. It declares a value that will not be reassigned. Use `let` only when the value genuinely changes over time, like a counter in a loop. There is an older keyword, `var`, which you will see in tutorials from before 2016. Avoid it; it has confusing scoping rules that `let` and `const` were designed to fix.

```js
const city = "Berlin";     // will not be reassigned
let count = 0;             // will change
count = count + 1;         // fine, because it is `let`
```

"Reassigned" is precise. `const` stops you pointing the name at a new value. It does *not* freeze the contents of an object or array:

```js
const days = ["Mon", "Tue"];
days.push("Wed");          // allowed — the array's contents changed
days = ["Fri"];            // error — you tried to reassign `days` itself
```

This trips people up once, and then never again. `const` protects the label, not the thing the label is stuck to.

## Arrow functions

You wrote functions in Phase 0 with the `function` keyword. There is a shorter form you will see everywhere in React and modern code, called an **arrow function**:

```js
// the long form you already know
function double(n) {
  return n * 2;
}

// the same thing, as an arrow function
const double = (n) => {
  return n * 2;
};

// and shorter still: one expression, returned automatically
const double = (n) => n * 2;
```

All three do the same thing. The last one drops the `return` and the braces because the whole body is a single expression whose value is returned. This matters because array methods, which are next, expect you to hand them a small function, and the short arrow form is how everyone writes those.

## Template literals

String-building in Phase 0 used `+` to glue pieces together, which gets ugly fast. **Template literals** use backticks and let you drop values straight into the text with `${...}`:

```js
const name = "Berlin";
const high = 25;

// the old way
const line = name + ": " + high + "°";

// template literal
const line = `${name}: ${high}°`;
```

The backtick version reads like the sentence it produces. It also spans multiple lines without any special syntax, which is why generating chunks of HTML as text becomes far more pleasant than the `+=` you used in the weather app.

## Array methods: `map`, `filter`, `reduce`

This is the heart of the skill. Most real front-end work is taking a list of data and turning it into a different list, or into a single value, or into HTML. Three methods cover almost all of it. Each one takes a function and runs it against every item in the array. None of them changes the original array; each returns a new result. That "returns a new thing rather than mutating the old one" habit is central to how React works, so learning it here pays off twice.

**`map`** transforms every item, giving back a new array of the same length.

```js
const temps = [24.8, 26.1, 22.4];
const rounded = temps.map((t) => Math.round(t));
// rounded is [25, 26, 22]; temps is unchanged
```

Read it as: "for each `t` in `temps`, give me `Math.round(t)`." In the weather app you did this with a `for` loop and manual index-counting. `map` says the same thing with less room for mistakes.

**`filter`** keeps only the items that pass a test, giving back a shorter (or equal) array.

```js
const temps = [24, 8, 31, 15];
const warm = temps.filter((t) => t >= 20);
// warm is [24, 31]
```

The function you pass returns `true` or `false`. Items that return `true` are kept.

**`reduce`** boils a whole array down to one value — a sum, an average, a single object. It is the one people find hardest, so go slowly.

```js
const temps = [24, 8, 31, 15];
const total = temps.reduce((runningTotal, t) => runningTotal + t, 0);
// total is 78
```

`reduce` takes two arguments: the function, and a starting value (here `0`). The function receives the running result so far and the current item, and returns the new running result. It starts at `0`, adds `24` (24), adds `8` (32), adds `31` (63), adds `15` (78). Once you see it as "carry a total along the line," it stops being frightening.

The real power is chaining them, because each returns an array the next can work on:

```js
const average =
  temps.filter((t) => t >= 0)            // drop bad readings
       .map((t) => t * 9 / 5 + 32)       // to Fahrenheit
       .reduce((sum, t, _, arr) => sum + t / arr.length, 0);
```

## Destructuring

**Destructuring** pulls values out of an object or array into named variables in one line. You will see it constantly in React.

```js
const place = { name: "Berlin", country: "Germany", latitude: 52.52 };

// the long way
const name = place.name;
const country = place.country;

// destructuring — same result, one line
const { name, country } = place;
```

The names in the braces must match the object's keys. Arrays destructure by position instead:

```js
const [first, second] = ["Mon", "Tue"];
// first is "Mon", second is "Tue"
```

## Modules: `import` and `export`

Phase 0 kept everything in one `script.js`. Real projects split code across files and pull the pieces together with **modules**. One file *exports* something; another *imports* it.

```js
// format.js
export function formatDay(dateText) {
  const date = new Date(dateText + "T12:00:00");
  return date.toLocaleDateString("en-US", { weekday: "short" });
}
```

```js
// app.js
import { formatDay } from "./format.js";
console.log(formatDay("2026-07-24")); // "Fri"
```

This is the mechanism React, TypeScript and every tool from Skill 06 onward rely on. You do not need to master it deeply yet; recognise it, and know that `import { thing } from "./file.js"` means "bring `thing` in from over there."

## A worked example

Here is a complete, runnable script that takes raw forecast data and produces a small summary, using everything above. Save it as `weather-summary.js` and run it with Node (Skill 06) or paste it into your browser's Console.

```js
const forecast = [
  { day: "Mon", high: 24.8, low: 14.1 },
  { day: "Tue", high: 26.1, low: 15.6 },
  { day: "Wed", high: 19.4, low: 12.0 },
  { day: "Thu", high: 31.2, low: 20.7 },
  { day: "Fri", high: 22.4, low: 13.3 },
];

// 1. Round every high into a clean list of strings — map + template literal
const highs = forecast.map((d) => `${d.day}: ${Math.round(d.high)}°`);
console.log(highs);
// ["Mon: 25°", "Tue: 26°", "Wed: 19°", "Thu: 31°", "Fri: 22°"]

// 2. Which days will be hot? — filter + destructuring
const hotDays = forecast
  .filter((d) => d.high >= 25)
  .map(({ day }) => day);
console.log(hotDays);
// ["Tue", "Thu"]

// 3. Average high across the week — reduce
const averageHigh =
  forecast.reduce((sum, d) => sum + d.high, 0) / forecast.length;
console.log(`Average high: ${Math.round(averageHigh)}°`);
// "Average high: 25°"
```

Notice there is not a single `for` loop or manual index. Each step reads as a sentence describing the transformation. That is the goal: code that states what it does.

## Common mistakes

**`Cannot read properties of undefined`** — you destructured a key that does not exist, usually a typo (`{ latitde }`). The key names must match exactly.

**`map` gives an array of `undefined`** — your arrow function has braces but no `return`. `(t) => { t * 2 }` runs the maths and returns nothing. Either add `return`, or drop the braces: `(t) => t * 2`.

**`reduce` returns `NaN`** — you forgot the starting value (the `0` at the end), so it began with an object or string and tried to do arithmetic on it.

**Reassigning a `const`** — `Assignment to constant variable`. That value needs `let`, or you meant to change the object's contents rather than the variable.

## Resources

- **Written — [The Modern JavaScript Tutorial (javascript.info)](https://javascript.info/)**. The clearest free reference for the language as it is actually written today; work through the "JavaScript Fundamentals" and "Objects" chapters. Chosen because it explains *why*, not just syntax, which suits someone who wants to understand rather than memorise.
- **Video — [ES6 Tutorial: Learn Modern JavaScript in 1 Hour](https://www.youtube.com/watch?v=NCwa_xi0Uuc)**. A single focused hour on exactly the ES6+ features above. Chosen because it covers `let`/`const`, arrows, template literals, destructuring and array methods in one sitting, at the level this skill needs.

## Exercise

Take the `forecast` array from the worked example and, in a new file, produce all of the following. Do not use a `for` loop anywhere.

Acceptance criteria — you are done when:

- [ ] You can log an array of strings like `"Thu is the hottest day at 31°"` for the single warmest day (hint: sort or reduce to find it).
- [ ] You can log the number of days where the low drops below 14, using `filter` and `.length`.
- [ ] You can log the average low for the week, rounded, using `reduce`.
- [ ] Every transformation uses `map`, `filter` or `reduce`, and none of them mutates the original `forecast` array (check by logging `forecast` at the end — it should be unchanged).
- [ ] You use destructuring in at least one arrow function, e.g. `({ day, low }) => ...`.

## By now you should be able to

- [ ] Choose `const` or `let` correctly, and explain what `const` does and does not protect.
- [ ] Write an arrow function in both the block form and the short expression form.
- [ ] Build strings with template literals instead of `+`.
- [ ] Reach for `map`, `filter` or `reduce` by name when reshaping a list.
- [ ] Destructure values out of an object and an array.
- [ ] Recognise `import`/`export` and say what they do.

## My notes

*Fill these in by hand as you go.*

- **Date learned:**
- **What clicked:**
- **Still unclear:**
