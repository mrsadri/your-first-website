# Skill 03: CSS custom properties and design tokens

Phase 1 · Front-end foundations, properly. Prerequisite: [Skill 02, Modern CSS layout](02-modern-css-layout.md). Next: [Skill 04, Accessibility and WCAG](04-accessibility-and-wcag.md).

This is the first skill where your design background stops being a thing you are catching up from and becomes a genuine advantage. A **design token** is an idea you already own: a named design decision — "brand blue," "small spacing," "body text size" — stored once and reused everywhere. You have been building token systems in Figma for years. This skill is the code side of the same idea, and it is the bridge that Skill 12 walks across in full.

## Why this matters for a product designer

The daily.dev hiring guide lists "CSS custom properties (design tokens implementation)" as a core requirement, and calls tokens "the translation layer between design and engineering." Figma's own Design Engineer-adjacent postings list "Variables" as a valued skill. When a job description says a designer should understand "the translation layer," this exact skill — Figma Variables on one side, CSS custom properties on the other — is what they mean.

Concretely: a design system with hard-coded colours scattered across fifty files is unmaintainable, and every designer has watched a rebrand die because "changing the blue" meant hunting through code. Tokens fix that. Define the blue once; change it in one place; the whole product updates. Being the person who can set that system up in code, and keep it in sync with Figma, is a specific, hireable role — it is most of what a Design System Engineer does.

## What a CSS custom property is

A **custom property** (also called a CSS variable) is a named value you define once and reuse. You declare it with two dashes, and read it back with `var()`.

```css
:root {
  --color-accent: #0b6b8f;
  --space-md: 16px;
}

.button {
  background-color: var(--color-accent);
  padding: var(--space-md);
}
```

`:root` is the whole document — the `<html>` element — so anything defined there is available everywhere. `--color-accent` is the token; `var(--color-accent)` uses it. Change the one line in `:root` and every button, link and border that referenced it updates at once. This is exactly the Figma Variable model: a value with a name, referenced by many things.

You have already seen this. Open `assets/style.css` from the tutorial and look at the top: `--color-bg`, `--color-text`, `--color-accent`, `--space` values, all defined in `:root`. The entire site is already tokenised. This skill is understanding *why* that file is built the way it is.

## Why `var()`, and not just a value

Three reasons, each of which maps to something a designer cares about.

**One source of truth.** The colour lives in one place. This is the same reason you use a Figma Variable instead of typing a hex code onto every layer.

**Theming for free.** Because a custom property is read at the moment it is used, you can redefine it under a condition and everything downstream changes. This is how the tutorial does dark mode:

```css
:root {
  --color-bg: #f2f5f7;
  --color-text: #1c2b33;
}

@media (prefers-color-scheme: dark) {
  :root {
    --color-bg: #14191c;
    --color-text: #e7edf0;
  }
}
```

Every element that used `var(--color-bg)` flips automatically in dark mode. You wrote the colours once and got two themes. Try doing that with hard-coded hex values and you would be maintaining two entire stylesheets.

**Live, cascading overrides.** Custom properties obey the cascade, so you can override a token for one section of the page by redefining it on a parent. Set `--color-accent: purple` on one card, and only that card's buttons turn purple. This is impossible with a preprocessor variable (Sass), and it is why native CSS custom properties matter even though Sass existed first.

## The token vocabulary: primitive, semantic, component

A professional token system is layered, and the vocabulary comes up in interviews, so learn the three tiers.

**Primitive (or global) tokens** are the raw palette: every colour you own, with no opinion about where it is used.

```css
:root {
  --blue-500: #0b6b8f;
  --blue-700: #095670;
  --grey-100: #f2f5f7;
  --grey-900: #1c2b33;
}
```

**Semantic tokens** give those raw values a *role*. This is the important layer, because it names intent, not appearance.

```css
:root {
  --color-action: var(--blue-500);
  --color-action-hover: var(--blue-700);
  --color-surface: var(--grey-100);
  --color-text: var(--grey-900);
}
```

Notice the semantic tokens point at primitives with `var()`. Now components only ever reference semantic tokens: a button uses `--color-action`, never `--blue-500`. The payoff is enormous — when the brand blue changes, you edit one primitive; when you decide actions should be green instead of blue, you re-point one semantic token. The distinction between "what colour it is" and "what the colour is *for*" is the core insight of design systems, and it is the same in Figma and in code.

**Component tokens** (optional, for large systems) go one level finer: `--button-primary-bg: var(--color-action)`. Useful at scale; overkill for a small project. Know the term.

## Spacing and type scales

Tokens are not just colour. A consistent product needs a spacing scale and a type scale, defined once:

```css
:root {
  --space-xs: 4px;
  --space-sm: 8px;
  --space-md: 16px;
  --space-lg: 24px;
  --space-xl: 40px;

  --text-sm: 0.875rem;
  --text-base: 1rem;
  --text-lg: 1.25rem;
  --text-xl: 2rem;
}
```

Now `padding: var(--space-md)` instead of `padding: 16px`, everywhere. Your layouts inherit rhythm automatically, and "make everything a little more generous" becomes a five-value edit rather than a hundred-value hunt. This is the 8-point grid you already use in Figma, expressed as code.

## A worked example

A tiny themeable component library, fully tokenised, with a light/dark switch driven entirely by redefining tokens. Save as `tokens.html` and open it.

```html
<!DOCTYPE html>
<html lang="en">
  <head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Design tokens</title>
    <style>
      /* --- Primitive tokens: the raw palette --- */
      :root {
        --blue-500: #0b6b8f;
        --blue-700: #095670;
        --grey-0:   #ffffff;
        --grey-100: #f2f5f7;
        --grey-900: #1c2b33;

        /* --- Semantic tokens: roles --- */
        --color-surface: var(--grey-100);
        --color-card:    var(--grey-0);
        --color-text:    var(--grey-900);
        --color-action:  var(--blue-500);
        --color-action-hover: var(--blue-700);

        /* --- Scales --- */
        --space-md: 16px;
        --space-lg: 24px;
        --radius: 12px;
      }

      /* Redefine only the semantic tokens for dark mode.
         Primitives and components below never change. */
      [data-theme="dark"] {
        --color-surface: #14191c;
        --color-card:    #1d2428;
        --color-text:    #e7edf0;
        --color-action:  #5ec3e8;
        --color-action-hover: #8ad4f0;
      }

      body {
        margin: 0; font-family: system-ui, sans-serif;
        background: var(--color-surface);
        color: var(--color-text);
        padding: var(--space-lg);
      }
      .card {
        background: var(--color-card);
        padding: var(--space-lg);
        border-radius: var(--radius);
        max-width: 320px;
      }
      button {
        border: none; border-radius: var(--radius);
        padding: var(--space-md);
        background: var(--color-action);
        color: var(--grey-0);
        cursor: pointer;
      }
      button:hover { background: var(--color-action-hover); }
    </style>
  </head>
  <body>
    <div class="card">
      <h2>Themeable card</h2>
      <p>This card and button reference only semantic tokens.</p>
      <button onclick="
        document.documentElement.dataset.theme =
          document.documentElement.dataset.theme === 'dark' ? 'light' : 'dark'
      ">Toggle theme</button>
    </div>
  </body>
</html>
```

Press the button. The entire card and button re-theme because the components reference semantic tokens, and the theme switch only redefines those tokens. You did not touch a single component rule to get a second theme. That is the whole argument for tokens, demonstrated in one file.

## Common mistakes

**`var(--color-action)` shows nothing / the default black** — the token is misspelled or defined on an element that is not an ancestor. Custom properties inherit down the tree; define shared ones on `:root`.

**Dark mode only half-changes** — some components reference primitives (`--blue-500`) directly instead of semantic tokens, so they miss the theme override. Components should only ever use semantic tokens.

**You defined tokens with Sass `$variables`** — those are compiled away and cannot theme at runtime or cascade. For design systems, use native CSS custom properties (`--name`), not Sass variables.

## Resources

- **Written — [MDN: Using CSS custom properties (variables)](https://developer.mozilla.org/en-US/docs/Web/CSS/CSS_cascading_variables/Using_CSS_custom_properties)**. The authoritative, correct reference on syntax, inheritance and `var()` fallbacks. Chosen because MDN is what professionals actually cite, and it covers the cascade behaviour that makes tokens powerful.
- **Video — [Master CSS Custom Properties — Kevin Powell](https://www.youtube.com/watch?v=40K1pvxEwlE)**. Chosen because Powell goes past "variables are nice" into the theming and real-world patterns that make this a design-system skill rather than a syntax trick.

## Exercise

Take the tutorial's `assets/style.css` (or your own project) and refactor its colours and spacing into a proper two-tier token system.

Acceptance criteria — you are done when:

- [ ] All colours are defined as **primitive** tokens in `:root` (a named palette), and no component uses a raw hex value.
- [ ] A layer of **semantic** tokens (`--color-action`, `--color-surface`, `--color-text`, etc.) points at the primitives, and every component references only semantic tokens.
- [ ] A spacing scale exists as tokens and is used for padding/margins/gaps in at least three components.
- [ ] A working **dark mode** is achieved by redefining only the semantic tokens under `@media (prefers-color-scheme: dark)` or a `[data-theme="dark"]` selector — with no component rules duplicated.
- [ ] Changing one primitive token (e.g. the brand blue) visibly updates every action colour across the page.

## By now you should be able to

- [ ] Declare and use a CSS custom property with `var()`.
- [ ] Explain the difference between primitive, semantic and component tokens, and why the semantic layer matters.
- [ ] Build a theme by redefining tokens rather than duplicating styles.
- [ ] Connect this idea to Figma Variables in one sentence.

## My notes

*Fill these in by hand as you go.*

- **Date learned:**
- **What clicked:**
- **Still unclear:**
