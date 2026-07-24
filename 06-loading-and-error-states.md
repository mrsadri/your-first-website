# Chapter 6: Loading and error states

Your app works, as long as everything goes well. Everything does not always go well.

Try these three things with what you built in Chapter 5:

1. Search for `asdfgh`. Nothing happens. The page sits there looking exactly as it did before, giving you no reason to believe anything occurred at all.
2. Turn off your wifi and search for Berlin. Same silence.
3. Search on a slow connection. For two long seconds the page looks broken, and then results appear.

In all three cases the code did what it was told. The problem is that the person looking at the screen has no idea what is happening. This chapter fixes that, and it is the chapter that separates a demo from something you would let another human use.

## The states a screen can be in

Any part of an interface that gets its data from somewhere else can be in one of four states:

**Empty**, before anything has been asked for. The screen should say what to do next.

**Loading**, while the request is in flight. The screen should show that something is happening, and ideally what.

**Success**, when data has arrived. This is the state you built in Chapter 5, and it is the only one most beginners build.

**Error**, when something went wrong. The screen should say what failed and what the person can do about it.

Designing only the success state is the most common failure in beginner projects, and it is not a small omission. Most of the frustration people feel with software comes from the other three states being missing or badly done.

### What good state messages sound like

Three rules, and they are worth more than they look:

**Say what happened, not that you are sorry.** "We could not find a city called asdfgh" is useful. "Oops! Something went wrong :(" is not, because it tells the person nothing they can act on.

**Say what to do next.** If the city was not found, suggest checking the spelling. An error message that ends without a next step leaves the person stuck.

**Never blame the person.** "That city was not found" is a statement about the search. "Invalid input" is an accusation.

Also: never leave a screen blank while something is happening. Silence is the worst possible feedback, because it is indistinguishable from being broken.

## Handling failure in code

To show an error you first have to notice one, and there are three separate ways a request can fail. Your Chapter 5 code notices none of them.

**The request never arrives.** No connection, the server is down, the address is wrong. `fetch` itself fails. In JavaScript, that is called **throwing an error**.

**The request arrives and the server says no.** You get a response, but with a status code like 404 or 500. This one surprises people: `fetch` treats this as success, because the exchange worked. You reached the server and it answered. You have to check the status yourself, which is what `response.ok` is for. It is true for any 200 range status and false otherwise.

**The request succeeds and the data is not what you expected.** The lookup returned an empty list because that city does not exist. Nothing is broken; the answer is simply "nothing found". Only you can decide that this counts as a problem worth telling the user about.

### throw, try and catch

JavaScript's mechanism for this has three keywords.

**`throw new Error("message")`** stops the current function immediately and sends an error object upward to whoever called it. Use it when a function cannot do its job. Write the message for a human to read, because in this app it goes straight onto the screen.

**`try { } catch (error) { }`** is how you deal with one. Code inside `try` runs normally; if anything inside it throws, execution jumps straight to `catch`, and the error object is handed to you as `error`. Its `message` property holds the text you wrote.

The great advantage of this arrangement is that failure travels on its own path. Your success code stays a clean straight line of what should happen, and every possible failure lands in one place at the bottom.

**`finally { }`** is an optional third block that runs afterwards no matter what, whether things succeeded or failed. It is exactly right for cleanup, like switching the button back on.

## Writing it

Replace `script.js` with this. The structure is the same as Chapter 5; the additions are the checks, the status messages and the try block.

```js
const cityInput = document.getElementById("city-input");
const searchButton = document.getElementById("search-button");
const statusBox = document.getElementById("status");
const results = document.getElementById("results");

const GEOCODING_URL = "https://geocoding-api.open-meteo.com/v1/search";
const FORECAST_URL = "https://api.open-meteo.com/v1/forecast";

function setStatus(message, type) {
  statusBox.textContent = message;
  statusBox.className = type ? "is-" + type : "";
}

function setBusy(isBusy) {
  searchButton.disabled = isBusy;
  searchButton.textContent = isBusy ? "Loading" : "Show forecast";
  cityInput.disabled = isBusy;
}

async function findCity(cityName) {
  const url =
    GEOCODING_URL +
    "?name=" + encodeURIComponent(cityName) +
    "&count=1&language=en&format=json";

  let response;
  try {
    response = await fetch(url);
  } catch (networkError) {
    throw new Error("No connection. Check your internet and try again.");
  }

  if (!response.ok) {
    throw new Error("The city search is unavailable right now. Try again in a moment.");
  }

  const data = await response.json();

  if (!data.results || data.results.length === 0) {
    throw new Error('No city called "' + cityName + '" was found. Check the spelling.');
  }

  return data.results[0];
}

async function getForecast(latitude, longitude) {
  const url =
    FORECAST_URL +
    "?latitude=" + latitude +
    "&longitude=" + longitude +
    "&daily=temperature_2m_max,temperature_2m_min" +
    "&forecast_days=7" +
    "&timezone=auto";

  let response;
  try {
    response = await fetch(url);
  } catch (networkError) {
    throw new Error("No connection. Check your internet and try again.");
  }

  if (!response.ok) {
    throw new Error("The weather service is unavailable right now. Try again in a moment.");
  }

  const data = await response.json();

  if (!data.daily || !data.daily.time) {
    throw new Error("The weather service sent data we could not read.");
  }

  return data.daily;
}

function formatDay(dateText) {
  const date = new Date(dateText + "T12:00:00");
  return date.toLocaleDateString("en-US", {
    weekday: "short",
    day: "numeric",
    month: "short"
  });
}

function renderForecast(place, daily) {
  let html = '<p class="place">' + place.name + ", " + place.country + "</p>";
  html += '<ul class="day-list">';

  for (let i = 0; i < daily.time.length; i++) {
    html +=
      '<li class="day">' +
      '<p class="day-name">' + formatDay(daily.time[i]) + "</p>" +
      '<p class="day-high">' + Math.round(daily.temperature_2m_max[i]) + "&deg;</p>" +
      '<p class="day-low">' + Math.round(daily.temperature_2m_min[i]) + "&deg;</p>" +
      "</li>";
  }

  html += "</ul>";

  results.innerHTML = html;
  playFadeIn();
}

function playFadeIn() {
  results.classList.remove("fade-in");
  void results.offsetWidth;
  results.classList.add("fade-in");
}

async function handleSearch() {
  const cityName = cityInput.value.trim();

  if (cityName === "") {
    setStatus("Type a city name first.", "error");
    return;
  }

  results.innerHTML = "";
  setBusy(true);
  setStatus("Looking up " + cityName, "loading");

  try {
    const place = await findCity(cityName);

    setStatus("Fetching the forecast for " + place.name, "loading");
    const daily = await getForecast(place.latitude, place.longitude);

    renderForecast(place, daily);
    setStatus("", null);
  } catch (error) {
    setStatus(error.message, "error");
  } finally {
    setBusy(false);
  }
}

searchButton.addEventListener("click", handleSearch);

cityInput.addEventListener("keydown", function (event) {
  if (event.key === "Enter") {
    handleSearch();
  }
});
```

Now the empty state. In `index.html`, put a line inside the results container so the page is not blank on arrival:

```html
      <div id="results">
        <p class="empty">Type a city above to see the week ahead.</p>
      </div>
```

And add the styles for the new states to the end of `style.css`:

```css
#status {
  min-height: 24px;
  margin: 0;
  font-size: 14px;
}

#status.is-loading {
  color: #5b7280;
}

#status.is-error {
  color: #a11b1b;
}

.empty {
  color: #5b7280;
  margin: 0;
}

.search button:disabled {
  background-color: #9db4bf;
  cursor: not-allowed;
}
```

## What the new pieces do

**`setStatus(message, type)`**
One function that owns the status line. It sets the text and sets a class describing what kind of message it is, which lets CSS colour it differently. Having a single function responsible for a piece of the screen is a habit worth forming early: when the status behaves oddly, there is exactly one place to look.

The `type ? "is-" + type : ""` part uses the **conditional operator**, a compact `if`. Read it as: if `type` has a value, use `"is-" + type`, otherwise use an empty piece of text. Passing `null` therefore clears the class.

The class names begin with `is-` by convention, marking a class that describes a temporary state rather than a permanent kind of thing. It is a small readability habit with a good return.

**`setBusy(isBusy)`**
Switches the whole interface between working and idle: disables the button so it cannot be pressed twice, changes its label so the change is visible, and disables the input so the text cannot be edited mid request. One function, one concept, called with `true` at the start and `false` at the end.

Disabling the button matters more than it seems. Without it, an impatient person clicks five times, five requests go out, and five sets of results race each other to the screen in unpredictable order.

**`min-height: 24px` on the status line**
This is a small detail with a real effect. Without it, the status paragraph has zero height when empty, so the entire page jumps down when a message appears and back up when it clears. Reserving the space keeps everything still. Layout that shifts under the reader is one of the most irritating things an interface can do.

**`let response;` before the try block**
`let` is used here, not `const`, because the variable is declared first and assigned inside the `try`. Declaring it outside means it is still in scope on the lines below the block, where you check `response.ok`.

**Why `fetch` gets its own small try**
Wrapping only the `fetch` call means you can turn a raw technical failure into a plain sentence about the connection. If you let it fall through to the outer `catch`, the user would see the browser's own wording, which is written for developers. Catching close to the problem lets you translate it into language the reader understands.

**`if (!data.results || data.results.length === 0)`**
The `!` means "not", and `||` means "or". Read it as: if there is no results list at all, or there is one but it is empty, then there is nothing to show. Both cases are possible from this service, so both are checked. This is defensive coding, and it is what stops the confusing `undefined` error from Chapter 5.

**`results.innerHTML = ""` at the start of a search**
Clears the previous city's results before the new search begins. Without this, the old forecast stays on screen underneath a "Loading" message, which reads as though those numbers apply to the new city.

**`setStatus("", null)` on success**
The status message has done its job. Clearing it means the successful state is the data itself, not data plus a leftover message. Remove instructions once they are no longer needed.

**The Enter key listener**
Anyone typing in a text box expects Enter to submit. `keydown` fires whenever a key goes down, and `event.key` tells you which one. This is three lines and it removes a real irritation. Small courtesies like this are most of what separates software that feels considered from software that does not.

## Test every state deliberately

Do not assume this works. Check each state on purpose. This is a professional habit, not an optional exercise.

**Empty:** reload the page. You should see the invitation to type a city, not a blank area.

**Loading:** search for a real city and watch. The button greys out and reads "Loading", the status line shows what is happening, then results appear. On a fast connection this flashes past. To see it properly, open the browser's developer tools, go to the Network tab, and set the throttling dropdown to a slow profile. Everything becomes visible in slow motion. This tool is how you check loading states properly, since your own connection is usually too good to reveal problems your users will hit.

**City not found:** search for `asdfgh`. You should get a red message naming what you searched for and suggesting you check the spelling.

**Empty input:** clear the box and press the button. You should be told to type a city first, with no request sent.

**No connection:** turn off your wifi and search. You should get the connection message, not a silent failure. Turn it back on and search again to confirm it recovers.

**Double click:** click the button twice quickly. The second click should do nothing, because the button is disabled.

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

      <div id="results">
        <p class="empty">Type a city above to see the week ahead.</p>
      </div>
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

.search button:disabled {
  background-color: #9db4bf;
  cursor: not-allowed;
}

#status {
  min-height: 24px;
  margin: 0;
  font-size: 14px;
}

#status.is-loading {
  color: #5b7280;
}

#status.is-error {
  color: #a11b1b;
}

#results {
  margin-top: 24px;
}

.empty {
  color: #5b7280;
  margin: 0;
}

.place {
  font-size: 18px;
  font-weight: 600;
  margin: 0 0 12px;
}

.day-list {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(110px, 1fr));
  gap: 12px;
  list-style: none;
  padding: 0;
  margin: 0;
}

.day {
  background-color: #ffffff;
  border-radius: 8px;
  padding: 12px;
  text-align: center;
}

.day-name {
  margin: 0 0 8px;
  font-weight: 600;
  font-size: 14px;
}

.day-high {
  margin: 0;
  font-size: 22px;
}

.day-low {
  margin: 0;
  color: #5b7280;
  font-size: 14px;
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

**`script.js`** is the full listing given above in this chapter.

Your application is finished. Chapters 7 and 8 do not change a line of it. They put it on the internet.

## Common mistakes

**Error messages appear but are not red**
The class is applied but the CSS rule is missing or misspelled. Check `#status.is-error` and note there is no space between the two parts, because you are selecting an element that has both the id and the class.

**The status message never clears after a successful search**
You left out `setStatus("", null)` after `renderForecast`.

**The button stays disabled forever after an error**
Your `setBusy(false)` is inside the `try` block instead of `finally`. When an error is thrown, the rest of the `try` is skipped. That is exactly the situation `finally` exists for.

**`Uncaught (in promise) Error: ...`**
An error was thrown but nobody caught it. Your `await` call is outside the `try` block.

**The old results stay on screen during the next search**
`results.innerHTML = ""` is missing from the start of `handleSearch`.

**The page jumps up and down as messages appear and disappear**
`min-height` on `#status` is missing.

**Pressing Enter reloads the page and clears everything**
Your button or input is inside a `<form>` element without `type="button"` on the button. In this project there is no form, so if you see this, one has crept in.

**You cannot make the loading state appear long enough to see it**
Use the Network throttling setting in developer tools. Do not add an artificial delay to your code to make a spinner visible; that is a real habit some people fall into, and it makes the app slower for everyone.

## By now you should be able to

- [ ] Name the four states of any data driven screen and say what each should show.
- [ ] Write an error message that says what happened and what to do next.
- [ ] Explain why `fetch` does not throw on a 404, and how `response.ok` covers it.
- [ ] Distinguish a network failure, a bad status, and an empty result, and handle each.
- [ ] Use `throw`, `try`, `catch` and `finally`, and say why cleanup belongs in `finally`.
- [ ] Disable controls during a request and explain what that prevents.
- [ ] Reserve space for messages so the layout does not jump.
- [ ] Deliberately test the empty, loading, error and success states of your own work.

Next: [Chapter 7, Git and GitHub](07-git-and-github.md)
