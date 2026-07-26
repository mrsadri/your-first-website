# Curriculum: Becoming a Design Engineer

This document is the backbone of the site. It sets out the skills a Senior Product Designer needs to make the transition to Design Engineer, in the order you should learn them, grouped into phases. Every skill is justified by real job postings that were read while building this list, and each one names the postings that support it.

The list is deliberately finite. It is not padded to hit a round number, and nothing is on it that could not be defended from a posting. Where the market evidence for a skill is thinner than the rest, that is said plainly rather than hidden.

## How this list was built

Two inputs shaped it.

The first is the job market. Postings for **Design Engineer**, **UX Engineer**, **Design Technologist** and **Design System Engineer** were read across several companies and aggregators in 2026. Rather than trust one description, the aim was to find what recurs. A skill that appears in one posting is an opinion. A skill that appears in Anthropic's, Vercel's, Cursor's, Amazon's and a design-system engineering guide's descriptions is a requirement. The postings are listed at the end, and every skill below cites the ones that support it.

The second is sequence. Angela Yu's *Complete Web Development Bootcamp* is used here only as a reference for **how to take an absolute beginner from zero to competent** — foundations before frameworks, the DOM before React, plain data-fetching before state libraries, projects at every step rather than theory first. Its topic list is not copied. A designer transitioning into a Design Engineer role does not need MongoDB, Express or OAuth in their first year, and those are left out despite appearing in that syllabus, because no Design Engineer posting reviewed here asked for them.

## What the market actually asks for

Reading the postings, the requirements sort into two groups.

**Hard requirements — named in most postings, non-negotiable:**

- HTML, CSS and JavaScript to a real working standard. The UXPin Design System Engineer guide calls HTML, CSS, JavaScript and Git "non-negotiable" in those words.
- Modern CSS layout and responsive/adaptive design. Amazon's Design Technologist posting lists "Responsive/Adaptive Design"; aggregated UX Engineer listings ask for "CSS, SCSS, and SASS" and "mobile-first."
- A JavaScript framework, in practice almost always **React**. Named in Cursor's, Amazon's, Perplexity's and the daily.dev hiring stack's requirements.
- **TypeScript**. Named directly by Cursor and across aggregated UX Engineer listings ("type-safe, efficient, and maintainable code").
- **Git** as a collaborative workflow — branches, pull requests, code review. "Non-negotiable" (UXPin); "branching, merging, pull requests, and collaborative workflows" (UX Engineer aggregate).
- **Accessibility / WCAG**. Amazon requires "Understanding of WCAG AA standards and accessibility fluency"; Stripe's design-engineer requirements cite WCAG (via the daily.dev stack); dedicated accessibility-engineer postings exist.
- **Design systems** thinking — components, and increasingly **design tokens**. The daily.dev stack calls out "design token workflows"; the UXPin guide is entirely about building and maintaining a design system.
- **Prototyping in code**, now explicitly **AI-assisted**. Anthropic's Claude Code designer role: "you prototype using front-end code: HTML, CSS, JS." Intercom lists Framer, Lovable, Windsurf, Vercel. Figma's *State of Designer 2026* found 73% of hiring managers see an increasing need for AI-tool proficiency.

**Nice-to-haves — named in some postings, or as "preferred":**

- **Storybook** and component documentation (UXPin; daily.dev; listed as a bonus in the daily.dev stack).
- **Automated testing** — Jest, React Testing Library, Mocha (UXPin lists Jest/Mocha; UX Engineer aggregate lists unit testing).
- **Motion / animation** libraries such as Framer Motion (Cursor asks for "animations"; daily.dev cites Framer Motion for Airbnb).
- **Next.js** and platform deployment on Vercel (Vercel's own Design Engineer role; Intercom lists Vercel).
- **Performance / Core Web Vitals** (Amazon: "Understanding of performance and how to mitigate latency issues").
- Figma advanced features — Auto Layout, Variables, Components — as the design-to-code bridge (Figma's own posting lists these as preferred).

A designer already owns the discovery, strategy, visual-craft and Figma half of these postings. This curriculum deliberately spends its effort on the engineering half, and treats the design-to-code bridge (tokens, Figma Variables, handoff) as the place where a designer's existing strength becomes a genuine advantage rather than a thing to learn from zero.

## The phases

**Phase 0 — The on-ramp.** The existing *Build and Publish Your First Website* tutorial: nine chapters that take someone who has never written a line of code to a published, API-driven weather site. It already covers HTML, CSS, JavaScript basics, calling an API, loading and error states, Git basics and deployment to GitHub Pages. It is not rewritten here. It is Phase 0, the easy start, and the rest of the curriculum assumes you have done it.

**Phase 1 — Front-end foundations, properly (Skills 1–4).** Phase 0 taught the materials by imitation. Phase 1 teaches them deliberately, to the standard a posting means when it says "strong proficiency."

**Phase 2 — Working like an engineer (Skills 5–7).** The tools and habits that separate someone who writes code from someone a team can hand code to: collaborative Git, a real toolchain, and TypeScript.

**Phase 3 — Building interfaces with React (Skills 8–11).** The framework every posting names, learned in the order that makes it stick: components, then state, then data, then types.

**Phase 4 — Design systems and production craft (Skills 12–15).** Where a designer pulls ahead. Tokens from Figma to code, a documented component library, motion, and testing.

**Phase 5 — Shipping and the modern workflow (Skills 16–18).** Getting real applications live and fast, and working the way 2026 teams actually work, with AI in the loop.

## The ordered skill list, with evidence

Each skill below lists the phase, the file it maps to, and the postings that justify it. Files are numbered in learning order.

### Phase 1 — Front-end foundations, properly

**Skill 01 — Modern JavaScript (ES6+)** — `skills/01-modern-javascript.md`
The language properly: `let`/`const`, arrow functions, template literals, array methods (`map`, `filter`, `reduce`), destructuring, and modules. Phase 0 used JavaScript by copying it; this is where you can write it.
*Evidence:* daily.dev hiring stack ("JavaScript fundamentals"); aggregated UX Engineer listings; prerequisite for React, which every Design Engineer posting names. Angela Yu sequences JavaScript before any framework, and so does this.

**Skill 02 — Modern CSS: Flexbox, Grid and responsive layout** — `skills/02-modern-css-layout.md`
Laying out interfaces with Flexbox and Grid, and making them respond to screen size with media queries and fluid units.
*Evidence:* Amazon Design Technologist ("Responsive/Adaptive Design"); UX Engineer aggregate ("CSS, SCSS, and SASS," "responsive, mobile-first"); daily.dev ("CSS architecture").

**Skill 03 — CSS custom properties and design tokens** — `skills/03-css-variables-and-tokens.md`
Defining colour, spacing and type once as named variables and reusing them — the code side of a designer's tokens.
*Evidence:* daily.dev stack ("CSS custom properties (design tokens implementation)"); Figma posting ("Variables"); this is the bridge skill Phase 4 builds on.

**Skill 04 — Accessibility and WCAG in practice** — `skills/04-accessibility-and-wcag.md`
Semantic HTML, keyboard use, focus, colour contrast, and announcing dynamic changes — measured against WCAG AA.
*Evidence:* Amazon ("Understanding of WCAG AA standards and accessibility fluency"); Stripe via daily.dev; dedicated UX Accessibility Engineer postings on Indeed and in higher education.

### Phase 2 — Working like an engineer

**Skill 05 — Git and GitHub for teams** — `skills/05-git-and-github-for-teams.md`
Branches, pull requests, reviews and resolving conflicts — Git as collaboration, not just backup. Extends Phase 0's Chapter 7.
*Evidence:* UXPin ("Proficiency in Git is... non-negotiable"); UX Engineer aggregate ("branching, merging, pull requests, and collaborative workflows").

**Skill 06 — The command line, Node and npm** — `skills/06-command-line-node-npm.md`
A working developer environment: the terminal beyond `open index.html`, Node, and installing and running packages with npm. The step from three hand-written files to a real project.
*Evidence:* Amazon ("NodeJS"); React Developer job descriptions (npm/yarn, VS Code); prerequisite for React tooling, TypeScript, Storybook and Next.js, all named in postings. Angela Yu introduces Node and npm before React.

**Skill 07 — TypeScript fundamentals** — `skills/07-typescript-fundamentals.md`
Types on top of JavaScript: typing values, objects and functions, and reading the errors the compiler gives you.
*Evidence:* Cursor ("TypeScript, React"); UX Engineer aggregate ("TypeScript... type-safe, efficient, and maintainable code"); daily.dev core requirements.

### Phase 3 — Building interfaces with React

**Skill 08 — Thinking in components, and React fundamentals** — `skills/08-react-fundamentals.md`
Why interfaces are built from reusable components, and the mechanics: JSX, props, and rendering. The single most-named technical skill in the postings.
*Evidence:* Cursor, Amazon ("React/JavaScript/NodeJS"), Perplexity ("React... coding welcomed"), daily.dev, UXPin (React/Angular/Vue).

**Skill 09 — State and interactivity with hooks** — `skills/09-react-state-and-hooks.md`
Making components remember and react: `useState`, events, and `useEffect`.
*Evidence:* daily.dev ("technical depth to architect component APIs and manage state"); Cursor; inseparable from the React requirement above.

**Skill 10 — Fetching data in React** — `skills/10-fetching-data-in-react.md`
Rebuilding the Phase 0 weather app as React components: fetching, loading and error states, the React way.
*Evidence:* extends Phase 0's API and loading/error chapters into the framework every posting requires; data-fetching is implicit in every product-facing React role reviewed.

**Skill 11 — React with TypeScript** — `skills/11-react-with-typescript.md`
Typed props and state — how React is written on real teams.
*Evidence:* Cursor ("TypeScript, React") names them together; daily.dev lists both as core; this is the default on modern React codebases.

### Phase 4 — Design systems and production craft

**Skill 12 — Design tokens end to end: Figma Variables to code** — `skills/12-design-tokens-figma-to-code.md`
Taking colour, spacing and type from Figma Variables into CSS custom properties and React, so design and code share one source of truth.
*Evidence:* daily.dev ("design token workflows," "the translation layer between design and engineering"); Figma posting ("Variables," "Components"); Amazon ("using Figma to translate designs to websites").

**Skill 13 — Component libraries with Storybook** — `skills/13-component-library-storybook.md`
Building and documenting components in isolation so a team can reuse them.
*Evidence:* UXPin ("Set up and maintain tools like Storybook"); daily.dev (Storybook, listed as a valued bonus); central to every design-system engineering role.

**Skill 14 — Motion and micro-interactions** — `skills/14-motion-and-microinteractions.md`
Transitions, CSS animation and Framer Motion — motion that communicates rather than decorates, with reduced-motion respected.
*Evidence:* Cursor ("CSS, and animations"); daily.dev (Framer Motion, cited for Airbnb). Evidence here is real but narrower than for React or accessibility; treated as high-value craft rather than a universal gate.

**Skill 15 — Testing components and accessibility** — `skills/15-testing-components.md`
Unit and component tests with Jest and React Testing Library, plus automated accessibility checks with axe.
*Evidence:* UXPin ("automated testing frameworks (Jest, Mocha)"); UX Engineer aggregate ("unit testing... Jest"); axe/pa11y in CI cited in design-system practice. Listed by postings as required-to-preferred depending on seniority.

### Phase 5 — Shipping and the modern workflow

**Skill 16 — Next.js and deploying on Vercel** — `skills/16-nextjs-and-vercel.md`
The step from a static page to a real React application, and getting it live on Vercel.
*Evidence:* Vercel's own Design Engineer posting ("Next.js"); Intercom's tools list ("Vercel"). A framework-and-platform pairing, so treated as one skill.

**Skill 17 — Performance and Core Web Vitals** — `skills/17-performance-web-vitals.md`
Measuring and improving load, responsiveness and layout stability so interfaces feel fast.
*Evidence:* Amazon ("Understanding of performance and how to mitigate latency issues"). Named directly by one strong posting and implied by others; moderate rather than overwhelming evidence, and flagged as such.

**Skill 18 — AI-assisted prototyping and coding** — `skills/18-ai-assisted-prototyping.md`
Working with Cursor, Claude Code, v0, Framer and Lovable to prototype and build faster — the 2026 baseline.
*Evidence:* Anthropic ("you prototype using front-end code," "AI-native in how you work"); Intercom (Framer, Lovable, Windsurf); Cursor ("prototype ideas in hours, not days"); Figma *State of Designer 2026* (73% of hiring managers see increasing need for AI-tool proficiency; 79% want people who can design AI products); Autodesk AI Jobs Report (design skills the most in-demand skill in AI job postings).

## Deliberately left out

To keep the list honest and finite, several things a broader "web developer" syllabus includes were cut, because no Design Engineer, UX Engineer, Design Technologist or Design System Engineer posting reviewed here required them for the roles this site targets:

- **Back-end frameworks and databases** (Express, MongoDB, PostgreSQL, SQL) and **authentication / OAuth**. These appear in Angela Yu's full-stack syllabus but belong to a back-end or full-stack track, not a Design Engineer's first year. Design Engineer roles consume APIs; they rarely build and own the database behind them.
- **Redux and heavy state-management libraries.** Modern React with hooks covers what these roles need; the postings ask to "manage state," not to know Redux specifically.
- **A second framework** (Angular, Vue, SolidJS). One is mentioned here or there — Cursor lists SolidJS, some UX Engineer aggregates list Angular — but React is the through-line across the postings, and learning one framework well transfers.

If the evidence shifts — if postings you are reading when you reach this list are asking for something not here — add it, cite it, and move on. The method matters more than this exact list.

## Postings and sources used

These are the postings and analyses read to build this curriculum. Job listings change and expire; the specific requirements quoted above were present when reviewed in 2026.

- Anthropic — *Product Designer, Claude Code* (via the 2026 Design Job Description analysis): https://medium.com/design-bootcamp/design-role-requirements-are-evolving-the-2026-design-job-description-7648fec59363
- Vercel — *Design Engineer* (same analysis, above).
- Cursor — *Design Engineer* (same analysis, above).
- Intercom — *Senior Product Designer* (same analysis, above).
- Perplexity — *Product Designer* (same analysis, above).
- Figma — *Product Designer, Design, Dev, & AI Tools*: https://job-boards.greenhouse.io/figma/jobs/5711468004
- Amazon — *Design Technologist* (posting summary): https://itp.nyu.edu/opportunities/2025/01/27/job-amazon-design-technologist/
- UXPin — *Design System Engineer: Job Description, Responsibilities, and Skills*: https://www.uxpin.com/studio/blog/design-system-engineer/
- daily.dev — *Hiring for Figma Skills: The Complete Guide* (Design Engineer / UX Engineer stack, with Uber, Shopify, Airbnb, Stripe examples): https://recruiter.daily.dev/stacks/figma/
- Aggregated *UX Engineer* and *UI Engineer* listings, Glassdoor and ZipRecruiter: https://www.glassdoor.com/Job/us-ux-engineer-jobs-SRCH_IL.0,2_IN1_KO3,14.htm
- Indeed — *Senior UX Accessibility Engineer* listings: https://www.indeed.com/q-Senior-Ux-Accessibility-Engineer-jobs.html
- Angela Yu — *The Complete Full-Stack Web Development Bootcamp* (used for sequencing only): https://www.udemy.com/course/the-complete-web-development-bootcamp/
- Figma *State of Designer 2026* and Autodesk *AI Jobs Report* (via the 2026 Design Job Description analysis, above).
