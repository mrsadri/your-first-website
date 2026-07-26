# Skill 04: Accessibility and WCAG in practice

Phase 1 · Front-end foundations, properly. Prerequisite: [Skill 03, CSS variables and tokens](03-css-variables-and-tokens.md). Next: [Skill 05, Git and GitHub for teams](05-git-and-github-for-teams.md).

Accessibility is the skill where a product designer can arrive already better than most engineers, because you already think about the person using the thing. What you may not have is the vocabulary and the code, and that gap is exactly what employers are paying for. This is one of the most consistently required skills across every role reviewed.

## Why this matters for a product designer

Amazon's Design Technologist posting requires "Understanding of WCAG AA standards and accessibility fluency" and "Experience building work to high accessibility standards." Stripe's design-engineer requirements cite WCAG. There are entire job titles — UX Accessibility Engineer — built around this one skill, on Indeed and across higher education. It is also, increasingly, a legal requirement: many organisations must meet WCAG 2.1 AA, and failing to is a liability.

For a designer specifically, accessibility is where your instincts convert directly into hireable engineering. You already care whether a control is obvious, whether contrast is sufficient, whether an error is clear. This skill teaches you to guarantee those things in code and to measure them against a standard, so "it feels usable" becomes "it meets AA, and here is the audit."

## What WCAG actually is

**WCAG** — the Web Content Accessibility Guidelines — is the international standard for accessible web content. You do not need to memorise it. You need to know its shape.

It is organised under four principles, remembered as **POUR**:

- **Perceivable** — people can perceive the content. (Contrast, text alternatives for images, captions.)
- **Operable** — people can operate the interface. (Everything works by keyboard, not just mouse; nothing flashes dangerously.)
- **Understandable** — people can understand it. (Clear labels, predictable behaviour, helpful errors.)
- **Robust** — it works with assistive technology. (Valid, semantic HTML that screen readers can interpret.)

Each guideline has success criteria rated **A**, **AA** or **AAA**. **AA is the real-world target** — it is what "WCAG AA" in a job posting means, and what most legal requirements reference. Aim for AA.

## Semantic HTML: 80% of accessibility, for free

The single highest-leverage accessibility practice is using the right HTML element for the job. This is called **semantic HTML**, and you already met it in Phase 0 when the tutorial insisted on a real `<label>` and a real `<button>`.

A screen reader — software that reads the page aloud for a blind user — builds its understanding from the *elements*, not the appearance. A `<button>` is announced as a button and is focusable and clickable by keyboard automatically. A `<div>` styled to look like a button is announced as nothing, and a keyboard user cannot reach it. The visual result is identical; the experience for a disabled user is the difference between usable and impossible.

The rules that cover most cases:

- Use `<button>` for actions, `<a href>` for navigation. Never a clickable `<div>`.
- Use headings (`<h1>`–`<h6>`) in order, to convey structure. Screen reader users navigate by heading. Do not skip levels for visual size — that is what CSS is for.
- Use `<label for="...">` tied to every form input. (Phase 0 Chapter 2 taught this.)
- Use landmarks: `<header>`, `<nav>`, `<main>`, `<footer>`. They let assistive tech jump between regions. This site uses `<main id="content">` and a skip link for exactly this reason.
- Give every meaningful image an `alt` attribute describing it. Decorative images get `alt=""` so they are skipped.

Get this right and you have done most of the work before touching anything more advanced.

## Keyboard and focus

Many people cannot use a mouse — through motor disability, or because they use a screen reader, or simply preference. Everything must work by keyboard.

Two things to guarantee:

**Everything interactive is reachable and operable by keyboard.** If you only ever use semantic elements (`<button>`, `<a>`, `<input>`), you get this automatically. The moment you fake a control with a `<div>`, you lose it and have to rebuild focusability and key handling by hand — which is the real reason "just use a button" is such common advice.

**Focus is always visible.** When you Tab through a page, the currently focused element must have a visible outline, so a keyboard user can see where they are. Browsers provide one by default; the cardinal sin is removing it with `outline: none` and adding nothing back. If you restyle focus, use `:focus-visible` and provide a clear ring — as the tutorial's stylesheet does:

```css
a:focus-visible,
button:focus-visible,
input:focus-visible {
  outline: 3px solid var(--focus-ring);
  outline-offset: 2px;
}
```

## Colour and contrast

Text must have enough contrast against its background to be readable. WCAG AA requires a contrast ratio of at least **4.5:1** for normal text, and **3:1** for large text (roughly 24px, or 19px bold). This is a hard number, and it is easy to check — Figma's contrast plugins, browser DevTools, and sites like the WebAIM contrast checker all give you the ratio.

The second rule: **colour must never be the only signal.** A form field that turns red to show an error is invisible to a colour-blind user and to a screen reader. Pair every colour signal with text or an icon: red border *and* an error message. You already design this way; now you know the rule that requires it.

## ARIA, and announcing dynamic changes

Sometimes semantic HTML is not enough — usually when JavaScript changes the page after load. **ARIA** (Accessible Rich Internet Applications) is a set of extra attributes that describe state and changes to assistive technology. The first rule of ARIA is *use as little as possible* — a real `<button>` beats `role="button"` every time. But two patterns are worth knowing now.

**`aria-label`** gives an accessible name to a control whose visible text is not enough — an icon-only button:

```html
<button aria-label="Close dialog">✕</button>
```

**`aria-live`** announces content that changes dynamically. This is the exact gap Phase 0 Chapter 9 flagged: your weather app's status messages ("Loading…", "City not found") change silently, so a screen reader user never hears them. The fix:

```html
<p id="status" aria-live="polite"></p>
```

`aria-live="polite"` tells the screen reader "when the text inside here changes, read the new text out, at the next natural pause." Now your loading and error states are announced. This single attribute closes a real accessibility hole in the app you already built.

## A worked example

An accessible search-and-status component — the pattern from your weather app, done to AA. Save as `a11y.html`.

```html
<!DOCTYPE html>
<html lang="en">
  <head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Accessible search</title>
    <style>
      body { font-family: system-ui, sans-serif; margin: 40px; color: #1c2b33; }
      .field { display: flex; flex-direction: column; gap: 4px; max-width: 320px; }
      input { padding: 10px; font-size: 16px; border: 1px solid #5b7280; border-radius: 6px; }
      button { padding: 10px 16px; font-size: 16px; border: none; border-radius: 6px;
               background: #0b6b8f; color: #fff; cursor: pointer; }
      button:focus-visible, input:focus-visible {
        outline: 3px solid #0b6b8f; outline-offset: 2px;
      }
      /* error uses colour AND text, never colour alone */
      .error { color: #a11b1b; }
    </style>
  </head>
  <body>
    <main>
      <h1>City weather</h1>

      <div class="field">
        <label for="city">City</label>
        <input id="city" type="text" placeholder="Berlin">
      </div>

      <button type="button" id="go">Show forecast</button>

      <!-- status changes are announced to screen readers -->
      <p id="status" aria-live="polite" role="status"></p>
    </main>

    <script>
      const status = document.getElementById("status");
      const input = document.getElementById("city");
      document.getElementById("go").addEventListener("click", () => {
        if (input.value.trim() === "") {
          status.textContent = "Please enter a city name.";
          status.className = "error";
          return;
        }
        status.className = "";
        status.textContent = "Loading forecast…";   // announced politely
      });
    </script>
  </body>
</html>
```

What makes it accessible: a real `<label>` tied to the input; a real `<button>`; a visible focus ring via `:focus-visible`; the error conveyed as *text* (colour is only reinforcement); and `aria-live="polite"` so the status is spoken aloud when it changes. Tab through it with the mouse untouched — every control is reachable, and you can see where focus is.

## Common mistakes

**`outline: none` on focus** — the most common accessibility failure on the web. Never remove the focus outline without replacing it with a visible `:focus-visible` style.

**Clickable `<div>`s** — not keyboard-reachable, not announced. Use `<button>`.

**Icon buttons with no accessible name** — a `✕` button reads as nothing. Add `aria-label`.

**Contrast that looks fine to you** — check the ratio; do not trust your eyes, especially in dark mode where thin light text often fails.

**Placeholder used as the only label** — placeholder text disappears when typing and is poorly announced. Always pair with a real `<label>`.

## Resources

- **Written — [web.dev: Learn Accessibility](https://web.dev/learn/accessibility)**. A free, structured course from the Chrome team covering semantics, focus, ARIA and testing. Chosen because it is task-based and current, and it teaches the *why* behind each rule rather than a checklist to game.
- **Video — [Learn Accessibility — Full a11y Tutorial (freeCodeCamp)](https://www.youtube.com/watch?v=e2nkq3h1P68)**. A complete walkthrough that has you write accessible HTML by fixing real problems. Chosen because it is hands-on and covers keyboard, ARIA and screen-reader behaviour end to end.

## Exercise

Audit and fix your Phase 0 weather app (or any page you have built) for WCAG AA.

Acceptance criteria — you are done when:

- [ ] Every interactive element is a semantic element (`<button>`, `<a>`, `<input>`) and is reachable and operable using only the Tab and Enter keys — verify with the mouse untouched.
- [ ] A visible focus indicator is present on every focusable element (never `outline: none` with no replacement).
- [ ] Every form input has an associated `<label>`; every icon-only control has an `aria-label`.
- [ ] The status/error area uses `aria-live` so its changes are announced, and errors are conveyed with text, not colour alone.
- [ ] All text meets 4.5:1 contrast (3:1 for large text) in both light and dark themes — checked with a contrast tool, not by eye.
- [ ] Running the browser's built-in accessibility audit (Lighthouse or the axe DevTools extension) reports no critical violations.

## By now you should be able to

- [ ] State the four POUR principles and say that AA is the target.
- [ ] Explain why semantic HTML is the foundation of accessibility.
- [ ] Guarantee keyboard operability and visible focus.
- [ ] Check colour contrast against the AA numbers.
- [ ] Use `aria-label` and `aria-live` correctly, and know to use ARIA sparingly.

## My notes

*Fill these in by hand as you go.*

- **Date learned:**
- **What clicked:**
- **Still unclear:**
