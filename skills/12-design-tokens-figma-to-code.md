# Skill 12: Design tokens end to end — Figma Variables to code

Phase 4 · Design systems and production craft. Prerequisite: [Skill 11, React with TypeScript](11-react-with-typescript.md), and [Skill 03, CSS variables and tokens](03-css-variables-and-tokens.md). Next: [Skill 13, Component libraries with Storybook](13-component-library-storybook.md).

This is the skill the whole curriculum has been pointing at. It is where your two halves meet: the designer who defines tokens in Figma, and the engineer who consumes them in code. The daily.dev hiring guide calls this "the translation layer between design and engineering," and says employers value people who understand it "more than tool proficiency alone." You are about to become that person.

## Why this matters for a product designer

The daily.dev stack lists "design token workflows" as a core Design Engineer skill and names tokens explicitly as the translation layer. Figma's Design Engineer-adjacent postings list "Variables." Amazon asks for "using Figma to translate designs to websites." These are all describing the same competency from different angles: keeping design and code in sync through a shared token system.

Almost nobody does this well, and that is the opportunity. Most teams have a Figma file and a codebase that drift apart — the blue in Figma is not quite the blue in production, the spacing is close but not exact, and every handoff re-litigates it. A person who can define tokens once and flow them to both Figma and code, so there is genuinely one source of truth, removes that entire friction. For a designer, this is the highest-leverage engineering skill you can own, because it is built on the design-system thinking you already have.

## The concept: one decision, two homes

You have met tokens twice already. In Skill 03 you built them in CSS (`--color-action`). In your years of Figma work you built them as Styles and Variables. The insight of this skill is that these should be *the same tokens* — one set of decisions, expressed in two places, kept in sync.

A design token is a named design decision at its most abstract: not "`#0b6b8f`" but "`color-action`," which *happens* to be that blue today. Because it is named and abstract, it can live anywhere — in a Figma Variable, in a CSS custom property, in a JavaScript object, in an iOS colour asset — and mean the same thing. The token is the decision; the platforms are just where it is spent.

There is even an emerging open standard for this — the **Design Tokens Community Group (DTCG)** format — a JSON shape for tokens that tools across the industry are adopting so a token file can move between Figma and code without translation. You do not need to master the spec; know it exists, because it is why "design tokens" is becoming a portable, tool-agnostic skill rather than a per-tool trick.

## Figma Variables: the design home

Modern Figma has **Variables** — named values (colours, numbers, strings, booleans) organised into collections, with **modes** (e.g. Light and Dark) so one variable holds different values per mode. If you have used them, you already have the design half. The structure mirrors Skill 03 exactly:

- **Primitive variables** — the raw palette: `blue/500`, `grey/100`. Figma lets you group these with slashes into a tidy hierarchy.
- **Semantic variables** — roles that *alias* the primitives: `color/action` → `blue/500`, `color/surface` → `grey/100`. Figma's alias feature is the visual equivalent of `var(--blue-500)`.
- **Modes** — Light and Dark modes on the semantic collection redefine the roles, exactly as your `@media (prefers-color-scheme: dark)` block redefined the semantic CSS tokens.

The parallel is not a coincidence. Figma Variables and CSS custom properties were designed around the same mental model, which is what makes the translation clean.

## The code home, and getting from one to the other

The code side is Skill 03: CSS custom properties (for styling) and, often, a TypeScript object (so components and logic can read tokens too).

```ts
// tokens.ts — tokens as typed data, importable anywhere
export const tokens = {
  color: {
    action: "var(--color-action)",
    surface: "var(--color-surface)",
    text: "var(--color-text)",
  },
  space: { sm: "8px", md: "16px", lg: "24px" },
} as const;
```

There are three honest ways to keep Figma and code in sync, in rising order of automation. Know all three; a job might use any of them.

**1. Manual mirroring.** You maintain both by hand, keeping the names identical. Tedious but perfectly valid for a small system, and the right place to start because it teaches you the mapping. This is what your Phase 0 site effectively does — the CSS tokens mirror a design intent.

**2. Export from Figma, import to code.** Figma can export Variables to JSON (via the API or a plugin), and a small script — or a tool like **Style Dictionary** — transforms that JSON into CSS custom properties, a TypeScript file, iOS assets, whatever you need. This is the common professional setup: designers change Variables in Figma, an export produces token files, and a pull request updates the code. **Style Dictionary** is the tool to know by name here — it takes one token source and generates platform-specific outputs.

**3. A token pipeline.** For large orgs, the export runs automatically and opens the PR itself. This is out of scope to build now, but it is the shape the mature version takes: change a token in Figma, and a bot proposes the code change.

The skill is not any one tool. It is understanding the *flow*: a decision named in Figma becomes the same named value in code, by one of these routes, so nothing is retyped and nothing drifts.

## A worked example

A complete, tiny token pipeline you can run by hand — from a Figma-style token export (JSON) to working CSS and TypeScript. This is exactly what Style Dictionary automates; doing it manually once shows you what the tool is doing.

Imagine you exported this from Figma Variables (DTCG-flavoured JSON):

```json
{
  "color": {
    "blue-500": { "value": "#0b6b8f" },
    "grey-100": { "value": "#f2f5f7" },
    "grey-900": { "value": "#1c2b33" },
    "action":   { "value": "{color.blue-500}" },
    "surface":  { "value": "{color.grey-100}" },
    "text":     { "value": "{color.grey-900}" }
  }
}
```

A short Node script (Skill 06) turns it into CSS custom properties:

```js
// build-tokens.mjs — run with: node build-tokens.mjs
import { readFileSync, writeFileSync } from "fs";

const tokens = JSON.parse(readFileSync("tokens.json", "utf8")).color;

// resolve {aliases} to their referenced value
function resolve(value) {
  const match = value.match(/^\{color\.(.+)\}$/);
  return match ? tokens[match[1]].value : value;
}

const lines = Object.entries(tokens).map(
  ([name, t]) => `  --color-${name}: ${resolve(t.value)};`
);

const css = `:root {\n${lines.join("\n")}\n}\n`;
writeFileSync("tokens.css", css);
console.log(css);
```

Running it produces `tokens.css`:

```css
:root {
  --color-blue-500: #0b6b8f;
  --color-grey-100: #f2f5f7;
  --color-grey-900: #1c2b33;
  --color-action: #0b6b8f;
  --color-surface: #f2f5f7;
  --color-text: #1c2b33;
}
```

Now your React components (Skill 11) reference `var(--color-action)` and never a hex code. When a designer changes `action` in Figma to point at a different blue, the export changes one line of JSON, the script regenerates `tokens.css`, and every component updates — with no component code touched. That is the entire value of the pipeline, demonstrated end to end: the designer's decision propagates to production without a single hand-copied hex value. Swap this hand-written script for **Style Dictionary** and you have the professional version, which additionally emits iOS, Android and JavaScript outputs from the same JSON.

## Common mistakes

**Tokens drift because names differ** — Figma calls it `action` and CSS calls it `primary`. Keep names identical across Figma and code; the whole system depends on the name being the shared key.

**Only primitives are shared, not semantics** — you export raw colours but re-decide the roles in code. Export the semantic layer too, so "what the colour is *for*" lives in one place.

**Treating it as a one-time export** — you export once, then edit code directly, and they drift again within a week. The value is in the repeatable flow, not the first export.

**Over-engineering on day one** — building an automated pipeline before you have ten tokens. Start with manual mirroring or a simple export; automate when the manual step actually hurts.

## Resources

- **Written — [Figma: Guide to variables](https://help.figma.com/hc/en-us/articles/15339657135383-Guide-to-variables-in-Figma)** paired with the [Design Tokens Community Group format](https://tr.designtokens.org/format/). The first is the authoritative source on the Figma side; the second is the emerging cross-tool standard. Chosen together because they cover both ends of the translation layer this skill is about.
- **Video — [Ultimate Guide to Figma Variables and Design Tokens](https://www.youtube.com/watch?v=r4t5FlcRPg8)**. A thorough walk through building a primitive/semantic variable system with modes in Figma. Chosen because it shows the design side at the structural level that maps cleanly onto the CSS you already know.

## Exercise

Build a small end-to-end token flow for your weather app or a component set.

Acceptance criteria — you are done when:

- [ ] You have a token source — a Figma Variables collection with primitive and semantic tokens and a Light/Dark mode, *or* a JSON file structured like the worked example.
- [ ] The tokens exist in code as CSS custom properties with names identical to the source, in a two-tier (primitive → semantic) structure.
- [ ] At least one React component references only semantic tokens (`var(--color-action)`), never raw values.
- [ ] Changing one token at the source (or in the JSON) and re-generating updates the rendered component with no change to component code.
- [ ] You can explain the three sync approaches and name Style Dictionary as the tool that automates approach 2.

## By now you should be able to

- [ ] Explain design tokens as decisions that live in two homes, kept in sync.
- [ ] Map Figma Variables (primitive/semantic/modes) onto CSS custom properties one-to-one.
- [ ] Describe the flow from a Figma export to code tokens, and name Style Dictionary and the DTCG format.
- [ ] Articulate why this is a designer's highest-leverage engineering skill.

## My notes

*Fill these in by hand as you go.*

- **Date learned:**
- **What clicked:**
- **Still unclear:**
