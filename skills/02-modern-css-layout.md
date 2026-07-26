# Skill 02: Modern CSS — Flexbox, Grid and responsive layout

Phase 1 · Front-end foundations, properly. Prerequisite: [Skill 01, Modern JavaScript](01-modern-javascript.md). Next: [Skill 03, CSS variables and tokens](03-css-variables-and-tokens.md).

You already have the strongest possible head start on this skill, because you have spent years deciding how things should be arranged on a screen. What you have not done is *tell a browser to do it in code*, reliably, so that it holds together at every screen size. That is what Flexbox, Grid and responsive design give you, and it is the single most visible proof to a hiring manager that a designer can actually build.

## Why this matters for a product designer

Amazon's Design Technologist posting asks for "Responsive/Adaptive Design." Aggregated UX Engineer listings ask for "CSS, SCSS, and SASS" to build "responsive, maintainable" interfaces, mobile-first. This is not a nice-to-have; it is the daily work of the role. Every layout you have ever drawn in Figma — a card grid, a sidebar, a toolbar, a settings form — is a Flexbox or Grid problem in code.

Here is the concrete payoff. When you hand a developer a Figma frame today, you are trusting them to interpret your spacing and wrapping intentions. When you can write the layout yourself, you close the handoff gap that the Vercel and Cursor postings are explicitly hiring to remove ("equally comfortable in Figma and your code editor"). You stop describing layouts and start delivering them.

## The one idea underneath everything: the box

Every element the browser draws is a rectangular box. Layout is the art of arranging boxes. There are two modern systems for arranging them, and they are not rivals — they solve different shapes of problem:

- **Flexbox** arranges boxes in **one direction**: a row, or a column. Reach for it when you are laying things out along a line — a navigation bar, a row of buttons, an input next to a button.
- **Grid** arranges boxes in **two directions at once**: rows *and* columns. Reach for it when you are laying out a true grid — a gallery of cards, a page with a sidebar and a main area, a dashboard.

A good rule: if you can describe the layout as "these things in a line," use Flexbox. If you have to say "rows and columns," use Grid. Most real pages use both — Grid for the page skeleton, Flexbox for the pieces inside each region.

## Flexbox

You make an element a flex container by setting `display: flex` on it. Its direct children then become flex items, laid out in a row by default.

```css
.search {
  display: flex;
  gap: 8px;
  align-items: center;
}
```

That is nearly the exact rule from your weather app's search bar. Three properties do most of the work:

- **`flex-direction`** — `row` (default) or `column`. Which way the line runs.
- **`justify-content`** — how items are spread along the line: `flex-start`, `center`, `space-between`, `space-around`.
- **`align-items`** — how items line up across the line: `center`, `flex-start`, `stretch`.

The mental model that makes Flexbox click: there is a **main axis** (the direction of the line) and a **cross axis** (across it). `justify-content` works along the main axis; `align-items` works along the cross axis. When you flip `flex-direction` to `column`, those two swap which way they point. This is the one thing that confuses everyone at first, so say it out loud when you use it.

**`gap`** sets the space between items. It replaced years of fiddly margin tricks, and it is the modern, correct way to space things. Use it.

**`flex`** on an item controls how it grows and shrinks. `flex: 1` means "take an equal share of the leftover space." In the weather search bar, `flex: 1 1 200px` on the input means "start around 200px wide, then grow to fill the row." That is how the input stretches while the button stays its natural size.

## Grid

You make an element a grid container with `display: grid`, then declare the columns:

```css
.day-list {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(110px, 1fr));
  gap: 12px;
}
```

That, too, is straight from your weather app — it is what makes the seven day-cards flow into a responsive grid. It rewards being read slowly:

- **`grid-template-columns`** defines the columns. `repeat(auto-fit, minmax(110px, 1fr))` is a small, famous incantation worth memorising. It says: "fit as many columns as you can; make each one at least `110px` and at most an equal fraction (`1fr`) of the space." The grid then re-flows automatically as the screen narrows — five cards, then four, then two — with no media queries at all. This one line is a genuinely modern superpower.
- **`fr`** is the fraction unit: `1fr 2fr` makes two columns where the second is twice as wide as the first.
- **`gap`** works exactly as in Flexbox.

For a page skeleton, name your regions:

```css
.page {
  display: grid;
  grid-template-columns: 260px 1fr;   /* sidebar, then everything else */
  gap: 32px;
}
```

That is the layout of the very site you are reading, expressed in three lines.

## Responsive design: mobile-first

A responsive layout adapts to the screen it is on. The professional habit is **mobile-first**: write the styles for a narrow screen first, because that is the simplest case, then add complexity for wider screens using **media queries**.

```css
/* base: narrow screen, single column */
.page {
  display: grid;
  grid-template-columns: 1fr;
  gap: 16px;
}

/* wider screens: introduce the sidebar */
@media (min-width: 800px) {
  .page {
    grid-template-columns: 260px 1fr;
    gap: 32px;
  }
}
```

A **media query** is a condition: "when the screen is at least `800px` wide, also apply these rules." You build up from the phone, adding layout as space allows. The existing site does exactly this — look at the `@media (max-width: 800px)` block in `assets/style.css` that collapses the sidebar. (That one is written max-width, i.e. desktop-first; both directions are valid, but mobile-first with `min-width` scales better as designs grow.)

Two more tools make layouts fluid so you need fewer breakpoints:

- **Relative units.** `rem` scales with the user's font size; `%` and `fr` scale with available space; `min()`, `max()` and `clamp()` set fluid bounds. `width: min(70ch, 100%)` means "70 characters wide, but never wider than the screen" — which is the readable-column trick this site uses via `--measure`.
- **`flex-wrap: wrap`** lets a flex row spill onto a second line instead of overflowing, so a toolbar degrades gracefully on a phone.

## A worked example

A complete, responsive product-card layout. Save as `cards.html` and open it in a browser; drag the window narrow and wide to watch it adapt.

```html
<!DOCTYPE html>
<html lang="en">
  <head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Responsive cards</title>
    <style>
      body { font-family: system-ui, sans-serif; margin: 0; background: #f2f5f7; }
      .page { max-width: 1000px; margin: 0 auto; padding: 24px; }

      /* Grid: as many cards as fit, each at least 220px */
      .grid {
        display: grid;
        grid-template-columns: repeat(auto-fit, minmax(220px, 1fr));
        gap: 16px;
      }

      /* Flexbox: the inside of each card, stacked vertically */
      .card {
        display: flex;
        flex-direction: column;
        gap: 8px;
        background: #fff;
        border-radius: 12px;
        padding: 16px;
      }

      .card h2 { margin: 0; font-size: 18px; }
      .card p  { margin: 0; color: #5b7280; }

      /* Flexbox: footer row pushed to the bottom, price and button apart */
      .card-footer {
        margin-top: auto;              /* pushes footer down inside the column */
        display: flex;
        justify-content: space-between;
        align-items: center;
      }
      .card-footer button {
        border: none; border-radius: 8px; padding: 8px 12px;
        background: #0b6b8f; color: #fff; cursor: pointer;
      }
    </style>
  </head>
  <body>
    <div class="page">
      <div class="grid">
        <article class="card">
          <h2>Standard</h2>
          <p>Everything to get started.</p>
          <div class="card-footer"><strong>$9</strong><button>Choose</button></div>
        </article>
        <article class="card">
          <h2>Pro</h2>
          <p>For growing teams that need more.</p>
          <div class="card-footer"><strong>$29</strong><button>Choose</button></div>
        </article>
        <article class="card">
          <h2>Enterprise</h2>
          <p>Advanced controls and support.</p>
          <div class="card-footer"><strong>$99</strong><button>Choose</button></div>
        </article>
      </div>
    </div>
  </body>
</html>
```

Read what is happening: **Grid** places the cards and reflows them by itself as the window resizes — no media query needed. **Flexbox** with `flex-direction: column` stacks each card's contents, and `margin-top: auto` on the footer shoves it to the bottom so all cards line up however long the text is. That "push one thing to the far edge with auto margin" trick is worth remembering.

## Common mistakes

**`justify-content` seems to do nothing** — you set `flex-direction: column`, so now the main axis is vertical. `justify-content` moves things up and down; you probably wanted `align-items`.

**Grid columns overflow the screen on mobile** — you wrote fixed widths like `grid-template-columns: 200px 200px 200px`. Use `repeat(auto-fit, minmax(...))` or `1fr` so columns can shrink.

**A gap appears that you cannot remove** — you are using `margin` on flex/grid children instead of `gap` on the container, and margins are colliding. Prefer `gap`.

**The layout is perfect on your laptop and broken on a phone** — you designed desktop-first and never tested narrow. Resize the browser constantly, or use the device toolbar in DevTools.

## Resources

- **Written — [CSS-Tricks: A Complete Guide to Flexbox](https://css-tricks.com/snippets/css/a-guide-to-flexbox/)** (and its companion [Complete Guide to Grid](https://css-tricks.com/snippets/css/complete-guide-grid/)). The reference every front-end developer keeps open; every property with a picture. Chosen because it is visual, which suits a designer, and exhaustive enough to be a lifelong lookup.
- **Video — [Learn Flexbox the easy way — Kevin Powell](https://www.youtube.com/watch?v=u044iM9xsWU)**. Kevin Powell teaches CSS layout better than anyone on YouTube. Chosen because he explains the main-axis/cross-axis mental model that makes Flexbox finally click, rather than just listing properties.

## Exercise

Rebuild your Phase 0 weather app's results area as a deliberate layout exercise, or build a fresh dashboard page. Requirements:

Acceptance criteria — you are done when:

- [ ] The page uses **Grid** for its overall skeleton (e.g. a header, a sidebar or filter area, and a main content region).
- [ ] The card/results area uses `repeat(auto-fit, minmax(...))` and reflows from many columns to one as the window narrows, with **no media query** doing that reflow.
- [ ] At least one component (a toolbar, a card footer, or the search bar) uses **Flexbox**, including one use of `justify-content: space-between` or `margin-top: auto`.
- [ ] There is at least one **media query** that meaningfully changes the layout below `800px` (for example, hiding or stacking the sidebar).
- [ ] Spacing between items uses `gap`, not margins on children.
- [ ] It looks intentional at 375px wide (a phone) and at 1280px wide (a laptop) — check both.

## By now you should be able to

- [ ] Decide between Flexbox and Grid for a given layout and justify the choice.
- [ ] Centre and space items along and across a flex line.
- [ ] Write a self-reflowing card grid in one line of `grid-template-columns`.
- [ ] Write a mobile-first media query.
- [ ] Explain the main-axis / cross-axis idea.

## My notes

*Fill these in by hand as you go.*

- **Date learned:**
- **What clicked:**
- **Still unclear:**
