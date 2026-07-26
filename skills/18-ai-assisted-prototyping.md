# Skill 18: AI-assisted prototyping and coding

Phase 5 · Shipping and the modern workflow. Prerequisite: [Skill 16, Next.js and deploying on Vercel](16-nextjs-and-vercel.md) (and, honestly, all of Phases 1–4). Next: the [Journal](../journal/index.html) — keep building in public.

This is the last skill, and it is deliberately last, for a reason worth stating plainly: AI tools multiply what you can already do, and multiply nothing if there is nothing there. A designer who understands HTML, CSS, React, tokens and testing can direct these tools to ship real work fast. A designer who skipped the fundamentals and leaned on AI produces things they cannot read, cannot fix, and cannot defend in an interview. You did the phases first so that this skill makes you faster rather than dependent.

## Why this matters for a product designer

This is the most sharply-evidenced skill in the whole curriculum, and the newest. Anthropic's Product Designer (Claude Code) role states "you prototype using front-end code: HTML, CSS, JS" and wants people who are "AI-native in how you work." Intercom's Senior Product Designer role lists Framer, Lovable, Windsurf and Vercel by name. Cursor's Design Engineer role expects you to "prototype ideas in hours, not days." Figma's *State of Designer 2026* found **73% of hiring managers see an increasing need for AI-tool proficiency**, and 79% want people who can design AI products. Autodesk's AI Jobs Report found design skills to be the single most in-demand skill in AI-related job postings.

Read those together and the message is unambiguous: in 2026, fluency with AI prototyping and coding tools is table stakes for a Design Engineer, and it is being written directly into job descriptions. This skill is where your design judgement and your new engineering foundation combine into the thing the market is actively hiring for.

## The categories of tool

The landscape is noisy, so sort it into three kinds by what they produce. You do not need all of them; you need to know which kind fits which job.

**1. UI-first generators — prompt to interface.** Tools like **v0** (from Vercel), **Framer AI**, and **Lovable** take a text prompt or an image and produce a working UI, often as real React/Tailwind code. Best for: going from idea to a clickable, styled first draft in minutes. This is where a designer starts, because the output is visual and close to your instinct.

**2. AI code editors — prompt inside your codebase.** **Cursor** and **Claude Code** (and Windsurf) are development environments where an AI works *in your actual project* — reading your files, writing across them, running commands, fixing errors. Best for: building and changing real applications, not just first drafts. This is where the fundamentals pay off, because you are directing changes to code you understand.

**3. Full-stack app builders — prompt to deployed app.** **Lovable**, **Bolt** and **Replit** aim to take a prompt all the way to a running, deployed application with a backend. Best for: standing up a whole prototype product quickly. Powerful, and the category where "I can't read what it made" bites hardest — use with the most care.

The categories blur and the specific tools will change. The durable skill is knowing what kind of tool a task calls for, and being able to read and fix whatever any of them produces.

## The actual skill: directing, reading, correcting

Using these tools well is not "type a prompt and accept the result." It is a loop, and every step draws on the phases you just finished.

**Direct with specificity.** Vague prompts get generic results. Your advantage as a designer is that you can specify precisely — the states, the tokens, the accessibility requirements, the responsive behaviour. "Build a forecast card" is weak. "Build a forecast card component in React and TypeScript, props for day/high/low, using CSS variables `--color-surface` and `--space-md`, with a hover lift transition under 200ms, accessible to WCAG AA" is a brief only someone who did Phases 1–4 could write — and it gets a dramatically better result.

**Read what it produced.** This is the non-negotiable step. AI output is frequently *almost* right: a subtly wrong dependency array (Skill 9), a missing `key` (Skill 8), a `<div>` where a `<button>` belongs (Skill 4), an `any` papering over a real type (Skill 7). You can only catch these because you learned them. Reading the output critically is where your value is, and it is exactly what an interviewer probes when they ask "walk me through this code."

**Correct and iterate.** Feed back what is wrong — "the button isn't keyboard accessible; make it a real button and add a visible focus ring" — and the tool fixes it. You are the reviewer and the taste; the AI is the fast hands. This is the same review skill from Skill 5's pull requests, pointed at a machine.

**Verify it actually works.** Run it. Test it (Skill 15). Check its Web Vitals (Skill 17) and its accessibility (Skill 4). AI confidently produces code that does not run; your fundamentals are how you know.

## A worked example

A realistic prompt-to-component loop you can run in Cursor, Claude Code, or v0, applied to something from your own weather app. This is a script, not code — the "code" here is how you *direct and evaluate*.

**Round 1 — the brief.** Give the tool a specific, fundamentals-informed prompt:

> Build a React + TypeScript `ForecastCard` component. Props: `day: string`, `high: number`, `low: number`. Style it with these CSS custom properties: background `var(--color-card)`, text `var(--color-text)`, padding `var(--space-md)`, radius 12px. Round temperatures with `Math.round`. Add a hover state that lifts the card 2px over 150ms with ease-out, and disable that motion under `prefers-reduced-motion`. It must be usable at 90px wide.

**Round 2 — read the output critically.** Suppose it returns a card that looks right but you notice: it hard-coded `#ffffff` instead of using `var(--color-card)`; it animated `margin-top` instead of `transform` (a Skill 17 performance smell); and it has no reduced-motion fallback. You caught all three *because you did the phases*.

**Round 3 — correct.** Feed the issues back:

> Three fixes: use `var(--color-card)` for the background, not a hard-coded hex. Animate `transform: translateY(-2px)` instead of `margin-top` for performance. And add a `@media (prefers-reduced-motion: reduce)` block that removes the transition.

**Round 4 — verify.** Drop the corrected component into your app, run it, tab to it to check focus, toggle OS reduced-motion, and (Skill 15) write a quick test that it renders the day and rounded temperatures. Now it is shippable.

Look at what happened: the AI did the typing, and you did the *engineering judgement* — spotting the token violation, the performance mistake, and the accessibility gap, then verifying the fix. That division of labour — AI as fast hands, you as taste and review — is the "AI-native" way of working the postings are hiring for, and it is only available to someone with the fundamentals underneath. Ten times the speed, none of the dependency.

## A word on honesty and craft

Two cautions, because they are the difference between using these tools well and badly.

**Never ship what you cannot explain.** If an AI produces code you do not understand, either understand it or do not use it. In an interview, "the AI wrote it" is not an answer; "here's what this does and why" is. Your fundamentals are what let you always give the second answer.

**The taste is still yours.** These tools generate plausible, generic interfaces. The reason a designer-who-codes is valuable — the reason these roles exist — is that you supply the judgement the AI cannot: what should be on the screen, how it should feel, what "good" is. AI makes execution cheap, which makes *taste and direction* the scarce, valuable thing. That is you. Lean into it.

## Common mistakes

**Accepting output without reading it** — the fast road to shipping bugs you do not understand. Always read; you learned how, so use it.

**Vague prompts** — generic in, generic out. Specify props, tokens, states, accessibility, responsive behaviour. Your design precision is your edge here.

**Skipping verification** — AI is confidently wrong often. Run it, test it, check accessibility and performance before trusting it.

**Using AI to skip learning** — the trap this whole curriculum is sequenced to avoid. AI amplifies understanding; it does not replace it. The fundamentals are what make the tools powerful in your hands.

**Tool chasing** — new AI tools launch weekly. Get fluent in one code editor (Cursor or Claude Code) and one UI generator (v0 or Framer), deeply, rather than dabbling in ten.

## Resources

- **Written — [Cursor Documentation](https://docs.cursor.com/)** (and, for the terminal-native workflow, [Claude Code docs](https://docs.claude.com/en/docs/claude-code/overview)). The authoritative guides to the two most job-relevant AI coding tools. Chosen because these are the environments the postings name, and their docs teach the direct-read-correct loop rather than hype.
- **Video — [Fastest way to design & build UI: v0 & Cursor tutorial](https://www.youtube.com/watch?v=ByRab5KchDo)**. A practical demonstration of the UI-generator-to-code-editor workflow — v0 for the first draft, Cursor to refine it in a real project. Chosen because it shows the two-tool loop a designer actually uses, end to end, rather than a single tool in isolation.

## Exercise

Run a full prompt-to-shipped loop on a real component, and prove you directed rather than just accepted it.

Acceptance criteria — you are done when:

- [ ] You used an AI tool (Cursor, Claude Code, v0, Framer, or Lovable) to generate a component or small feature from a **specific** prompt that names props, tokens, states, and an accessibility or motion requirement.
- [ ] You reviewed the output and identified at least two things it got wrong or sub-optimal (a hard-coded value, a missing `key`, an accessibility gap, a performance smell, a stray `any`) — and can explain why each is wrong.
- [ ] You corrected those issues (by re-prompting or by editing directly) and verified the result runs.
- [ ] You can explain every line of the final component in your own words — nothing shipped that you cannot defend.
- [ ] You wrote a short reflection (a good first Journal entry) on where the tool sped you up and where your fundamentals were what made it usable.

## By now you should be able to

- [ ] Sort AI tools into UI generators, AI code editors, and full-stack builders, and pick the right kind for a task.
- [ ] Write a specific, fundamentals-informed prompt that gets a good result.
- [ ] Read AI-generated code critically and catch its common errors.
- [ ] Correct, verify, and take responsibility for AI output.
- [ ] Articulate why the fundamentals make AI a multiplier rather than a crutch — and why your taste is the scarce thing.

## My notes

*Fill these in by hand as you go.*

- **Date learned:**
- **What clicked:**
- **Still unclear:**
