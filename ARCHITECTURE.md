# Architecture: Becoming a Design Engineer

This document explains how the site is built, why it is built that way, and
how to extend it. Read this before touching a page.

## The decisions that matter

1. **The shared shell is generated at authoring time, not fetched at runtime.**
   The obvious "client-side include" (a page `fetch()`es `sidebar.html` and
   injects it) is blocked by CORS when a page is opened via `file://` — which
   this site is required to support (double-click to open). Instead,
   `scripts/build_site.py` stamps the head, sidebar and footer into every
   `.html` file and writes plain, final static markup. No runtime dependency,
   no CORS risk, no SEO or first-paint cost, because there is no client-side
   fetch to begin with. See [§4 Shared layout mechanism](#4-shared-layout-mechanism).
2. **Every colour is a design token, defined twice: once for light, once for
   dark.** No component rule contains a literal colour. Dark mode is the same
   token names with a second set of values, applied via `prefers-color-scheme`
   by default and overridable per-visitor via `data-theme` on `<html>`.
3. **Typography uses a curated system-font stack, not self-hosted files.**
   Zero network dependencies was the deciding constraint; see
   [§2 Type](#type) for the trade-off.
4. **The rowlock arch motif is restricted to three "resting" panel types**
   (hero, my-notes, and the generic `.arch-panel` utility) and explicitly
   forbidden everywhere else — buttons, nav, tables, code blocks, form
   controls — so it reads as an architectural signature, not decoration
   applied to every box on the page.
5. **Existing page content was preserved verbatim and re-shelled, not
   regenerated from markdown.** A prior pass had already generated all 35
   pages' content faithfully to `ia-and-sitemap.md` and the skill markdown
   files, but on the old (pre-rename) stylesheet with the sidebar **hand-
   pasted into every file**. Re-running content generation from scratch would
   have risked introducing prose drift for no benefit; instead, this pass
   extracts each page's `<main id="content">` verbatim and rebuilds only the
   chrome around it. This is also why the nav script can safely be re-run at
   any time — content and shell are separated by construction.
6. **The sidebar previously existed as identical markup copy-pasted into 35
   files** (a "WCAG" typo was duplicated in all 35 of them as evidence). That
   is the exact anti-pattern the brief calls out as unmaintainable at 30+
   pages. `scripts/build_site.py` now generates it from one data structure;
   the duplication is gone and the typo is fixed everywhere in one run.
7. **A single Python script, not a template engine or bundler.** It has one
   job (stamp the shell) and touches nothing else, keeping the "zero
   dependencies, no build step at deploy time" constraint intact — this is a
   tool you run by hand while authoring, never something GitHub Pages runs.

---

## 1. Audit — what existed before this pass

File tree (35 shipped `.html` pages, unchanged by this pass):

```
index.html, about.html, curriculum.html, phase-0.html, jobs.html, 404.html
01-setting-up-your-computer.html … 09-where-to-go-next.html   (9 chapters)
skills/01-modern-javascript.html … skills/18-ai-assisted-prototyping.html
journal/index.html, journal/2026-W31-first-react-component.html
assets/style.css, assets/copy.js
demo/ (untouched, out of scope)
*.md authoring sources (ia-and-sitemap.md, curriculum.md, skills/*.md, chapter *.md)
```

**CSS organisation before:** one file, one flat `:root` block with a teal
palette (`--color-accent: #0b6b8f`) and no dark-theme override beyond the
original Phase 0 tutorial's `prefers-color-scheme` block — never updated for
the new terracotta identity. No type scale, no spacing scale, no font
pairing, no arch motif, no theme toggle.

**JS in use:** `assets/copy.js` (code-block copy button, unchanged — still
correct and untouched by this pass) and `assets/nav.js` (mobile sidebar
collapse + scroll-into-view, added in a prior pass, unchanged).

**Duplication, quantified:** the sidebar `<nav>` block was ~78 lines of
identical markup, hand-pasted into all 35 pages = **2,730 lines of duplicated
navigation markup**, differing only in which link carried `aria-current` and
which `<details>` was `open`. Editing one skill title meant editing it in up
to 35 places. This is the single biggest maintainability problem this pass
fixes.

---

## 2. Visual system

### Colour tokens

| Token | Light | Dark | Purpose |
|---|---|---|---|
| `--color-surface` | `#faf4ec` | `#1a1614` | Page background |
| `--color-panel` | `#f2e4da` | `#241e1a` | Sidebar, callouts, arch panels |
| `--color-accent` | `#de7356` | `#e8926f` | Links, active state, primary buttons |
| `--color-accent-strong` | `#c1583c` | `#f0ab8c` | Hover/pressed accent |
| `--color-accent-tint` | `#f5d9c8` | `#3a2a22` | Current-phase highlight, badges |
| `--color-ink` | `#1a1614` | `#f2e4da` | Primary text |
| `--color-muted` | `#6b5d55` | `#b7a89c` | Secondary text |
| `--color-border` | `#e3d2c2` | `#3c332c` | Rules, panel edges |
| `--color-on-accent` | `#faf4ec` | `#1a1614` | Text/icons on a solid accent fill |
| `--color-success` / `--color-error` / `--color-warning` | greens/reds/ambers tuned to the palette | same, lightened | Copy-button states, future form feedback |
| `--color-code-bg` / `--color-code-text` | `#1a1614` / `#f2e4da` | *(same in both themes)* | Code blocks stay dark regardless of site theme — a code block is a fixed-contrast surface, not a themed one |

Dark mode is applied automatically via `prefers-color-scheme: dark`, and can
be forced either way by the header toggle, which sets `data-theme="dark"` or
`data-theme="light"` on `<html>` and persists the choice to
`localStorage["bde-theme"]`. An inline snippet in every page's `<head>`
(before the stylesheet link) reads that value and sets the attribute
synchronously, so there is no flash of the wrong theme on load.

### Type

- **Display (headings, site title):** `ui-serif, Georgia, "Iowan Old Style",
  "Palatino Linotype", "Times New Roman", serif`
- **Body:** `-apple-system, BlinkMacSystemFont, "Segoe UI", system-ui,
  sans-serif`
- **Mono (code):** `ui-monospace, SFMono-Regular, Menlo, Consolas, monospace`

**Trade-off:** self-hosting a serif/sans pairing would match the reference
image more precisely and render identically across every OS, at the cost of
committing font binaries (weight, licensing to track, and — since the "zero
dependencies" rule already forbids a CDN — a self-hosted `@font-face` is the
only other option, which turns every future edit into "did I regenerate the
subsetted files"). A curated system stack costs nothing to ship, loads with
zero network requests, and is the same "trust the platform" choice the
original Phase 0 tutorial already made for its sans stack. Given the
priority order (maintainability first), this is that trade made explicitly:
slightly less exact brand fidelity, in exchange for one less category of
thing a solo maintainer has to keep working.

### Type scale (modular, ×1.25, base 17px)

`--text-xs: 0.75rem` · `--text-sm: 0.875rem` · `--text-base: 1rem` ·
`--text-md: 1.125rem` · `--text-lg: 1.25rem` · `--text-xl: 1.563rem` ·
`--text-2xl: 1.953rem` · `--text-3xl: 2.441rem`

`h1` uses `--text-3xl`, `h2` uses `--text-xl`, `h3` uses `--text-md`.

### Spacing rhythm (4px base)

`--space-1: 4px` … `--space-8: 64px` (doubling roughly every two steps: 4,
8, 12, 16, 24, 32, 48, 64). Used throughout the new chrome (header, hero,
arch panels, phase cards). Pre-existing component spacing inherited from the
original Phase 0 stylesheet (paragraph margins, list padding, etc.) was left
as hand-tuned pixel values rather than retrofitted onto the scale — it
already reads correctly, and forcing it onto the token scale risked visible
reflow in prose that explicitly must not change. New components use the
scale; old ones keep what already worked. This is a deliberate, bounded
exception, not drift.

### The rowlock arch motif

- **Where it appears:** `.hero` (the landing page's opening panel),
  `.my-notes` (the end-of-skill-page notes block), and the reusable
  `.arch-panel` utility class, available for any future "resting" panel.
- **Shape:** a shallow arch — `border-radius: 28px 28px 4px 4px` — on the top
  corners only, standing in for a rowlock arch's curve without literally
  drawing one.
- **Ring:** a two-line `box-shadow` (`0 0 0 4px surface, 0 0 0 5px border`)
  around the panel, echoing a voussoir course as a concentric line rather
  than a texture.
- **Keystone:** a small 32×6px accent-coloured tab centred on the top edge
  (`::before`), the one place pure accent colour appears as a shape rather
  than text or a link.
- **Forbidden:** buttons, links, nav items, form controls, tables, code
  blocks, and badges all stay plain rectangles with `--radius-sm`/`--radius-md`
  corners. If a component would need the arch treatment to not look like a
  plain white/panel box, that is a sign it doesn't belong on the list above —
  the motif marks three specific "you are resting here" moments, not
  general-purpose styling.

---

## 3. Navigation and IA

Unchanged from the existing `ia-and-sitemap.md` model (Site / Learn / More
grouping, progressive disclosure on Phase 0 and Phases 1–5, prev/next in
learning order, breadcrumbs). What changed in this pass is **how** that
markup gets into each page (see §4) and that the sidebar is now guaranteed
identical everywhere, generated from one data table in
`scripts/build_site.py` instead of copy-pasted by hand.

**Wayfinding:**
- `aria-current="page"` on the active sidebar link, and on the active phase's
  `<details data-current-phase>` (kept open, tinted).
- Breadcrumbs (`Home › Phase N › Page`) inside every article except Home.
- Prev/next `.chapter-nav` at the foot of every sequential page.
- A journal entry still marks **Journal** current in the sidebar (not just
  the breadcrumb), so returning after a week away, the sidebar itself shows
  which section you were last in.

**Mobile:** the sidebar is a `<details>` element; `assets/nav.js` collapses
it by default under 800px, closes it after a link is tapped, and scrolls the
active item into view on desktop where the list is long enough to scroll
off-screen.

**Page anatomy:** every content page is `skip-link → site-header (theme
toggle) → .layout → sidebar + <main><article>`. A skill page specialises it
with breadcrumb → h1 → phase/prereq line → teaching sections → worked
example → resources → exercise checklist → "By now you should be able to"
checklist → My notes → prev/next. A journal entry specialises it with
breadcrumb → h1 → `.journal-meta` (dates/skill/time) → the six fixed
sections from the entry template in `ia-and-sitemap.md` §8.3.

---

## 4. Shared layout mechanism

`scripts/build_site.py` is the shell. It is not a bundler or a web server —
it is a ~250-line stdlib-only script you run by hand:

```
python3 scripts/build_site.py           # rewrite every registered page
python3 scripts/build_site.py --check   # report which pages would change, exit 1 if any
```

For each registered page it:
1. Reads the file, extracts the `<title>` text and everything inside
   `<main id="content">…</main>` **verbatim** — this is the part a page
   author actually writes, and the script never touches it.
2. Looks up the page's nav "current key" in a table at the top of the
   script, and renders the sidebar from `SITE_LINKS` / `CHAPTERS` / `PHASES`
   / `MORE_LINKS` — the one place that data exists.
3. Re-assembles `<!DOCTYPE>` → `<head>` (no-FOUC theme script + stylesheet
   link) → skip link → `.site-header` (theme toggle) → `.layout` (generated
   sidebar + the untouched `<main>`) → script tags, and writes it back.

**What a client-side runtime include would have cost, and why this avoids
it:** a `fetch()`-based include is invisible to a crawler that doesn't run
JavaScript (worse SEO on every page but the one with real inline content),
delays first paint until the include resolves (a visible layout shift as the
nav pops in), and — the actual blocker here — is refused outright by Chrome
and Firefox under `file://` due to CORS, which breaks the site's own
"open by double-clicking" requirement. Generating the shell before commit
means the shipped files have none of these costs: a crawler sees full
markup immediately, there is no post-load shift, and it works identically
whether opened from disk or from GitHub Pages.

**How a new page author uses this without reading the whole stylesheet:**
write the `<main id="content">…</main>` body using the existing component
classes (`.code-block`, `.checklist`, `.chapter-nav`, `.breadcrumb`,
`.arch-panel`, etc. — copy them from a similar existing page), wrap it in
any placeholder `<!DOCTYPE html>…` shell with a `<title>`, add one line to
`PAGES` (and, for a new skill, one entry to the matching phase's `skills`
list) in `scripts/build_site.py`, then run the script. It fills in
everything else.

**CSS architecture:** one file, `assets/style.css`, ordered token layer →
base elements → components → the new-site component additions →
the arch motif section. Class names are literal (`.chapter-nav`,
`.phase-card`) rather than a formal BEM/utility system — appropriate for a
single-author site of this size; the naming rule is simply *one class per
component, named after what it is, no abbreviations*. New component styles
are appended under the "Becoming a Design Engineer: new site additions"
banner rather than interleaved, so a future diff of "what's new" is a single
scroll to the bottom of the file.

**Theme toggle:** `#theme-toggle` in `.site-header`, wired by
`assets/theme.js`. Click flips `data-theme` on `<html>` and writes
`localStorage["bde-theme"]`; the inline `<head>` snippet applies the stored
value before paint on every subsequent visit.

---

## 5. Build — what was regenerated and what was left alone

- **Regenerated (shell only, content verbatim):** all 35 shipped pages —
  `index.html`, `about.html`, `curriculum.html`, `phase-0.html`, `jobs.html`,
  `404.html`, the 9 chapter files, all 18 skill pages, and both journal
  pages — now share one generated head/sidebar/header/footer and the new
  stylesheet.
- **Untouched:** `demo/` (per constraint), the tutorial prose in the 9
  chapter files (only their chrome changed; Chapter 9's existing forward
  link into Skill 01 was already in place and is preserved), all `.md`
  authoring sources, `assets/copy.js`, `assets/nav.js`.
- **Fixed in passing:** a "WCAG" → "WCAC" typo that had been duplicated into
  the sidebar of all 35 pages, now corrected in the one place it's generated
  from (plus the one place it also appeared inside a page's own breadcrumb
  text, `skills/04-accessibility-and-wcag.html`).
- Prev/next order, checklists, tables, code blocks and blockquotes were
  already correct from the prior content-generation pass and needed no
  changes — verified during this pass, not re-authored.

---

## 6. How to add a page

**A new skill (Skill 19+):**
1. Write `skills/19-slug.md` (source of truth) and its HTML body as
   `<main id="content">…</main>` in `skills/19-slug.html`, following the
   anatomy in `ia-and-sitemap.md` §7 (reuse `.code-block`, `.checklist`,
   `.breadcrumb`, `.chapter-nav`, `.my-notes` from an existing skill page).
2. Add an entry to the relevant phase's `"skills"` list in
   `scripts/build_site.py` (path, number, label, a new unique key like
   `"skill-19"`), and add that key to `PAGES`.
3. Update the neighbouring skill's `nav-next`/this page's `nav-prev` by hand
   in each file's `.chapter-nav` (the script doesn't infer sequence, only
   the sidebar).
4. Run `python3 scripts/build_site.py`.

**A new journal entry:**
1. Copy the template in `ia-and-sitemap.md` §8.3 into
   `journal/YYYY-Www-slug.html` as `<main id="content">…</main>`, following
   the existing entry's structure for the `.journal-meta` block.
2. Add `"journal/YYYY-Www-slug.html": "journal-index"` to `PAGES` in
   `scripts/build_site.py` and run it.
3. Add one `<li>` to the top of the list in `journal/index.html`'s content
   (newest first).

---

## Before / after

```
BEFORE (this pass)                       AFTER (this pass)
assets/style.css                         assets/style.css      (rewritten: tokens, dark
  — teal palette, no dark theme            theme, type scale, spacing scale, arch motif)
  — no type/spacing scale, no motif      assets/theme.js        (new: toggle + persistence)
                                          scripts/build_site.py  (new: shell generator)
35 pages, sidebar hand-pasted            35 pages, sidebar generated, content unchanged
  into every file (~2,730 dup. lines)      (0 duplicated nav lines; single source of truth)
no theme toggle                          theme toggle in every page's header, persisted
ARCHITECTURE.md — did not exist          ARCHITECTURE.md — this file
```

## URLs changed

No file was renamed, moved, or deleted in this pass — every URL from the
prior state still resolves to the same path. The one URL whose **role**
changed (from the original single-purpose tutorial) predates this pass and
is documented here because the brief requires every changed URL to be
listed:

| URL | Before | After |
|---|---|---|
| `index.html` | Phase 0 tutorial's table of contents | Site landing (hero, six-phase map, two entry points); the old TOC content now lives at `phase-0.html` |

All other URLs (`about.html`, `curriculum.html`, `phase-0.html`, `jobs.html`,
`404.html`, `skills/*.html`, `journal/*.html`) are additions, not renames —
nothing that previously worked stopped resolving.

## Verification performed

- **Static:** a link-resolution script walked every `href`/`src` in every
  page. It flagged a handful of `href="style.css"`, `href="script.js"`,
  `href="hero.jpg"`, and `href="/"` occurrences inside chapter and skill
  **code-block examples** (HTML-escaped teaching text, not real anchors) —
  confirmed by inspection to be correct as-is, not real broken links. No
  root-absolute paths exist in real navigation, and no page references a
  missing file.
- **Generator idempotency:** `python3 scripts/build_site.py --check` reports
  zero diffs after a run — re-running the generator is a no-op until content
  or nav data actually changes.
- **Browser (Playwright, headless Chromium), desktop viewport:** confirmed
  the terracotta accent renders (not the old teal), the dark-mode toggle
  flips the whole page and its label, the choice persists across a reload,
  `aria-current` tracks the active page, a code block's copy button actually
  writes to the clipboard, and the arch/keystone motif renders in both
  themes. Full click-through exercised: Home → Skill 01 → Journal index →
  entry → Phase 0 → Chapter 1 → Home (via site title). Zero console errors
  across every page type (home, about, curriculum, phase-0, jobs, 404, a
  migrated chapter, two skill pages, both journal pages).
- **Browser, mobile viewport (390×844):** sidebar starts collapsed, the
  "☰ Menu" summary opens it, and it re-collapses after following a link, per
  spec.

## A bug found and fixed during verification

The mobile sidebar was silently broken for a full 35-page nav, though the
symptom wouldn't have been obvious with the old 9-page flat list. `.layout`
switches to `flex-direction: column` under 800px, which flips the flex main
axis to vertical — but `.sidebar`'s desktop rule, `flex: 0 0
var(--sidebar-width)`, was never reset for that breakpoint. On desktop that
`260px` flex-basis correctly sets a *width*; once the axis flips to column,
the same rule applies it as a *height* instead, trapping the entire nav in a
260px box with its own internal scrollbar. With only 9 flat chapters (the
original tutorial) this was nearly invisible — barely noticeable scrolling.
With 35 pages and six phase groups, it clipped Phases 2 through 5 out of
view entirely. Fixed in `assets/style.css`'s mobile media query by resetting
`.sidebar` to `flex: 0 1 auto` and `overflow-y: visible`, confirmed by
measuring the rendered element (`scrollHeight` now equals `clientHeight`,
616px, instead of being clipped to 260px) and by screenshot.

## Open issues

- `assets/copy.js` still writes copy-button label text via `.copy-button-label`;
  confirmed unchanged and still wired correctly across all pages.
- Verification covered one desktop width (1280px) and one mobile width
  (390px) in Chromium only. No tablet-width or cross-browser (Safari,
  Firefox) pass was done.
