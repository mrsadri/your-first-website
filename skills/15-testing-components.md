# Skill 15: Testing components and accessibility

Phase 4 · Design systems and production craft. Prerequisite: [Skill 14, Motion and micro-interactions](14-motion-and-microinteractions.md). Next: [Skill 16, Next.js and deploying on Vercel](16-nextjs-and-vercel.md).

Testing is how you know your components still work after you change something — automatically, in seconds, instead of by clicking through the app hoping you did not break anything. It is also, done right, how you guarantee your components stay accessible. This is the skill that turns "it worked when I built it" into "it provably still works."

## Why this matters for a product designer

The UXPin Design System Engineer guide lists "automated testing frameworks (Jest, Mocha)" among the hard skills and "Quality Assurance: Implement automated testing for UI components" among the responsibilities. Aggregated UX Engineer listings ask for unit testing with Jest. In design-system practice, automated accessibility checks (axe) are run in CI to gate pull requests. The evidence places testing between required and preferred depending on seniority — solidly expected for anyone maintaining shared components.

For a designer, there is a specific reason to care beyond the checkbox. A design system's components are used by dozens of other people; if you change a `Button` and quietly break its disabled state, it breaks everywhere, for everyone. Tests are what let you improve shared components confidently. And because the best way to test UI is *the way a user experiences it* — find the button by its label, click it, check what appears — testing turns out to be deeply aligned with how you already think about interfaces.

## The mental model: describe expected behaviour, let the machine check it

A **test** is a small piece of code that runs your component, does something to it, and asserts that the result is what you expected. If the assertion holds, the test passes; if a future change breaks it, the test fails and tells you exactly what and where. You write the expectation once; it is checked forever, on every change.

Two tools do the work, and they pair up:

- **Vitest** (or **Jest**) is the *test runner* — it finds your test files, runs them, and reports pass/fail. Vitest is the modern default for Vite projects (Skill 08); Jest is the long-standing equivalent the postings name. They are near-identical to use.
- **React Testing Library** (RTL) renders your component and lets you interact with it *as a user would* — find things by their visible text or accessible role, click, type — rather than by poking at internal implementation.

RTL's guiding principle is worth stating because it shapes everything: **test what the user experiences, not how the component is built inside.** You find a button by its label, not by a CSS class or internal variable. This makes tests resistant to refactoring (you can rewrite the component's internals and the test still passes if the behaviour is unchanged) and — the happy accident — it makes tests that double as accessibility checks, because finding elements "the way a user would" only works if the component is accessible in the first place.

## Anatomy of a test

Setup for a Vite React project (Skill 08):

```bash
npm install -D vitest @testing-library/react @testing-library/jest-dom jsdom
```

A test file sits next to the component as `Component.test.tsx`. Here is one for the typed `Button` from Skill 11:

```tsx
import { render, screen } from "@testing-library/react";
import userEvent from "@testing-library/user-event";
import { expect, test, vi } from "vitest";
import { Button } from "./Button";

test("renders its label", () => {
  render(<Button label="Show forecast" onClick={() => {}} />);
  // find the button by its accessible role and name — the way a user/screen reader does
  expect(screen.getByRole("button", { name: "Show forecast" })).toBeInTheDocument();
});

test("calls onClick when clicked", async () => {
  const handleClick = vi.fn();          // a fake function that records calls
  render(<Button label="Go" onClick={handleClick} />);

  await userEvent.click(screen.getByRole("button", { name: "Go" }));

  expect(handleClick).toHaveBeenCalledOnce();
});

test("does not call onClick when disabled", async () => {
  const handleClick = vi.fn();
  render(<Button label="Go" onClick={handleClick} disabled />);

  await userEvent.click(screen.getByRole("button", { name: "Go" }));

  expect(handleClick).not.toHaveBeenCalled();
});
```

Read the shape, because every test follows it — often called **Arrange, Act, Assert**:

- **Arrange:** `render(...)` puts the component in a test-only DOM.
- **Act:** `userEvent.click(...)` does what a user would do.
- **Assert:** `expect(...).toHaveBeenCalledOnce()` states what should now be true.

`screen.getByRole("button", { name: "Show forecast" })` is the heart of it: it finds the button *by its accessible role and name* — exactly how a screen reader locates it. If your button were a clickable `<div>` (the Skill 04 anti-pattern), this query would fail, and the test would be telling you about a real accessibility bug. `vi.fn()` is a stand-in function that records whether and how it was called, which is how you check that an event handler fired.

Run them with:

```bash
npx vitest        # watches files and re-runs on save
```

## Automated accessibility testing

You can go further and assert that a component has *no* accessibility violations, using the same `axe` engine from Skill 04, wired into a test:

```tsx
import { render } from "@testing-library/react";
import { axe } from "vitest-axe";
import { expect, test } from "vitest";
import { SearchBar } from "./SearchBar";

test("has no accessibility violations", async () => {
  const { container } = render(<SearchBar />);
  const results = await axe(container);
  expect(results).toHaveNoViolations();
});
```

This runs an automated audit — missing labels, insufficient contrast in markup, missing roles — and fails the test if anything is wrong. Put this on your shared components and accessibility stops being a thing you remember to check and becomes a thing that cannot regress without a red test. That is what "gating PRs on accessibility metrics" means in the job descriptions, and it is a genuinely strong thing for a designer to have built.

## What is worth testing (and what is not)

You cannot and should not test everything. A useful hierarchy for the components you own:

- **Do test** behaviour that matters and could break: does the button call its handler, does the form show an error for empty input, does the toggle switch state, does the component have no accessibility violations.
- **Do not test** styling details, exact pixel values, or framework internals. That is brittle and low-value; Storybook's visual tools (Skill 13) cover appearance better than assertions do.
- **Especially test** the shared, reused components in your design system, because their blast radius is the whole app.

## A worked example

A tested, accessible search input — the weather app's search, as a testable unit. `src/SearchBar.tsx`:

```tsx
import { useState } from "react";

interface SearchBarProps {
  onSearch: (city: string) => void;
}

export function SearchBar({ onSearch }: SearchBarProps) {
  const [city, setCity] = useState("");
  const [error, setError] = useState("");

  function submit() {
    if (city.trim() === "") {
      setError("Please enter a city.");
      return;
    }
    setError("");
    onSearch(city.trim());
  }

  return (
    <div>
      <label htmlFor="city">City</label>
      <input id="city" value={city} onChange={(e) => setCity(e.target.value)} />
      <button onClick={submit}>Search</button>
      {error && <p role="alert">{error}</p>}
    </div>
  );
}
```

`src/SearchBar.test.tsx`:

```tsx
import { render, screen } from "@testing-library/react";
import userEvent from "@testing-library/user-event";
import { expect, test, vi } from "vitest";
import "@testing-library/jest-dom";
import { SearchBar } from "./SearchBar";

test("shows an error and does not search when empty", async () => {
  const onSearch = vi.fn();
  render(<SearchBar onSearch={onSearch} />);

  await userEvent.click(screen.getByRole("button", { name: "Search" }));

  expect(screen.getByRole("alert")).toHaveTextContent("Please enter a city.");
  expect(onSearch).not.toHaveBeenCalled();
});

test("searches with the typed city", async () => {
  const onSearch = vi.fn();
  render(<SearchBar onSearch={onSearch} />);

  await userEvent.type(screen.getByLabelText("City"), "Berlin");
  await userEvent.click(screen.getByRole("button", { name: "Search" }));

  expect(onSearch).toHaveBeenCalledWith("Berlin");
});
```

Run `npx vitest`. Two tests pass, and they encode real product behaviour: empty input shows an alert and does not search; a valid city searches with the right value. Notice `getByLabelText("City")` — it finds the input *through its label*, which only works because the component is accessible (Skill 04's real-`<label>` rule). The tests and the accessibility reinforce each other. Now change the component — rename a variable, restructure the JSX — and as long as the behaviour holds, the tests stay green. Break the behaviour, and they tell you instantly. That safety net is what lets you maintain shared components without fear.

## Common mistakes

**Testing implementation details** — asserting on internal state or CSS classes. It breaks on every refactor and tests nothing a user cares about. Query by role, label and text.

**Querying by test IDs everywhere** — `getByTestId` is an escape hatch, not the default. Prefer `getByRole` and `getByLabelText`; if you *can't* find an element that way, that is often an accessibility smell worth fixing.

**Forgetting `await`** — user events and async updates need `await`, or the assertion runs before the UI updates and fails confusingly.

**Testing everything** — chasing 100% coverage on trivial code wastes time. Test behaviour and shared components; skip styling and glue.

## Resources

- **Written — [Testing Library: React Testing Library docs](https://testing-library.com/docs/react-testing-library/intro/)** (with [Vitest's Getting Started](https://vitest.dev/guide/)). The authoritative sources for the two tools. Chosen because RTL's docs teach the "test like a user" philosophy that makes tests both robust and accessibility-aligned.
- **Video — [React Testing for Beginners: Start Here!](https://www.youtube.com/watch?v=8Xwq35cPwYg)**. A from-scratch introduction using React Testing Library with Vitest/Jest. Chosen because it starts at the beginning — what a test even is — and builds to the query-by-role approach this skill teaches.

## Exercise

Write tests for two components you have built, including an accessibility assertion.

Acceptance criteria — you are done when:

- [ ] Vitest (or Jest) and React Testing Library are installed and `npx vitest` runs your tests.
- [ ] You have tests for at least two components, using `getByRole` / `getByLabelText` to find elements the way a user would — not by class or test ID.
- [ ] At least one test simulates a user interaction (`userEvent.click`/`type`) and asserts on the resulting behaviour, using `vi.fn()`/`jest.fn()` to verify a callback fired (or did not).
- [ ] At least one test asserts **no accessibility violations** using an axe integration.
- [ ] Deliberately break a component and confirm a test goes red and names the problem; then fix it and confirm green.

## By now you should be able to

- [ ] Explain what a test is and the Arrange–Act–Assert shape.
- [ ] Write RTL tests that query by role and label, and simulate user events.
- [ ] Use a mock function to verify a callback prop fired.
- [ ] Add an automated accessibility assertion to a component.
- [ ] Judge what is worth testing and what is not.

## My notes

*Fill these in by hand as you go.*

- **Date learned:**
- **What clicked:**
- **Still unclear:**
