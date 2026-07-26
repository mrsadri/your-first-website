# Information Architecture & Sitemap: Becoming a Design Engineer

This document specifies the whole site: every page, where it lives, how the files are named, how navigation works, and how a reader moves through it. It is the blueprint the build prompt turns into HTML. It is written so that someone (or Claude Code) could build the site from this document plus the skill files, without further instruction.

The site is **static**: one hand-written HTML file per page, one shared stylesheet, no build step, no framework, deployable directly to GitHub Pages. That constraint is inherited from the existing tutorial and is not negotiable.

- **Repository / site name:** `becoming-a-design-engineer`
- **Site title:** Becoming a Design Engineer
- **Published URL:** `https://mrsadri.github.io/becoming-a-design-engineer/`
- **Tagline:** A Senior Product Designer's path into front-end delivery.

## 1. Who this is for and what it is

The audiences, in priority order, are:

1. **Product designers making the same transition.** The primary reader. Everything is written to be followed by a strong designer who can read JavaScript but does not yet write it independently.
2. **Recruiters and hiring managers.** They will read the site as portfolio and proof. The site must make it obvious, quickly, what the author can do and how they think.
3. **The author, as a learning log.** The journal section is the accountability device.

The site has three jobs, and each maps to a section: **teach the transition** (the curriculum and skills), **show the work happening** (the journal), and **explain itself** (the About page). A fourth section — job listings — is named but explicitly not built (see §9).

## 2. Architecture principles

- **One page, one file, one job.** No page tries to be two things.
- **Prerequisite order is the spine.** The curriculum is a sequence, not a menu. Navigation always makes "what comes next" obvious.
- **Phase 0 is preserved, not rewritten.** The existing nine tutorial chapters and the demo keep their files, their URLs (relative to the new repo), and their content. The new site wraps around them (see §10).
- **The existing visual system is reused.** The new pages link the same `assets/style.css`, reuse the same layout, sidebar, code-block, checklist and prev/next patterns, and add new component styles only where a genuinely new pattern appears (journal entries, phase cards). No redesign.
- **Relative links only.** Because this is a GitHub Pages *project* site served from a sub-path, links are relative to the current page's folder, never root-absolute (`/…`). Pages one level deep (in `skills/` or `journal/`) reach shared assets with `../assets/…`.

## 3. Page inventory

| Page | File | Purpose | In main nav |
|------|------|---------|-------------|
| Home / landing | `index.html` | What the site is, who it's for, the phase map, entry points | — (it is the nav root) |
| About | `about.html` | Who the author is, who the site is for, why it exists, how to read it | Yes |
| Curriculum overview | `curriculum.html` | The full ordered skill list by phase, with the job-market rationale, linking to every skill | Yes |
| Phase 0 hub | `phase-0.html` | Intro to the on-ramp; links to the nine existing tutorial chapters and the demo | Yes (Phase 0 group) |
| Skill pages ×18 | `skills/NN-slug.html` | One per skill, full teaching content (see skill anatomy) | Yes (grouped by phase) |
| Journal index | `journal/index.html` | Reverse-chronological list of weekly entries, with the cadence explained | Yes |
| Journal entries | `journal/YYYY-Www-slug.html` | One weekly log entry each | Listed within journal index |
| Job listings (placeholder) | `jobs.html` | States that a curated Design Engineer job feed is planned, not built | Yes (marked "planned") |
| 404 | `404.html` | Friendly not-found page (GitHub Pages serves it automatically) | — |

The nine existing Phase 0 chapter files (`01-setting-up-your-computer.html` … `09-where-to-go-next.html`), the `demo/` folder, and `assets/` are **existing** and stay exactly where they are.

## 4. URL and file structure

```
becoming-a-design-engineer/
├── index.html                      # NEW site landing (replaces old tutorial intro)
├── about.html                      # NEW
├── curriculum.html                 # NEW  (HTML version of curriculum.md)
├── phase-0.html                    # NEW  Phase 0 hub → links to existing chapters
├── jobs.html                       # NEW  placeholder, not built
├── 404.html                        # NEW
│
├── skills/                         # NEW  one file per skill, phases 1–5
│   ├── 01-modern-javascript.html
│   ├── 02-modern-css-layout.html
│   ├── 03-css-variables-and-tokens.html
│   ├── 04-accessibility-and-wcag.html
│   ├── 05-git-and-github-for-teams.html
│   ├── 06-command-line-node-npm.html
│   ├── 07-typescript-fundamentals.html
│   ├── 08-react-fundamentals.html
│   ├── 09-react-state-and-hooks.html
│   ├── 10-fetching-data-in-react.html
│   ├── 11-react-with-typescript.html
│   ├── 12-design-tokens-figma-to-code.html
│   ├── 13-component-library-storybook.html
│   ├── 14-motion-and-microinteractions.html
│   ├── 15-testing-components.html
│   ├── 16-nextjs-and-vercel.html
│   ├── 17-performance-web-vitals.html
│   └── 18-ai-assisted-prototyping.html
│
├── journal/                        # NEW
│   ├── index.html
│   └── YYYY-Www-slug.html           # e.g. 2026-W31-first-react-component.html
│
│  ── existing Phase 0, untouched ──
├── 01-setting-up-your-computer.html
├── 02-your-first-html-file.html
├── 03-styling-with-css.html
├── 04-adding-javascript.html
├── 05-talking-to-an-api.html
├── 06-loading-and-error-states.html
├── 07-git-and-github.html
├── 08-publishing-with-github-pages.html
├── 09-where-to-go-next.html
├── demo/                            # existing weather app
│   ├── index.html
│   ├── script.js
│   └── style.css
│
├── assets/                         # existing shared assets (extended, not replaced)
│   ├── style.css                    # add new component styles at the end
│   └── copy.js
│
│  ── markdown sources (authoring, not served) ──
├── curriculum.md
├── ia-and-sitemap.md
├── build-prompt.md
├── skills/NN-slug.md                # the source for each skill page
└── *.md                             # existing chapter sources
```

**Journal filename rule.** `YYYY-Www-slug.html`, using the ISO week number, so files sort chronologically in a directory listing. Example: `2026-W31-first-react-component.html`. The `Www` is a literal `W` followed by the two-digit week (`W05`, `W31`).

**Skill filename rule.** `NN-slug.html`, `NN` zero-padded and matching the learning order in `curriculum.md`. The slug matches the markdown source exactly.

## 5. Navigation model

Three layers of navigation, all reusing the existing site's patterns.

### 5.1 The sidebar (primary nav)

The existing site has a sticky sidebar (`<details class="sidebar">`) that collapses to a menu on narrow screens. The new site keeps that component and organizes it into **three labelled groups** — **Site**, **Learn**, and **More** — so readers can scan intent before content.

**Site:** Home, About, Curriculum (the “why and map” layer).

**Learn:** The phased path, with progressive disclosure:

- **Phase 0** is a single link to `phase-0.html` everywhere except on Phase 0 pages. On the hub and the nine tutorial chapters, Phase 0 expands to show Overview plus all nine chapters (current page highlighted).
- **Phases 1–5** use collapsible `<details>` blocks. Only the phase that contains the current page is open by default. Each phase lists **Why this phase** (link to `curriculum.html#phase-N`) then the skills in order. There is no duplicate “Overview” link that points at the first skill.
- Phase headings are summaries on the `<details>` element, not separate hub pages.

**More:** Journal, and Job listings with a visible **planned** badge so deferred scope does not look like broken product.

Regenerate sidebar markup for all pages with `python3 scripts/apply-sidebar-nav.py` (sources paths and `aria-current` from each file’s location).

Structure (abbreviated):

```
Becoming a Design Engineer            → index.html
────────────────────────────
Site
  Home · About · Curriculum

Learn
  Phase 0 · The on-ramp               → phase-0.html (compact)
  Phase 1 … Phase 5                   → expandable; Why this phase → curriculum#phase-N
    skills 1–18 under the right phase

More
  Journal · Job listings (planned)
```

### 5.2 Prev / next (sequential nav)

Every curriculum page (Phase 0 chapters already have this, and all 18 skill pages get it) ends with the existing `.chapter-nav` prev/next component, wired in learning order:

- Phase 0 Chapter 9 (`09-where-to-go-next.html`) currently ends the tutorial. Its "next" is extended to point to Skill 01 (`skills/01-modern-javascript.html`), so the on-ramp flows straight into Phase 1. This is the one small edit to an existing chapter allowed by §10 — a single navigation link, not a content rewrite.
- Skill 01's "previous" points back to Phase 0 Chapter 9; its "next" to Skill 02. And so on through Skill 18.
- Skill 18's "next" points to the Journal index (the natural "now keep going on your own" endpoint), mirroring how Chapter 9 hands off.

### 5.3 In-page and utility nav

- The **skip link** (`Skip to content`) is preserved on every page.
- **Breadcrumbs** at the top of `<article>` on every page except Home: `Home › … › current`, with phase/skill pages linking back to `curriculum.html#phase-N` for context.
- Long skill pages may include a short in-page contents list at the top linking to the H2 sections; optional, only where a page is long enough to need it.
- The site title in the sidebar always links home.
- Landing **phase cards** for Phases 1–5 link to curriculum phase anchors, not directly into Skill 01/05/08/…, so recruiters and learners read *why* before *what*.

## 6. How a reader moves through the site

Three journeys, designed for the three audiences.

**The learner (primary).** Lands on `index.html`, reads what the site is, and is pointed to the start. If they have never coded, the start is Phase 0. If they have done Phase 0 (or equivalent), the start is Skill 01. From there they follow prev/next straight through all 18 skills in order, doing the exercise on each. The sidebar lets them jump, but the design nudges sequence: each skill states its prerequisites and each page's "next" is the next skill.

**The recruiter.** Lands on `index.html` or `about.html`, wants proof fast. The landing page gives a one-screen summary of what the author can build and links to the two strongest signals: the live demo (Phase 0's weather app) and the most recent journal entries showing current work. The About page states the author's background and target role plainly.

**The author.** Uses the Journal as an accountability log, adding one entry a week, and uses the curriculum as a checklist of what is done and what is next.

## 7. The curriculum section

- **`curriculum.html`** is the HTML rendering of `curriculum.md`: the phase structure, the hard-vs-nice-to-have market summary, the ordered list with evidence, and what was deliberately left out. It is the "why this, in this order" page, and it is a strong signal for recruiters because it shows the author reasons from evidence.
- **Each skill page** (`skills/NN-slug.html`) is generated from its markdown source in `skills/NN-slug.md` and follows a fixed anatomy (defined in the skill files and repeated here so the build is unambiguous):
  1. **Why this matters for a product designer** — concrete work terms.
  2. **Teaching content** — idea, then show, then explain, at the depth and tone of the existing tutorial.
  3. **A worked example** — complete, runnable code where the skill allows.
  4. **Resources** — one authoritative written doc and one YouTube video, each linked with one line on why it was chosen.
  5. **Exercise** — hands-on, with acceptance criteria the reader can self-check (rendered with the existing `.checklist` component).
  6. **My notes** — an empty, labelled block the author fills in by hand (date learned / what clicked / what is still unclear).

Skill pages carry the same three end-matter habits as the tutorial where they fit: a checklist of capabilities, and prev/next nav. "Common mistakes" is included on skill pages where the skill has classic failure modes (most do).

## 8. The journal section

The journal is a **weekly learning log**. Its job is to show the transition happening in real time — the honest version, including what did not work — which is exactly what makes it credible to a recruiter and useful to another designer following behind.

### 8.1 Structure

- **`journal/index.html`** — explains the cadence (one entry per week), then lists entries newest-first. Each list item shows the ISO week, the date, the entry title, and a one-line summary. Because there is no build step, the index is maintained by hand: publishing a new entry means adding one file and one line to the index. The build prompt sets this up and seeds it with one example entry so the pattern is concrete.
- **`journal/YYYY-Www-slug.html`** — one entry per file, using the entry template below.

### 8.2 Cadence and scope

One entry a week, tied to the curriculum: what skill was worked on, what was built, what broke, what was learned, what is next. Entries are short by design — the value is consistency, not length. A missed week is recorded as a missed week rather than backfilled; the honesty is the point.

### 8.3 Reusable entry template

Every entry uses this structure. It is deliberately small so that writing one is never a barrier. Copy this into a new file, fill it in, add a line to the journal index.

```markdown
# Week NN, YYYY — {short title}

**Dates:** {Mon DD}–{Mon DD}, YYYY
**Phase / skill:** {e.g. Phase 3, Skill 08 — React fundamentals}
**Time spent:** {rough hours}

## What I set out to do
{One or two sentences. The week's intention.}

## What I actually did
{What got built, read, or watched. Link the skill page(s) and any commits, PRs or deployed demos. Be specific: "rebuilt the weather app's day-card as a React component" beats "studied React".}

## What broke, and what fixed it
{The bug, error message, or misunderstanding, and how it got resolved. This section is the most valuable one — do not skip it, and do not tidy it into something that sounds effortless.}

## What clicked
{The idea that went from fuzzy to clear this week.}

## Still unclear
{What is not yet solid. Carried forward to next week.}

## Next week
{One concrete intention.}
```

The HTML entries render this with the existing typographic styles plus a small `.journal-meta` block for the Dates / Phase / Time header. No new heavy components are needed.

## 9. Job listings section — placeholder only

`jobs.html` exists and is linked in the nav marked "planned." Its entire content is a short, honest placeholder:

- A one-line statement of the intent: a curated, filtered feed of Design Engineer / UX Engineer / Design Technologist roles, so a designer making the transition can see live what the market asks for.
- A clear "this is not built yet" note, and why: the curriculum and journal come first; the listings feature is deliberately deferred to avoid pulling focus.
- No crawler, no scraping, no data source, no filters, no schema. **This section is not designed or scoped here.** The placeholder page is the whole deliverable. Anything more is out of scope for this build.

## 10. How Phase 0 slots in without a rewrite

Phase 0 is the existing *Build and Publish Your First Website* tutorial. It is treated as finished. The integration is additive:

1. **The nine chapter files stay put**, at their existing root paths, with their existing content, styles and demo. No chapter prose is edited.
2. **A new `phase-0.html` hub page** is added. It reframes the tutorial as "Phase 0 — the on-ramp" for the new audience (designers, not absolute-beginner career-changers), and links to the nine chapters and the live demo. It reuses the intro copy from the current `index.html` so nothing good is lost when `index.html` is repurposed.
3. **The current `index.html`** (today the tutorial's intro/TOC) is replaced by the new site landing. Its old content is preserved on `phase-0.html`. This is the one existing file whose role changes; the nine chapters are untouched.
4. **One navigation link is extended:** Chapter 9's "next" gains a link forward to Skill 01, so a reader who finishes the on-ramp flows into Phase 1. This is a link addition, not a content change.
5. **The shared stylesheet is extended, not replaced.** New rules for phase cards, journal meta and the landing hero are appended to `assets/style.css`; existing rules and variables are left intact, so every Phase 0 page looks exactly as it does now.

The result: a reader can still do the original tutorial start-to-finish exactly as before, and a new reader sees it as the first phase of a longer path.

## 11. Conventions to preserve

Carried over from the existing site, unchanged, so the new pages are indistinguishable in quality and feel:

- The document skeleton: `<!DOCTYPE html>`, `lang="en"`, charset and viewport meta, one linked stylesheet, skip link, `.layout` → sidebar + `<main id="content">` → `<article>`.
- Page `<title>` pattern: `{Page name} — Becoming a Design Engineer`.
- Code blocks use the existing `.code-block` structure with a language label and the copy button wired by `assets/copy.js`.
- Checklists use the existing `.checklist` markup (real `<input type="checkbox">` + `<label>`).
- Notes/asides use `<blockquote>`.
- Prev/next uses `.chapter-nav`.
- Dark mode, reduced-motion, focus-visible outlines and the responsive sidebar all keep working because the stylesheet is reused.
- Register: plain, direct, no motivational filler. Terms defined on first use. Code shown, then explained.

## 12. Sitemap

```
Home (index.html)
│
├── About (about.html)
│
├── Curriculum (curriculum.html)
│   │
│   ├── Phase 0 · The on-ramp (phase-0.html)
│   │   ├── 1. Setting up your computer      (01-setting-up-your-computer.html)   [existing]
│   │   ├── 2. Your first HTML file          (02-your-first-html-file.html)       [existing]
│   │   ├── 3. Styling with CSS              (03-styling-with-css.html)           [existing]
│   │   ├── 4. Adding JavaScript             (04-adding-javascript.html)          [existing]
│   │   ├── 5. Talking to an API             (05-talking-to-an-api.html)          [existing]
│   │   ├── 6. Loading and error states      (06-loading-and-error-states.html)   [existing]
│   │   ├── 7. Git and GitHub                (07-git-and-github.html)             [existing]
│   │   ├── 8. Publishing with GitHub Pages  (08-publishing-with-github-pages.html)[existing]
│   │   ├── 9. Where to go next              (09-where-to-go-next.html)           [existing]
│   │   └── Live demo                        (demo/index.html)                    [existing]
│   │
│   ├── Phase 1 · Front-end foundations
│   │   ├── 01 Modern JavaScript             (skills/01-modern-javascript.html)
│   │   ├── 02 Modern CSS layout             (skills/02-modern-css-layout.html)
│   │   ├── 03 CSS variables & tokens        (skills/03-css-variables-and-tokens.html)
│   │   └── 04 Accessibility & WCAG          (skills/04-accessibility-and-wcag.html)
│   │
│   ├── Phase 2 · Working like an engineer
│   │   ├── 05 Git & GitHub for teams        (skills/05-git-and-github-for-teams.html)
│   │   ├── 06 Command line, Node & npm      (skills/06-command-line-node-npm.html)
│   │   └── 07 TypeScript fundamentals       (skills/07-typescript-fundamentals.html)
│   │
│   ├── Phase 3 · Building with React
│   │   ├── 08 React fundamentals            (skills/08-react-fundamentals.html)
│   │   ├── 09 State & hooks                 (skills/09-react-state-and-hooks.html)
│   │   ├── 10 Fetching data in React        (skills/10-fetching-data-in-react.html)
│   │   └── 11 React with TypeScript         (skills/11-react-with-typescript.html)
│   │
│   ├── Phase 4 · Design systems & craft
│   │   ├── 12 Design tokens: Figma → code   (skills/12-design-tokens-figma-to-code.html)
│   │   ├── 13 Component libraries           (skills/13-component-library-storybook.html)
│   │   ├── 14 Motion & micro-interactions   (skills/14-motion-and-microinteractions.html)
│   │   └── 15 Testing components            (skills/15-testing-components.html)
│   │
│   └── Phase 5 · Shipping
│       ├── 16 Next.js & Vercel              (skills/16-nextjs-and-vercel.html)
│       ├── 17 Performance & Web Vitals       (skills/17-performance-web-vitals.html)
│       └── 18 AI-assisted prototyping        (skills/18-ai-assisted-prototyping.html)
│
├── Journal (journal/index.html)
│   └── Weekly entries (journal/YYYY-Www-slug.html)
│
└── Job listings — planned, not built (jobs.html)
```

That is the whole site. Eighteen new teaching pages, a landing, an about, a curriculum overview, a Phase 0 hub, a journal with a repeatable entry pattern, and one honest placeholder — wrapped around a tutorial and demo that do not change.
