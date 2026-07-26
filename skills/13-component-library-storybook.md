# Skill 13: Component libraries with Storybook

Phase 4 · Design systems and production craft. Prerequisite: [Skill 12, Design tokens — Figma to code](12-design-tokens-figma-to-code.md). Next: [Skill 14, Motion and micro-interactions](14-motion-and-microinteractions.md).

Storybook is where a design system stops being a Figma file and becomes a living, code-based library that a whole team builds from. If Skill 12 gave you shared tokens, Storybook is where you assemble those tokens into documented, reusable components — and it is the tool named most often when a job talks about maintaining a design system.

## Why this matters for a product designer

The UXPin Design System Engineer guide lists "Set up and maintain tools like Storybook" as a core responsibility. The daily.dev hiring stack lists Storybook as a valued skill. For the design-system-facing roles this curriculum targets, it is close to a signature tool.

Here is why it fits a designer so naturally. Storybook is, in effect, a code-based version of the component page you already build in Figma: every component, every variant, every state, laid out and documented so people can see what exists and how to use it. The difference is that Storybook's components are the *real, shipping* components, not a picture of them. When you own the Storybook, you own the bridge between the design system as designed and the design system as built — and you become the person who keeps them honest.

## What Storybook is

**Storybook** is a separate workshop that runs alongside your app and renders your components *in isolation* — one component at a time, outside any page, in every variant and state you define. You develop and document components there, then use them in your real app.

Two problems it solves, both of which you have felt as a designer:

**Isolation.** To work on a `Button`'s disabled state today, you might have to click through your app to the one screen where a disabled button appears. Storybook lets you view that exact state directly, with no navigation. You build the component in a clean room, seeing every variant side by side — precisely the way you lay out a component's variants on a Figma page.

**Documentation that cannot lie.** A design system's docs usually drift from the real components. Storybook's "docs" *are* the real components rendered live, with their real props. It cannot show a variant that does not exist, because it is running the actual code. It is the single source of truth for "what components do we have and how do they behave," which is exactly what a component library needs.

## Setting it up

Storybook installs into an existing React project (your Vite app from Phase 3) with one command, using the `npx` you learned in Skill 06:

```bash
npx storybook@latest init
```

It detects React and Vite, installs itself, adds a few example stories, and gives you a script to run it:

```bash
npm run storybook
```

That opens Storybook in your browser (usually `http://localhost:6006`), a sidebar of components on the left and the rendered component on the right. It runs separately from your app's `npm run dev`.

## Writing a story

A **story** is a single rendered example of a component in one specific state. You write stories in a file next to the component, named `ComponentName.stories.tsx`. Take the typed `Button` from Skill 11:

```tsx
// Button.stories.tsx
import type { Meta, StoryObj } from "@storybook/react";
import { Button } from "./Button";

// metadata: which component, and default controls
const meta: Meta<typeof Button> = {
  title: "Components/Button",
  component: Button,
};
export default meta;

type Story = StoryObj<typeof Button>;

// each export below is a story — one state of the component
export const Primary: Story = {
  args: { label: "Show forecast", variant: "primary", onClick: () => {} },
};

export const Secondary: Story = {
  args: { label: "Cancel", variant: "secondary", onClick: () => {} },
};

export const Disabled: Story = {
  args: { label: "Show forecast", variant: "primary", disabled: true, onClick: () => {} },
};
```

Read what this does. `meta` says "these stories are for `Button`, filed under Components/Button in the sidebar." Each named export is one **story** — one configuration of the component, defined by its `args` (which are just the component's props). Storybook renders each in the sidebar: Primary, Secondary, Disabled, side by side. You have documented three variants by writing their props three times. And because `args` are typed props (Skill 11), Storybook gives you interactive **controls** — sliders and dropdowns to change the props live in the browser — for free.

This is the moment your Phase 3 and Phase 4 work compounds: a typed component (Skill 11) whose props come from tokens (Skill 12), documented as stories here. The pieces were built to fit together.

## Stories as documentation and testing

Stories earn their keep in three ways at once, which is why the tool is so valued:

- **A component catalogue.** Anyone — designer, engineer, PM — can open Storybook and see every component and variant that exists, without reading code. This is the "living design system" the job descriptions mean.
- **A development environment.** You build a component by writing its stories first, then developing against them, seeing every state instantly. It is faster than building inside the app.
- **A testing surface.** Storybook can run accessibility checks on each story (the `axe` checks from Skill 04, via the a11y addon) and visual-regression tests, and Skill 15's tests can import stories directly. Documentation and testing from the same source.

## A worked example

A documented `Badge` component with its stories, tokenised and typed — the full small loop. In your Vite React-TS app with Storybook initialised:

`src/Badge.tsx`:

```tsx
interface BadgeProps {
  label: string;
  tone?: "neutral" | "success" | "warning";
}

const toneColor: Record<NonNullable<BadgeProps["tone"]>, string> = {
  neutral: "var(--color-surface, #e7edf0)",
  success: "#1f7a3d",
  warning: "#a15c1b",
};

export function Badge({ label, tone = "neutral" }: BadgeProps) {
  const isColored = tone !== "neutral";
  return (
    <span
      style={{
        display: "inline-block",
        padding: "2px 10px",
        borderRadius: 999,
        fontSize: 13,
        fontWeight: 600,
        background: toneColor[tone],
        color: isColored ? "#fff" : "#1c2b33",
      }}
    >
      {label}
    </span>
  );
}
```

`src/Badge.stories.tsx`:

```tsx
import type { Meta, StoryObj } from "@storybook/react";
import { Badge } from "./Badge";

const meta: Meta<typeof Badge> = {
  title: "Components/Badge",
  component: Badge,
  argTypes: {
    tone: { control: "select", options: ["neutral", "success", "warning"] },
  },
};
export default meta;

type Story = StoryObj<typeof Badge>;

export const Neutral: Story = { args: { label: "Draft", tone: "neutral" } };
export const Success: Story = { args: { label: "Published", tone: "success" } };
export const Warning: Story = { args: { label: "Needs review", tone: "warning" } };
```

Run `npm run storybook`. In the sidebar under Components/Badge you will see three stories, each rendering the badge in one tone, plus a `tone` dropdown control to switch between them live. You have built a real component and documented every variant of it — the same artefact you would produce as a Figma component page, except this one is the shipping code. Add the a11y addon and each story is also contrast-checked. That combination — real, documented, tested, in one place — is what makes Storybook the backbone of a design system.

## Common mistakes

**A story renders blank** — the component needs context (a theme provider, tokens, a router) that Storybook does not have. Add it in `.storybook/preview.tsx` as a global decorator, or import your tokens CSS there.

**Tokens/styles missing in Storybook** — Storybook does not automatically load your app's global CSS. Import your `tokens.css` / global stylesheet in `.storybook/preview.tsx` so components look right.

**One giant story with every variant crammed in** — defeats the point. One story per meaningful state, so each is independently viewable and testable.

**Stories drift from real props** — you hand-wrote `args` that no longer match the component. Because `args` are typed (Skill 11), TypeScript will flag the mismatch; heed it.

## Resources

- **Written — [Storybook: Get started](https://storybook.js.org/docs/get-started/install)** and the [Design Systems for Developers](https://storybook.js.org/tutorials/design-systems-for-developers/) tutorial. The official docs are clear and current; the tutorial is aimed squarely at building a design system. Chosen because they cover setup, stories, and the design-system workflow this skill is about, from the source.
- **Video — [Build and Document React Components With Storybook](https://www.youtube.com/watch?v=lWk5SntifCU)**. A practical walkthrough of adding Storybook to a React app and writing stories for real components. Chosen because it shows the isolation-and-documentation loop in action rather than just the install.

## Exercise

Add Storybook to your Phase 3 React app and document a small component set.

Acceptance criteria — you are done when:

- [ ] Storybook is installed and runs with `npm run storybook`.
- [ ] You have at least two components with a `.stories.tsx` file each, and each component has a story for **every** meaningful variant/state (e.g. all button variants plus disabled).
- [ ] Your design tokens / global styles (Skill 12) load in Storybook, so components render with the correct colours.
- [ ] Interactive **controls** appear for the components' props, and changing a control updates the rendered component live.
- [ ] (Stretch) The accessibility addon is installed and reports no violations on your stories.

## By now you should be able to

- [ ] Explain what Storybook is and the two problems (isolation, honest docs) it solves.
- [ ] Install Storybook into a React project and run it.
- [ ] Write a `.stories.tsx` file with `meta` and multiple stories driven by `args`.
- [ ] Describe how stories serve as catalogue, dev environment and test surface at once.
- [ ] Connect a Storybook to tokens and typed props from earlier skills.

## My notes

*Fill these in by hand as you go.*

- **Date learned:**
- **What clicked:**
- **Still unclear:**
