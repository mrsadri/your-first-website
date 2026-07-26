# Skill 16: Next.js and deploying on Vercel

Phase 5 · Shipping and the modern workflow. Prerequisite: [Skill 15, Testing components](15-testing-components.md). Next: [Skill 17, Performance and Core Web Vitals](17-performance-web-vitals.md).

Your React apps so far have been single pages running on your laptop. This skill is the step to a real, multi-page application, deployed on the internet at a professional standard. The framework is **Next.js**; the platform is **Vercel**. They are paired here because a specific, named Design Engineer job — Vercel's own — asks for exactly this combination.

## Why this matters for a product designer

Vercel's Design Engineer posting lists "Next.js" directly, and describes a workflow where a designer "iterates with the design engineer directly in code" and "skips the traditional handoff entirely." Intercom's Senior Product Designer role lists "Vercel" among its tools. This framework-and-platform pairing is where the "designer who ships production front end" role is most concretely defined.

Next.js is also, simply, the most common way React is built for real products now. Plain React (your Vite app) is great for learning and for single-page tools, but most shipping products use a framework on top of it that handles routing, performance and deployment. Next.js is that framework. Learning it is learning the environment the jobs actually work in — and Vercel makes deploying it as easy as the GitHub Pages step you already did in Phase 0.

## What Next.js adds to React

Next.js is React plus the things every real app needs, which plain React makes you assemble yourself:

- **Routing by folders.** In your Vite app, showing a second page meant wiring up a router by hand. In Next.js, a folder *is* a route. Make a folder `app/about/` with a `page.tsx` inside, and `/about` exists. This is the single biggest day-one difference, and it is delightfully simple.
- **Rendering on the server.** Next.js can render pages on the server before sending them, so the user gets content instantly instead of a blank page that then loads. This is a large performance and SEO win, and it is mostly automatic. (It is why recruiters can Google a Next.js site and find its content — the page arrives already filled in.)
- **Built-in optimisation.** Image optimisation, font loading, code-splitting and more come configured, feeding directly into the Web Vitals of Skill 17.

You do not need to master all of this now. The two things to actually learn are: folder-based routing, and the deploy. The rest you grow into.

## The App Router and Server Components

Modern Next.js uses the **App Router** — the `app/` folder — and by default its components are **Server Components**: they run on the server, which makes them fast and lets them fetch data directly. When a component needs interactivity (state, `onClick`, the hooks from Skill 9), you opt it into being a **Client Component** by putting `"use client"` at the top of the file.

The rule of thumb that keeps this simple: **components are server-rendered by default; add `"use client"` only to the ones that need state or event handlers.** Your typed `Button` with an `onClick` needs `"use client"`. A static header does not. This is the one new concept in Next.js worth slowing down for, and it is a two-word annotation once you see it.

```tsx
"use client";                // this component needs interactivity

import { useState } from "react";

export function Counter() {
  const [n, setN] = useState(0);
  return <button onClick={() => setN(n + 1)}>Clicked {n}</button>;
}
```

## Creating and running a Next.js app

Using the `npx` scaffolding from Skill 06:

```bash
npx create-next-app@latest my-app     # answer: yes to TypeScript, App Router
cd my-app
npm run dev
```

Answer the prompts: yes to TypeScript (Skill 07), yes to the App Router. `npm run dev` starts it at `http://localhost:3000`. The structure you care about:

```
app/
  layout.tsx      # the shell wrapped around every page (nav, fonts, etc.)
  page.tsx        # the home page  ->  /
  about/
    page.tsx      # ->  /about
```

Adding a page is adding a folder with a `page.tsx`. That is the whole routing model.

## Deploying on Vercel

This is the part that feels like magic after Phase 0's GitHub Pages steps — and it is made by the same company that makes Next.js, so the fit is seamless.

1. Push your Next.js project to a GitHub repository (Skill 05).
2. Go to [vercel.com](https://vercel.com), sign in with GitHub, and click "Import Project."
3. Select your repository. Vercel detects Next.js automatically — no configuration.
4. Click "Deploy." In under a minute you have a live URL.

From then on, **every push to your `main` branch deploys automatically**, and every pull request gets its own live preview URL. This is the workflow the Vercel posting describes: you change code, push, and the change is live — no manual build, no upload. The preview-per-PR part is especially powerful for a designer, because a reviewer (or you) can *see the actual running change* on a real URL before merging, which is the code-native version of sharing a Figma prototype link.

## A worked example

A minimal two-page Next.js app with a shared layout and one interactive component — enough to understand routing, the server/client split, and deployment. In a fresh `create-next-app` project:

`app/layout.tsx` (the shell around every page):

```tsx
export default function RootLayout({ children }: { children: React.ReactNode }) {
  return (
    <html lang="en">
      <body style={{ fontFamily: "system-ui", maxWidth: 640, margin: "40px auto" }}>
        <nav style={{ display: "flex", gap: 16, marginBottom: 24 }}>
          <a href="/">Home</a>
          <a href="/about">About</a>
        </nav>
        {children}
      </body>
    </html>
  );
}
```

`app/page.tsx` (a Server Component — no interactivity needed):

```tsx
import { Counter } from "./Counter";

export default function Home() {
  return (
    <main>
      <h1>Becoming a Design Engineer</h1>
      <p>This page is rendered on the server. The button below is a Client Component.</p>
      <Counter />
    </main>
  );
}
```

`app/Counter.tsx` (a Client Component — it has state):

```tsx
"use client";
import { useState } from "react";

export function Counter() {
  const [n, setN] = useState(0);
  return <button onClick={() => setN(n + 1)}>Clicked {n} times</button>;
}
```

`app/about/page.tsx` (a second route, for free):

```tsx
export default function About() {
  return (
    <main>
      <h1>About</h1>
      <p>This page exists only because the folder app/about/ contains a page.tsx.</p>
    </main>
  );
}
```

Run `npm run dev` and visit `/` and `/about`. Two routes exist because two folders have a `page.tsx`. The home page is server-rendered (view source and its text is already there — that is the SEO win), while the `Counter` is interactive because of its `"use client"` line. Push it to GitHub, import to Vercel, deploy — and you have a live, professional-grade site. Compare the effort to Phase 0's GitHub Pages chapter: the concept is the same (push code, get a live URL), but now you are shipping a real React application with routing and server rendering, and every future push ships itself.

## Common mistakes

**`useState`/`onClick` throws an error about the server** — the component uses interactivity but is a Server Component. Add `"use client"` at the very top of the file.

**Everything is a Client Component** — slapping `"use client"` on every file throws away the server-rendering benefit. Add it only where state or events are actually used; keep the rest on the server.

**Confusing the two React worlds** — your Vite app and a Next.js app are both React, but Next.js adds routing and the server/client split. Do not expect Vite patterns (like a hand-wired router) to carry over; use the Next.js way.

**Deploy fails on Vercel but works locally** — usually a TypeScript error the local dev server tolerated but the production build does not. Run `npm run build` locally first; it catches these before you push.

## Resources

- **Written — [Next.js: Learn (the official interactive course)](https://nextjs.org/learn)**. A free, hands-on course that builds a real app with routing, data and deployment. Chosen because it is made by the Next.js team, stays current with the App Router, and ends with deploying to Vercel — the exact arc of this skill.
- **Video — [Next.js Full Course: Production Deployment to Vercel](https://www.youtube.com/watch?v=SJzBHY9DZJo)**. A walkthrough that ends in a real Vercel deployment. Chosen because it connects the framework to the platform, which is the pairing the job market rewards.

## Exercise

Build and deploy a small multi-page Next.js app.

Acceptance criteria — you are done when:

- [ ] You scaffolded a Next.js app with `create-next-app` (TypeScript, App Router) and it runs with `npm run dev`.
- [ ] It has at least two routes created by the folder structure (e.g. `/` and `/about`), sharing a layout with navigation.
- [ ] It has at least one **Client Component** (`"use client"`) with interactivity, and at least one Server Component, and you can explain why each is which.
- [ ] The project is on GitHub and deployed to Vercel at a live URL, with automatic deploys on push confirmed (push a change, watch it go live).
- [ ] `npm run build` completes locally with no errors before you deploy.

## By now you should be able to

- [ ] Explain what Next.js adds on top of React.
- [ ] Create routes with the App Router's folder structure.
- [ ] Decide when a component needs `"use client"` and when it should stay a Server Component.
- [ ] Deploy a Next.js app to Vercel and rely on push-to-deploy.
- [ ] Describe the "no handoff" workflow the Vercel role hires for.

## My notes

*Fill these in by hand as you go.*

- **Date learned:**
- **What clicked:**
- **Still unclear:**
