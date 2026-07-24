# Chapter 4: Adding JavaScript

Your page has structure and appearance. It does not do anything. Pressing the button achieves precisely nothing, because nothing has been told to listen for the press.

This chapter adds the third file and the third idea: behaviour.

## What JavaScript is

**JavaScript** is a full programming language that runs inside the browser. Where HTML describes what exists and CSS describes how it looks, JavaScript describes what happens.

It can read what a visitor typed, change text on the page, add and remove elements, react to clicks and key presses, and, from Chapter 5 onwards, go and fetch data from another computer over the internet.

The mental model to hold: HTML and CSS are read once when the page loads and then they sit there. JavaScript keeps running the whole time the page is open, waiting for things to happen.

## Connecting the third file

Same problem as Chapter 3: the HTML does not know `script.js` exists until you say so. But the tag and its position are different.

Add this line to `index.html`, immediately before the closing `</body>` tag:

```html
    <script src="script.js"></script>
```

`src` stands for source, and works exactly like `href` did: a relative path to a file in the same folder.

Two things about this line surprise people.

**Why it needs a closing tag.** A `script` element can hold code written directly between its tags. Because of that possibility, it always requires a closing tag, even when you have used `src` and left the middle empty. Writing `<script src="script.js">` alone will break your page in confusing ways.

**Why it goes at the bottom.** The browser reads the HTML from top to bottom, building the page as it goes. If the script ran while it was still near the top, the button would not exist yet, and your code would go looking for a button that has not been created. By putting the script last, you guarantee everything it needs is already there. This is the cause of a large share of "it says my element is null" problems, and putting the script at the bottom avoids it entirely.

## Three ideas before you write code

**Variables.** A variable is a name for a value, so you can refer to it later.

```js
const cityInput = document.getElementById("city-input");
```

`const` creates a name that will not be reassigned. There is also `let` for names whose value changes. Prefer `const` and only reach for `let` when you actually need to change the value; it makes your intent obvious to whoever reads the code.

**Finding elements.** `document` represents your whole page. `document.getElementById("city-input")` searches it for the element whose id is `city-input` and hands it back to you. This is exactly why you put ids on things in Chapter 2. Without an id you have nothing to grab.

**Functions and events.** A **function** is a block of instructions with a name, saved up to be run later rather than immediately. An **event** is something that happens: a click, a key press, a page finishing loading. You connect the two by saying "when this event happens on this element, run this function". That connection is called an **event listener**, and it is the heart of how interactive pages work.

## Writing the script

Open `script.js` and write this:

```js
const cityInput = document.getElementById("city-input");
const searchButton = document.getElementById("search-button");
const results = document.getElementById("results");

function handleSearch() {
  const cityName = cityInput.value.trim();

  if (cityName === "") {
    alert("Type a city name first.");
    return;
  }

  alert("You asked for the weather in " + cityName);

  results.textContent = "The forecast for " + cityName + " will appear here.";
  playFadeIn();
}

function playFadeIn() {
  results.classList.remove("fade-in");
  void results.offsetWidth;
  results.classList.add("fade-in");
}

searchButton.addEventListener("click", handleSearch);
```

Save, reload, type a city and press the button. A dialog appears. Dismiss it and a line of text has appeared below, fading gently into place.

That is your first working interaction. Take a moment with it, because everything in the rest of the tutorial is a variation on this shape: something happens, code runs, the page changes.

### Reading the code line by line

**The three `const` lines at the top**
Find the three elements you will need and keep a reference to each. Doing this once at the top, rather than searching the page again inside every function, is both faster and easier to read.

**`cityInput.value`**
Every input element has a `value` property holding whatever is currently typed in it. Reading it gives you the text. Setting it would change what is in the box.

**`.trim()`**
Removes spaces from the start and end of the text. People type stray spaces constantly, especially on phones where autocorrect adds one after a word. Without `trim`, a search for `"Berlin "` may fail against a service expecting `"Berlin"`. Trimming input is a habit worth forming immediately.

**`if (cityName === "") { ... }`**
An `if` statement runs the block in braces only when the condition in parentheses is true. `===` means "is exactly equal to". Note that it is three equals signs; one is assignment and two is a looser comparison you should avoid. `""` is an empty piece of text, so this reads: if the trimmed text is empty, do the following.

**`alert(...)`**
Shows a blocking dialog box. It is crude, it freezes the whole page until dismissed, and no real website should use it for anything a user sees. It is included here for one reason: it is the fastest possible way to prove that your code ran. When you are learning, "did this line execute at all?" is a question you will ask constantly, and `alert` answers it instantly. In Chapter 6 you will replace both of these alerts with proper on page messages, which is how it should be done.

**`return;`**
Stops the function immediately. Nothing after it runs. Here it means: the box was empty, we have complained about it, there is no point continuing. This pattern, checking for a bad case and leaving early, keeps the rest of the function simple because by the time you get past it you know you have a real value.

**`+` between pieces of text**
Joins them end to end. `"Hello " + "world"` produces `"Hello world"`. Watch your spaces, since `"Hello" + "world"` gives `"Helloworld"`.

**`results.textContent = "..."`**
`textContent` is the text inside an element. Reading it tells you what is there; assigning to it replaces the contents. This is the simplest way to change what is on a page, and you just changed your page from JavaScript.

**`searchButton.addEventListener("click", handleSearch);`**
The connection. Read it as: on `searchButton`, listen for the `click` event, and when it happens, run `handleSearch`.

Notice there are no parentheses after `handleSearch` here. `handleSearch()` with parentheses means "run this function right now and use its result". `handleSearch` without them means "the function itself". You are handing over the function so the browser can run it later. Adding parentheses by mistake makes the code run once immediately on page load and then never again on click, which is a genuinely confusing bug the first time you meet it.

## The motion

You called `playFadeIn()`, but you have not defined what fading in looks like. Motion is appearance, so it belongs in CSS. JavaScript's job is only to decide *when*.

Add this to the end of `style.css`:

```css
#results {
  margin-top: 24px;
}

.fade-in {
  animation: fade-in 400ms ease-out;
}

@keyframes fade-in {
  from {
    opacity: 0;
    transform: translateY(8px);
  }
  to {
    opacity: 1;
    transform: translateY(0);
  }
}

@media (prefers-reduced-motion: reduce) {
  .fade-in {
    animation: none;
  }
}
```

**`@keyframes fade-in { from { } to { } }`**
Defines an animation and gives it the name `fade-in`. `from` is the starting state and `to` is the ending state. The browser works out every frame in between for you.

**`opacity: 0` to `opacity: 1`**
Opacity is how solid something is. Zero is fully transparent, one is fully solid. So the element starts invisible and becomes visible.

**`transform: translateY(8px)` to `translateY(0)`**
Moves the element 8 pixels down at the start and back to its true position at the end, so it appears to drift upward into place. Fading alone is fine; a small movement alongside it reads as more intentional. Keep the distance small. Large movements draw attention to the animation rather than to the content.

**`animation: fade-in 400ms ease-out;`**
Applies the named animation whenever an element has this class: run `fade-in`, take 400 milliseconds, and use `ease-out` timing, which starts quickly and slows at the end. That deceleration is what makes motion feel physical rather than mechanical. Four hundred milliseconds is a good default. Much longer and the interface feels sluggish.

**`@media (prefers-reduced-motion: reduce)`**
A **media query** applies a set of rules only under certain conditions. This one asks the operating system whether the person has switched on the reduce motion accessibility setting, and if they have, it removes the animation. Some people get motion sick or find animation distracting to the point of being unusable, and they have told their computer so. Respecting that takes three lines. Include them in everything you ever build.

### The strange line in the middle

```js
results.classList.remove("fade-in");
void results.offsetWidth;
results.classList.add("fade-in");
```

`classList` is the list of CSS classes on an element, and it has `add`, `remove`, `toggle` and `contains`. Adding a class from JavaScript is how you connect behaviour back to appearance: the code decides when, the stylesheet decides what.

The awkward part is the middle line. An animation runs once when the class is added. If the class is already there from a previous search, adding it again changes nothing and no animation plays. So you remove it first. But browsers batch up changes for efficiency, and remove followed immediately by add gets collapsed into no change at all.

Reading `offsetWidth` asks the browser a question it cannot answer without laying the page out right now. That forces the pending change to be applied, so the removal genuinely happens before the addition. `void` in front simply says "I am reading this for the side effect and discarding the answer".

You do not need to memorise this. You do need to know it exists, because the first time you write an animation that plays once and then never again, you will remember there was a trick, and you will find it.

## Complete code at the end of this chapter

**`index.html`**

```html
<!DOCTYPE html>
<html lang="en">
  <head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <link rel="stylesheet" href="style.css">
    <title>Seven Day Weather</title>
  </head>
  <body>
    <main>
      <h1>Seven Day Weather</h1>
      <p>Type a city and see the temperatures for the week ahead.</p>

      <div class="search">
        <label for="city-input">City</label>
        <input id="city-input" type="text" placeholder="Berlin">
        <button id="search-button" type="button">Show forecast</button>
      </div>

      <p id="status"></p>

      <div id="results"></div>
    </main>

    <script src="script.js"></script>
  </body>
</html>
```

**`style.css`**

```css
body {
  font-family: system-ui, sans-serif;
  background-color: #f2f5f7;
  color: #1c2b33;
  margin: 0;
  padding: 32px 16px;
}

main {
  max-width: 640px;
  margin: 0 auto;
}

h1 {
  font-size: 32px;
  margin: 0 0 8px;
}

.search {
  display: flex;
  flex-wrap: wrap;
  gap: 8px;
  align-items: center;
  margin: 24px 0;
}

.search input {
  flex: 1 1 200px;
  padding: 10px 12px;
  font-size: 16px;
  border: 1px solid #b9c6ce;
  border-radius: 6px;
  background-color: #ffffff;
}

.search button {
  padding: 10px 16px;
  font-size: 16px;
  border: none;
  border-radius: 6px;
  background-color: #0b6b8f;
  color: #ffffff;
  cursor: pointer;
}

.search button:hover {
  background-color: #095670;
}

#results {
  margin-top: 24px;
}

.fade-in {
  animation: fade-in 400ms ease-out;
}

@keyframes fade-in {
  from {
    opacity: 0;
    transform: translateY(8px);
  }
  to {
    opacity: 1;
    transform: translateY(0);
  }
}

@media (prefers-reduced-motion: reduce) {
  .fade-in {
    animation: none;
  }
}
```

**`script.js`**

```js
const cityInput = document.getElementById("city-input");
const searchButton = document.getElementById("search-button");
const results = document.getElementById("results");

function handleSearch() {
  const cityName = cityInput.value.trim();

  if (cityName === "") {
    alert("Type a city name first.");
    return;
  }

  alert("You asked for the weather in " + cityName);

  results.textContent = "The forecast for " + cityName + " will appear here.";
  playFadeIn();
}

function playFadeIn() {
  results.classList.remove("fade-in");
  void results.offsetWidth;
  results.classList.add("fade-in");
}

searchButton.addEventListener("click", handleSearch);
```

## How to see errors

From here on your code can fail silently, so you need to be able to see what went wrong. Every browser has a built in panel for this.

In your browser, right click anywhere on the page and choose **Inspect**, then click the **Console** tab. Alternatively press `Command + Option + J` in Chrome or `Command + Option + C` in Safari, after enabling the Develop menu in Safari's settings.

The Console is where JavaScript reports its problems. If your code does nothing and you do not know why, the answer is nearly always sitting there in red.

You can also print your own messages to it:

```js
console.log("The city was:", cityName);
```

Nothing appears on the page, but the value shows up in the Console. This is the single most useful debugging technique in web development, and professionals use it every day.

## Common mistakes

**`Uncaught TypeError: Cannot read properties of null (reading 'addEventListener')`**
Read it as: you asked for an element, got nothing back, and then tried to use that nothing. Either the id in your JavaScript does not exactly match the id in your HTML, including capital letters, or your `<script>` tag is in the `head` instead of at the bottom of the `body` and the element did not exist yet when the code ran.

**Nothing at all happens when you click**
Check the Console first. If it is empty, your `script.js` is probably not connected: confirm the `<script src="script.js"></script>` line exists, is spelled correctly, and has a closing tag.

**The alert fires once as soon as the page loads, and never on click**
You wrote `addEventListener("click", handleSearch())` with parentheses. Remove them.

**`Uncaught SyntaxError: Unexpected token`**
A missing bracket, brace or quote. The Console tells you the line number. The real mistake is often on the line before the one reported, because that is where the thing you failed to close was opened.

**The animation plays the first time and never again**
You left out the `void results.offsetWidth` line, or the class was never removed.

**The text appears but does not fade**
The class name in JavaScript and the selector in CSS do not match, or you forgot to save `style.css`.

**Your code works but the Console shows a warning about the file being loaded twice**
You added the `script` tag in both the head and the body. Keep only the one at the bottom.

## By now you should be able to

- [ ] Explain the roles of HTML, CSS and JavaScript in one sentence each.
- [ ] Link a JavaScript file to a page, and say why the tag goes at the bottom of the body.
- [ ] Store an element in a variable using `getElementById`.
- [ ] Read what a visitor typed with `.value`, and clean it up with `.trim()`.
- [ ] Write a function and attach it to a click with `addEventListener`.
- [ ] Explain why the function name has no parentheses in that call.
- [ ] Change text on the page from code.
- [ ] Trigger a CSS animation by adding a class from JavaScript.
- [ ] Open the Console and use `console.log` to inspect a value.

Next: [Chapter 5, Talking to an API](05-talking-to-an-api.md)
