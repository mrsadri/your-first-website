# Skill 14: Motion and micro-interactions

Phase 4 · Design systems and production craft. Prerequisite: [Skill 13, Component libraries with Storybook](13-component-library-storybook.md). Next: [Skill 15, Testing components](15-testing-components.md).

Motion is where a good interface becomes a *felt* one — the small movements that tell a user what happened, where something came from, and where it went. As a designer you already know when motion helps and when it distracts. This skill gives you the code to build the motion you already know how to design.

A note on evidence, kept honest as this curriculum promises: motion appears in postings more narrowly than React or accessibility. Cursor asks for "CSS, and animations"; the daily.dev stack cites Framer Motion (for Airbnb). It is real, and it is a differentiator, but it is craft that sharpens a strong candidate rather than a universal gate. Treat it that way — learn it well, do not over-invest before the fundamentals are solid.

## Why this matters for a product designer

Cursor's Design Engineer role explicitly lists animations alongside React and CSS; their whole pitch is prototyping polished interfaces fast. Motion is one of the clearest places a designer-who-codes visibly outperforms an engineer-who-doesn't-design: engineers frequently ship motion that is too slow, too bouncy, or applied to the wrong thing. You know that a menu should open in 150–200ms, that easing should feel like deceleration, that a loading skeleton reassures where a spinner nags. Being able to *implement* that judgement, not just spec it, is a distinguishing skill in exactly the roles this site targets.

## Two tools, two jobs

Motion on the web comes from two places, and knowing which to reach for is half the skill.

- **CSS transitions and animations** handle the majority of interface motion: hovers, focus, a panel sliding in, a colour fading. They are built into the browser, need no library, and are performant. Reach for CSS first, always.
- **Framer Motion** (a React library, now published as `motion`) handles what CSS struggles with: motion tied to React state, elements animating as they mount and unmount, gesture-driven movement, and coordinated sequences. Reach for it when CSS gets awkward.

Most real work is CSS. Framer Motion is the specialist tool for the harder 20%.

## CSS transitions

A **transition** animates a property smoothly from one value to another when it changes. You saw one in Phase 0 — the skip link that slides into view on focus. The pattern is: declare what to transition, then change the value.

```css
.button {
  background: var(--color-action);
  transition: background 150ms ease-out, transform 150ms ease-out;
}
.button:hover {
  background: var(--color-action-hover);
  transform: translateY(-1px);
}
```

`transition: background 150ms ease-out` says "when `background` changes, animate it over 150 milliseconds with an ease-out curve." On hover, the background and position change, and because of the transition, they *glide* rather than snap. Three things carry your design judgement:

- **Duration.** Interface motion lives in roughly 120–300ms. Faster feels instant (good for hovers); slower feels sluggish. You already have this calibration from prototyping.
- **Easing.** `ease-out` (fast then slowing) is the workhorse for things entering or responding — it feels like physical deceleration. `ease-in-out` suits things moving between two on-screen positions. Linear almost always feels robotic; avoid it except for spinners.
- **What you animate.** `transform` (move, scale, rotate) and `opacity` are cheap for the browser and stay smooth. Animating `width`, `height`, `top` or `margin` can stutter. Prefer `transform` and `opacity`.

## CSS keyframe animations

For motion that is not a simple A-to-B change — a looping spinner, a multi-step entrance — use `@keyframes`. You already have one in your weather app: the `fade-in` on the results.

```css
@keyframes fade-in {
  from { opacity: 0; transform: translateY(8px); }
  to   { opacity: 1; transform: translateY(0); }
}
.results { animation: fade-in 400ms ease-out; }
```

`@keyframes` names a sequence; `animation` applies it. This one fades the results in while lifting them 8px — a small, tasteful entrance. Keyframes can have steps in between (`0%`, `50%`, `100%`) and can loop (`infinite`), which is how you build a loading spinner or a pulsing skeleton.

## Respecting reduced motion

This is not optional polish; it is accessibility (Skill 04), and it is the mark of someone who ships motion responsibly. Some people experience motion sickness or vestibular disorders from interface animation, and their operating system exposes a "reduce motion" preference. Honour it:

```css
@media (prefers-reduced-motion: reduce) {
  * { animation: none !important; transition: none !important; }
}
```

Your Phase 0 stylesheet already does this for the fade-in. Every animation you add must have a reduced-motion answer — usually "turn it off, or make it a simple fade." Skipping this is the single most common way engineers get motion wrong, and getting it right marks you as someone who understands that motion is a design decision with human consequences.

## Framer Motion, briefly

When motion depends on React state — especially an element animating *as it enters or leaves the page* — CSS becomes painful, because the element is gone before CSS can animate it out. Framer Motion solves exactly this. You install it (`npm install motion`) and replace an element with its animated equivalent:

```tsx
import { motion, AnimatePresence } from "motion/react";

function Toast({ show, message }: { show: boolean; message: string }) {
  return (
    <AnimatePresence>
      {show && (
        <motion.div
          initial={{ opacity: 0, y: 20 }}   // start state
          animate={{ opacity: 1, y: 0 }}    // visible state
          exit={{ opacity: 0, y: 20 }}      // leave state
          transition={{ duration: 0.2, ease: "easeOut" }}
        >
          {message}
        </motion.div>
      )}
    </AnimatePresence>
  );
}
```

A `motion.div` is a normal `div` that animates between the states you describe as props: `initial`, `animate`, and — the thing CSS cannot easily do — `exit`, the animation played *as the element is removed*. `AnimatePresence` is what keeps the element alive long enough to animate out. This "animate in and out with state" is 90% of why teams reach for Framer Motion. The `initial`/`animate`/`exit` model is declarative, which will feel familiar after React: you describe the states, the library handles the frames.

## A worked example

An accessible, animated notification toast — CSS-free entrance and exit via Framer Motion, with reduced motion respected. In a Vite React-TS app with `motion` installed (`npm install motion`), `src/App.tsx`:

```tsx
import { useState } from "react";
import { motion, AnimatePresence, useReducedMotion } from "motion/react";

export default function App() {
  const [show, setShow] = useState(false);
  const reduce = useReducedMotion();   // true if the user asked for less motion

  // when reduced motion is on, fade only (no movement)
  const variants = reduce
    ? { initial: { opacity: 0 }, animate: { opacity: 1 }, exit: { opacity: 0 } }
    : { initial: { opacity: 0, y: 24 }, animate: { opacity: 1, y: 0 }, exit: { opacity: 0, y: 24 } };

  return (
    <main style={{ fontFamily: "system-ui", padding: 40 }}>
      <button onClick={() => setShow((s) => !s)}>
        {show ? "Hide" : "Show"} notification
      </button>

      <AnimatePresence>
        {show && (
          <motion.div
            role="status"
            initial={variants.initial}
            animate={variants.animate}
            exit={variants.exit}
            transition={{ duration: 0.2, ease: "easeOut" }}
            style={{
              marginTop: 16, padding: "12px 16px", borderRadius: 10,
              background: "#0b6b8f", color: "#fff", maxWidth: 320,
            }}
          >
            Forecast updated.
          </motion.div>
        )}
      </AnimatePresence>
    </main>
  );
}
```

Toggle it. The toast slides up as it appears and slides down as it leaves — the exit animation is the part plain CSS makes hard. Now turn on "Reduce motion" in your OS settings and toggle again: it only fades, no movement, because `useReducedMotion` swapped the variants. That last detail is the difference between motion that shows off and motion that respects the user — and it is exactly the judgement a designer brings that a checklist does not.

## Common mistakes

**Everything animates, so nothing means anything** — motion is a signal; overuse drowns the signal. Animate meaningful changes (something appearing, a state changing), not every element on the page.

**Animating `width`/`height`/`top` and getting jank** — use `transform` (`translate`, `scale`) and `opacity` for smooth motion.

**Durations too long** — 500ms+ feels slow on a UI control. Keep interface motion in the 120–300ms range unless you have a deliberate reason.

**No reduced-motion fallback** — an accessibility failure. Every animation needs a `prefers-reduced-motion` answer.

**Reaching for Framer Motion for a hover** — a library is overkill for what a two-line CSS transition does. Use CSS first; bring in Framer Motion for state-driven enter/exit and gestures.

## Resources

- **Written — [Motion (Framer Motion) documentation](https://motion.dev/docs/react-quick-start)** alongside [MDN: Using CSS transitions](https://developer.mozilla.org/en-US/docs/Web/CSS/CSS_transitions/Using_CSS_transitions). The two authoritative sources for the two tools. Chosen together because the skill is knowing which tool fits — MDN for the CSS you will use most, Motion's docs for the state-driven cases.
- **Video — [Framer Motion Tutorial – Master React Animations (Beginner to Advanced)](https://www.youtube.com/watch?v=JALCoY9MQg8)**. A full tour of Framer Motion from first animation to enter/exit and gestures. Chosen because it covers the `AnimatePresence` exit-animation pattern that is the main reason to use the library.

## Exercise

Add tasteful, accessible motion to a component from your Storybook or app.

Acceptance criteria — you are done when:

- [ ] At least one interaction (hover, focus, or a state change) uses a **CSS transition** with a considered duration (120–300ms) and appropriate easing.
- [ ] One element animates **in and out** with state — a toast, modal, menu, or expanding panel — using Framer Motion's `initial`/`animate`/`exit` with `AnimatePresence`.
- [ ] You animate only `transform` and `opacity` (no janky `width`/`top` animations).
- [ ] Every animation has a `prefers-reduced-motion` fallback (CSS media query and/or `useReducedMotion`), verified by toggling the OS setting.
- [ ] The motion reads as intentional and communicative, not decorative — you can say in one sentence what each animation tells the user.

## By now you should be able to

- [ ] Decide between a CSS transition, a CSS keyframe animation, and Framer Motion for a given need.
- [ ] Write a transition with sensible duration, easing, and animated properties.
- [ ] Animate an element's entrance and exit with Framer Motion and `AnimatePresence`.
- [ ] Always provide a reduced-motion fallback, and explain why.
- [ ] Judge when motion is helping versus distracting.

## My notes

*Fill these in by hand as you go.*

- **Date learned:**
- **What clicked:**
- **Still unclear:**
