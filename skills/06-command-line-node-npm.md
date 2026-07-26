# Skill 06: The command line, Node and npm

Phase 2 · Working like an engineer. Prerequisite: [Skill 05, Git and GitHub for teams](05-git-and-github-for-teams.md). Next: [Skill 07, TypeScript fundamentals](07-typescript-fundamentals.md).

Phase 0 kept your whole project to three files you could open by double-clicking. That was a deliberate, honest simplification, and it got you a real published site. But every tool from here on — TypeScript, React, Storybook, Next.js — lives in a different world: one of a **terminal**, a runtime called **Node**, and a package manager called **npm**. This skill is the bridge from "three hand-written files" to a real developer environment. It is unglamorous and it unlocks everything after it.

## Why this matters for a product designer

Amazon's Design Technologist role lists "NodeJS." React job descriptions routinely list npm/yarn and VS Code as basic tooling. None of these appear in a posting as the headline skill, because they are assumed — the way "can use a computer" is assumed. That is precisely why you need them: they are the floor you stand on to do everything the postings *do* headline. Angela Yu's bootcamp, used here only for sequencing, introduces Node and npm right before React for the same reason. You cannot run a React project without them.

The honest framing: this skill will feel like a step backwards into a text-only interface after the visual comfort of Figma and the browser. Push through it. On the other side, installing a professional tool takes one command, and the fear of the terminal — which the tutorial noted you started with — is gone for good.

## The terminal, revisited

You met the Terminal in Phase 0: a place to type commands instead of clicking. You used `open index.html` and some `git` commands. Now widen that a little, because you will live here.

The terminal always has a **current folder** (your "working directory"). Commands act on that folder. The handful you need daily:

```bash
pwd            # print working directory — where am I?
ls             # list the files here
cd my-project  # change directory into my-project
cd ..          # go up one level
```

That is genuinely most of it. `cd` into your project, and every other command runs in the right place. If a tutorial ever says "run this in your project," it means: `cd` there first, then run it.

## What Node is

Your browser runs JavaScript — that is how the weather app worked. **Node.js** is JavaScript running *outside* the browser, on your computer directly. Same language, no web page. It exists because developers wanted to use JavaScript for things that are not a web page: build tools, servers, command-line programs, and — crucially for you — the machinery that turns modern React/TypeScript code into something a browser can run.

You install Node once, from [nodejs.org](https://nodejs.org) (take the "LTS" version — Long Term Support, the stable one). Check it worked:

```bash
node --version    # e.g. v22.3.0
```

Now you can run any JavaScript file directly:

```bash
node weather-summary.js
```

That runs the file from Skill 01 and prints its `console.log` output straight to the terminal — no browser, no HTML. This is how you will test small pieces of logic quickly for the rest of your career.

## What npm is

Installing Node also installs **npm** — the Node Package Manager. A **package** is a bundle of someone else's code you can drop into your project: React is a package, Storybook is a package, a date-formatting library is a package. npm is how you install them, and how you run the commands they provide.

Two ideas make sense of it.

**`package.json`** is a small file at the root of every real project. It lists what the project depends on and defines shortcut commands. It is the project's manifest — the equivalent of a Figma file's fonts-and-libraries list, but for code. You create one with:

```bash
npm init -y     # -y accepts all the defaults
```

**`node_modules`** is the folder where npm puts the actual downloaded package code. It gets large, you never edit it by hand, and — importantly — you never commit it to Git. It is rebuilt from `package.json` on any machine with one command. (This is why real projects have a `.gitignore` line for `node_modules`, which you saw referenced in Phase 0.)

## The commands you will actually run

**Install a package into your project:**

```bash
npm install date-fns
```

This downloads `date-fns` into `node_modules` and records it in `package.json`. Now your code can `import` from it.

**Install everything a project needs** (for example, right after you `git clone` a teammate's project):

```bash
npm install
```

With no package name, `npm install` reads `package.json` and downloads *everything* listed. This is the first thing you run on any project you did not create. It is why you can clone a huge React app and get it running without hunting down dependencies by hand.

**Run a project's commands.** Projects define named scripts in `package.json`, like `dev`, `build`, and `test`. You run them with:

```bash
npm run dev      # usually starts a live local development server
npm run build    # usually produces the optimised files for deployment
npm test         # runs the test suite
```

When Skill 08 says "start the React app," it means `npm run dev`. When Skill 16 talks about building for deployment, it means `npm run build`. These three commands recur across every project you will touch.

**Run a tool once without installing it permanently** with `npx`:

```bash
npx create-next-app my-app
```

`npx` fetches and runs a command-line tool on the spot. This is how nearly every modern framework is scaffolded — you will use `npx` to create your first React and Next.js apps in later skills.

## A worked example

Turn a folder into a real Node project, install a package, and use it. Every command in order.

```bash
# 1. Make and enter a project folder
mkdir date-demo
cd date-demo

# 2. Create package.json
npm init -y

# 3. Install a real, popular date library
npm install date-fns
```

Now create a file called `demo.mjs` (the `.mjs` extension tells Node to use `import`):

```js
import { format, addDays } from "date-fns";

const today = new Date();
const nextWeek = addDays(today, 7);

console.log("Today:     ", format(today, "EEE, d MMM yyyy"));
console.log("Next week: ", format(nextWeek, "EEE, d MMM yyyy"));
```

Run it:

```bash
node demo.mjs
```

You will see two nicely formatted dates printed to the terminal. Look at what just happened: you pulled in professional code written by strangers (`date-fns`), imported two specific functions from it, and ran the result with Node — no browser anywhere. That is the entire model of modern development in one small exercise. Open `package.json` and you will see `date-fns` listed under `dependencies`; that record is what lets anyone else run `npm install` and get exactly what you have.

## Common mistakes

**`command not found: node`** — Node is not installed, or the terminal was open before you installed it. Install from nodejs.org and open a fresh terminal window.

**`Cannot find module 'date-fns'`** — you skipped `npm install`, or you are in the wrong folder. Run `npm install` in the folder that has the `package.json`.

**You committed `node_modules` to Git** — it is huge and machine-specific. Add `node_modules` to `.gitignore`; the folder is disposable and rebuilt by `npm install`.

**`import` throws `Cannot use import statement outside a module`** — Node needs a hint that you are using modules. Name the file `.mjs`, or add `"type": "module"` to `package.json`.

**Pasting `npm` commands into the wrong place** — npm commands go in the terminal, not into a JavaScript file. If you see `SyntaxError` on the word `npm`, that is what happened.

## Resources

- **Written — [MDN: Command line crash course](https://developer.mozilla.org/en-US/docs/Learn_web_development/Getting_started/Environment_setup/Command_line)**. A calm, designer-friendly introduction to the terminal and to Node/npm, aimed at exactly your background. Chosen because it assumes no computer-science vocabulary and explains *why* the tools exist.
- **Video — [NPM Crash Course (Traversy Media)](https://www.youtube.com/watch?v=jHDhaSSKmB0)**. A focused walk through `package.json`, installing packages, `node_modules` and scripts. Chosen because it demystifies the one file (`package.json`) and one folder (`node_modules`) that confuse every newcomer.

## Exercise

Set up a real Node project from scratch and use an installed package, without copying the worked example verbatim.

Acceptance criteria — you are done when:

- [ ] You can, from memory, `cd` into a folder, run `npm init -y`, and explain what `package.json` is for.
- [ ] You installed a package of your choice from npm (try `chalk` for coloured terminal text, or `nanoid` for random IDs) and it appears under `dependencies` in `package.json`.
- [ ] You wrote a small script that `import`s from that package and produces output when run with `node`.
- [ ] You added a `.gitignore` containing `node_modules`, and confirmed with `git status` that the folder is not tracked.
- [ ] You added a custom script to `package.json` (e.g. `"start": "node demo.mjs"`) and ran it with `npm run start`.

## By now you should be able to

- [ ] Navigate folders in the terminal with `pwd`, `ls` and `cd`.
- [ ] Explain what Node is and run a `.js`/`.mjs` file with it.
- [ ] Say what `package.json` and `node_modules` are, and why one is committed and the other is not.
- [ ] Install packages and run project scripts with `npm install`, `npm run` and `npx`.
- [ ] Get an unfamiliar project running with `npm install` then `npm run dev`.

## My notes

*Fill these in by hand as you go.*

- **Date learned:**
- **What clicked:**
- **Still unclear:**
