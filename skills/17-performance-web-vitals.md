# Skill 17: Performance and Core Web Vitals

Phase 5 · Shipping and the modern workflow. Prerequisite: [Skill 16, Next.js and deploying on Vercel](16-nextjs-and-vercel.md). Next: [Skill 18, AI-assisted prototyping and coding](18-ai-assisted-prototyping.md).

Performance is how *fast and stable* an interface feels — and "feels" is the operative word, because performance is a design problem measured with engineering numbers. This skill gives you those numbers, the **Core Web Vitals**, and the handful of techniques that move them.

A note on evidence, kept honest: performance is named directly by one strong posting — Amazon's Design Technologist role requires "Understanding of performance and how to mitigate latency issues" — and implied by others rather than listed everywhere. It is moderate evidence, not overwhelming, and this skill is placed and sized accordingly: important craft that rounds out a Design Engineer, not a universal gate.

## Why this matters for a product designer

Amazon's posting asks explicitly for performance understanding. Beyond that one citation, performance is where a designer's instincts and an engineer's tools meet most directly: you already judge whether an interface feels sluggish or janky; this skill lets you *measure* that judgement and act on it. Google also uses Core Web Vitals as a ranking signal, so performance is a business concern, not only a craft one — which makes "I improved our LCP from 4s to 1.8s" a sentence that lands with both engineers and product managers.

For a designer specifically, two of the three Core Web Vitals are things you cause or prevent in the *design and markup* — layout stability and how fast the main content appears — so you are unusually well placed to own them.

## The three Core Web Vitals

Google distilled "does this feel good to use" into three measurable metrics. Learn their initials; they come up constantly.

**LCP — Largest Contentful Paint.** How long until the biggest piece of content (usually the hero image or main heading) is visible. It answers "how fast does the page *appear* to load?" Target: **under 2.5 seconds**. This is the loading-feel metric.

**CLS — Cumulative Layout Shift.** How much the page jumps around as it loads — the maddening experience of going to tap a button and an image loads above it, shoving the button down so you tap the wrong thing. It answers "is the page visually stable?" Target: **under 0.1**. This is the one most directly a *design and markup* issue, and the most satisfying to fix.

**INP — Interaction to Next Paint.** How quickly the page responds to a tap or click — the delay between doing something and seeing the result. It answers "does it feel responsive?" Target: **under 200 milliseconds**. This is the interactivity metric. (It replaced an older metric, FID, in 2024, so older articles may name that instead.)

Three metrics, three feelings: does it appear fast, does it hold still, does it respond fast.

## How to measure them

You do not guess at these; you measure. Three tools, in rising order of realism:

- **Lighthouse**, built into Chrome DevTools (the same audit that reports accessibility in Skill 4). Open DevTools, the Lighthouse tab, run it — you get LCP, CLS and a performance score in seconds. This is your everyday check.
- **PageSpeed Insights** (pagespeed.web.dev), which runs Lighthouse on Google's servers and also shows *real-world* data from actual visitors, not just your fast laptop.
- **Vercel's built-in Analytics** (Skill 16), which reports the Core Web Vitals of your real users on your deployed site.

The habit that matters: **measure on a throttled connection and a slower device**, not just your fast machine on office wifi. Lighthouse has a "mobile" mode that simulates this. Your interface is fast for you; the question is whether it is fast for someone on a three-year-old phone and a train's wifi.

## Fixing the common problems

A small number of techniques address most performance issues, and several are markup and design decisions you can own directly.

**For CLS (the jumping) — reserve space.** Layout shift happens when content arrives and pushes other content around. The fix is to reserve the space before it arrives:

- Always give images explicit `width` and `height` (or an aspect-ratio), so the browser holds their space before they load.
- Reserve space for anything that loads late — ads, embeds, dynamically fetched content. Your weather app's results area, which starts empty and fills in, is a CLS risk; giving it a min-height prevents the jump.
- Never insert content *above* existing content after load.

**For LCP (the appearing) — get the main content there fast.**

- Optimise the hero image: right size, modern format (WebP/AVIF), and compressed. In Next.js, the `<Image>` component does this automatically — a real reason to use the framework.
- Don't let fonts block rendering; use `font-display: swap` so text shows immediately in a fallback font.
- Server-render the page so content arrives filled in (Skill 16's Next.js default), rather than a blank page that JavaScript must populate.

**For INP (the responding) — keep the main thread free.**

- Ship less JavaScript. The more JS the browser must process, the longer it is too busy to respond to a tap. This is why "everything is a Client Component" (Skill 16) hurts, and why unused dependencies matter.
- Break up heavy work so a single long task does not freeze the page.

**The one that helps everything — send less, later.**

- **Code-splitting and lazy loading:** load only the JavaScript a page needs, and defer the rest until it is required. Next.js does much of this for you; the concept to know is "don't ship the whole app to render the first screen."

## A worked example

A before-and-after of the most common, most fixable problem: layout shift from an unsized image, plus a lazy-loaded section. Save as `perf.html` and, if you can, run Lighthouse on it before and after the fixes.

The problem (do not ship this):

```html
<!-- BAD: no dimensions — the page jumps when the image loads -->
<article>
  <h1>Berlin forecast</h1>
  <img src="hero.jpg" alt="Berlin skyline">
  <p>Seven day outlook…</p>
</article>
```

When `hero.jpg` finally loads, it suddenly takes up space and shoves the paragraph down — a CLS hit, and a real annoyance if the user was about to interact with that paragraph.

The fix:

```html
<article>
  <h1>Berlin forecast</h1>

  <!-- GOOD: explicit dimensions reserve the space up front (no shift) -->
  <img
    src="hero.jpg"
    alt="Berlin skyline"
    width="1200"
    height="600"
    style="max-width:100%; height:auto;"
    loading="eager"
    fetchpriority="high"
  >
  <p>Seven day outlook…</p>

  <!-- images further down the page load lazily, so they don't delay LCP -->
  <img src="map.jpg" alt="Map of Berlin" width="800" height="400"
       style="max-width:100%; height:auto;" loading="lazy">
</article>
```

Three changes, each mapping to a metric. The `width`/`height` on the hero reserve its space, so nothing jumps — that is your CLS fixed. `fetchpriority="high"` on the hero tells the browser to load the most important image first — helping LCP. `loading="lazy"` on the below-the-fold map defers it until the user scrolls near it, so it does not compete with the content that matters for the first paint. Run Lighthouse before and after and watch the CLS number fall toward zero. Every one of these is a markup decision a designer can make and verify — no deep engineering required.

## Common mistakes

**Optimising on a fast machine only** — everything is quick on your laptop. Test in Lighthouse's throttled mobile mode, which reflects real users.

**Chasing the score, not the experience** — a Lighthouse number is a proxy. Fix what users feel (a jumping layout, a slow-to-respond button), and the score follows.

**Unsized images** — the number-one cause of layout shift, and a one-attribute fix. Always set dimensions.

**Shipping huge JavaScript bundles** — every dependency and every Client Component adds weight that delays interactivity. Include less; defer what you can.

**Premature optimisation** — do not micro-tune a page nobody has slowed down. Measure first, fix the biggest number, measure again.

## Resources

- **Written — [web.dev: Web Vitals](https://web.dev/articles/vitals)** (with the linked deep-dives on LCP, CLS and INP). Google's authoritative source, from the team that defines the metrics. Chosen because it gives the exact targets and the diagnosis-and-fix guidance for each metric, kept current.
- **Video — [Core Web Vitals Explained: LCP, INP & CLS](https://www.youtube.com/watch?v=cGiSr0MilsI)**. A clear breakdown of the three metrics and what moves them. Chosen because it explains each metric in terms of the user experience it represents, which is the designer-friendly way in.

## Exercise

Measure and improve the performance of a real page — your Phase 0 weather app, or a deployed Next.js app.

Acceptance criteria — you are done when:

- [ ] You ran Lighthouse (mobile, throttled) on a page and recorded its LCP, CLS and performance score as a baseline.
- [ ] You identified the biggest issue from the report and can name which Core Web Vital it affects.
- [ ] You fixed at least two things — e.g. added dimensions to images (CLS), lazy-loaded below-the-fold content, or reserved space for dynamically loaded content — and re-measured.
- [ ] CLS improved measurably (ideally under 0.1) and you can explain, per change, which metric it helped and why.
- [ ] You tested on a simulated slow connection, not only your normal one.

## By now you should be able to

- [ ] Name the three Core Web Vitals, what each measures, and its target.
- [ ] Measure them with Lighthouse and PageSpeed Insights, on a throttled device.
- [ ] Fix layout shift by reserving space (image dimensions especially).
- [ ] Improve LCP and INP with image optimisation, server rendering and less JavaScript.
- [ ] Explain why performance is a design concern measured with numbers.

## My notes

*Fill these in by hand as you go.*

- **Date learned:**
- **What clicked:**
- **Still unclear:**
