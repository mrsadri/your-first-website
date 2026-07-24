# Chapter 5: Talking to an API

Your page reacts to you but it invents nothing and knows nothing. In this chapter it starts asking another computer for real weather data and showing it.

This is the longest chapter, and the most important. Take it slowly.

## What an API is

You already know how to ask another computer for something, because you do it every time you type an address into your browser. You send a request, a server somewhere sends a page back, and your browser draws it.

An **API** works the same way, with one difference: the response is not a page meant for human eyes. It is raw data meant for a program.

API stands for Application Programming Interface. Ignore the words again. What it means in practice is: **a web address you can send a request to, which answers with data instead of a page.**

A useful comparison. A restaurant's website is designed for you: pictures, prices, a nice layout. If you were writing a program that compared prices across a hundred restaurants, that layout would be an obstacle. What you want is the raw list of dishes and prices in a plain, predictable form. That is what an API gives you.

### Requests and responses

Every exchange has two parts.

A **request** is what you send: an address, plus any details of what you want. In the kind of request you are about to make, those details go into the address itself, after a question mark:

```
https://api.open-meteo.com/v1/forecast?latitude=52.52&longitude=13.41
```

Everything after the `?` is a list of **parameters**, each written as `name=value`, joined by `&` signs. Here you are saying: give me a forecast, for latitude 52.52, longitude 13.41. That address is a complete request. You can paste it into your browser's address bar right now and see the answer.

A **response** is what comes back: the data, plus a **status code**, a three digit number saying how it went. The ones worth knowing:

- **200** means fine, here is your data.
- **404** means there is nothing at that address.
- **400** means your request was malformed, usually a missing or misspelled parameter.
- **429** means you are asking too often and should slow down.
- **500** and anything else beginning with 5 means the other computer broke. Not your fault, but still your problem to handle.

The pattern is simple: 2 is success, 4 is your mistake, 5 is their mistake.

### JSON

The data comes back as **JSON**, which stands for JavaScript Object Notation. It is a plain text format for structured data, and it is readable by humans without any training:

```json
{
  "latitude": 52.52,
  "longitude": 13.41,
  "daily": {
    "time": ["2026-07-24", "2026-07-25", "2026-07-26"],
    "temperature_2m_max": [24.8, 26.1, 22.4]
  }
}
```

Three shapes appear here and there are no others:

- **Objects**, in curly braces, are collections of labelled values. You reach into one by name: `data.latitude` gives `52.52`.
- **Arrays**, in square brackets, are ordered lists. You reach into one by position, counting from zero: `data.daily.time[0]` gives `"2026-07-24"`.
- **Values**, which are text in double quotes, numbers, `true`, `false`, or `null` meaning deliberately empty.

Notice the structure of that `daily` object, because it is how this particular weather service answers and it catches people out. It does not give you a list of days, each with its own temperature. It gives you **parallel arrays**: one list of dates, and a separate list of temperatures, matched up by position. The temperature for `time[3]` is `temperature_2m_max[3]`. When you display them, you will walk through the positions and read from both lists at once.

## Choosing the API

For a beginner project, the choice of weather service matters more than it looks, so here is the reasoning rather than just the answer.

This tutorial uses **Open-Meteo**, at `open-meteo.com`, for four reasons:

**It needs no key.** Most weather services require you to sign up, receive a secret string called an API key, and include it in every request. That creates two problems for a project like yours. First, it is a wall between you and your first working request. Second, and worse, a key included in a JavaScript file is visible to anyone who opens your published site, so publishing this project in Chapter 8 would mean handing your key to the world. Teaching that as a first project would be teaching a bad habit. Open-Meteo has no key at all, so the problem does not arise.

**It allows requests from a browser.** By default, a web page is forbidden from reading data from a different website, a security rule called CORS. A server has to explicitly allow it. Many APIs do not, and their data can only be fetched by another server, not by your page. Open-Meteo allows it, so your page can call it directly.

**It provides city lookup as well as weather.** Your visitor types "Berlin", but a weather service wants coordinates. Open-Meteo has a companion service that converts a place name into latitude and longitude. Turning a name into coordinates is called **geocoding**, and having both halves from the same provider keeps this project simple.

**It is free for this scale and stable.** It is a long running service, funded by national weather agency data, free for non commercial use, with no card and no account.

The two addresses you will use:

```
https://geocoding-api.open-meteo.com/v1/search
https://api.open-meteo.com/v1/forecast
```

### Look at the data before you write any code

Do this now. It is a habit that will serve you for the rest of your working life: before writing code against an API, look at what it actually returns.

Paste this into your browser's address bar:

```
https://geocoding-api.open-meteo.com/v1/search?name=Berlin&count=1&language=en&format=json
```

You get back an object with a `results` array. Inside the first entry are `name`, `country`, `latitude` and `longitude`. Those coordinates are what you need next.

Now paste this:

```
https://api.open-meteo.com/v1/forecast?latitude=52.52&longitude=13.41&daily=temperature_2m_max,temperature_2m_min&forecast_days=7&timezone=auto
```

You get a `daily` object containing `time`, `temperature_2m_max` and `temperature_2m_min`, each an array of seven entries.

The parameters, since you will be building this address in code:

- `latitude` and `longitude`: where.
- `daily=temperature_2m_max,temperature_2m_min`: which daily measurements you want. The `2m` means two metres above the ground, the standard height for measuring air temperature. Ask only for what you need, since every extra field makes the response larger and slower.
- `forecast_days=7`: how many days.
- `timezone=auto`: work out the local time zone from the coordinates, so that a "day" means a day in that city rather than in Greenwich.

So your program has to do two requests in order: name to coordinates, then coordinates to forecast. That dependency, where the second request needs the first one's answer, is the reason the next section exists.

## Asking, and waiting

A request over the internet takes time. Perhaps a tenth of a second, perhaps three seconds on a poor connection. In computing terms that is an eternity, and your page cannot simply stop and wait, because a frozen page cannot even redraw itself.

So requests are **asynchronous**: your code starts the request, carries on, and deals with the answer when it arrives.

JavaScript expresses this with two keywords.

**`await`** means "pause here until this finishes, and then give me the result". It only pauses the function it is in. The rest of the page stays alive and responsive.

**`async`** marks a function as one that contains waiting. Any function using `await` must be declared `async`. Think of it as a label on the door saying this function may take a while.

```js
async function getForecast() {
  const response = await fetch(someUrl);
  const data = await response.json();
  return data;
}
```

**`fetch(url)`** is the built in function that sends the request. It gives you back a response object once the server replies.

Note that there are two `await`s. The first waits for the server to respond at all, with its status code and headers. The second waits for the body of the response to arrive and be converted from text into usable JavaScript values. `response.json()` is what does that conversion.

The word for the not yet arrived value is a **promise**: an object representing a result that will exist later. `await` is how you unwrap one. You will meet promises properly when you go further with JavaScript, but for now the pattern above is all you need.

## Writing it

Replace the entire contents of `script.js` with this:

```js
const cityInput = document.getElementById("city-input");
const searchButton = document.getElementById("search-button");
const results = document.getElementById("results");

const GEOCODING_URL = "https://geocoding-api.open-meteo.com/v1/search";
const FORECAST_URL = "https://api.open-meteo.com/v1/forecast";

async function findCity(cityName) {
  const url =
    GEOCODING_URL +
    "?name=" + encodeURIComponent(cityName) +
    "&count=1&language=en&format=json";

  const response = await fetch(url);
  const data = await response.json();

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

  const response = await fetch(url);
  const data = await response.json();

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
    return;
  }

  const place = await findCity(cityName);
  const daily = await getForecast(place.latitude, place.longitude);
  renderForecast(place, daily);
}

searchButton.addEventListener("click", handleSearch);
```

Add these rules to the end of `style.css`:

```css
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
```

Save both, reload, type Berlin, and press the button. Seven cards of real temperatures appear, fetched live from a server in another country.

## What you just wrote

**The two `const` addresses at the top**
Base addresses stored once, in capital letters by convention to signal that they are fixed configuration rather than working values. If the address ever changes, you change it in one place.

**`encodeURIComponent(cityName)`**
Web addresses cannot contain spaces or certain punctuation. This function converts anything unsafe into a code the server will understand, so that "New York" becomes `New%20York`. Without it, a two word city name breaks the request. Use it around any user typed text you put into an address, always.

**`data.results[0]`**
Reach into the `results` array and take the first entry, since positions count from zero. You asked for `count=1`, so this is the best match.

**`for (let i = 0; i < daily.time.length; i++)`**
A **loop**, which repeats a block of code. Read the three parts in the parentheses as: start with `i` at 0; keep going while `i` is less than the number of days; add one to `i` each time round. Inside the loop, `i` is the position you are currently at, which is exactly how you read matching entries out of the parallel arrays.

**`daily.time.length`**
The number of entries in an array. Using the real length rather than writing `7` means the code still works if you later ask for a different number of days.

**`Math.round(...)`**
The service reports temperatures like `24.8`. Rounding gives `25`, which is what people want on a weather card. Precision that nobody needs is just noise.

**Building `html` as text, then `results.innerHTML = html`**
`innerHTML` replaces everything inside an element with HTML parsed from a piece of text. So you assemble the markup as a string in a loop and hand the whole thing over at once. This is why the CSS classes you are writing here, `day-list`, `day`, `day-name`, appear in a JavaScript file: the JavaScript is generating HTML.

`let html` uses `let` rather than `const` because the value genuinely changes on every pass through the loop, with `+=` meaning "add this to the end of what is already there".

> **One honest caveat.** Putting text that came from somewhere else into `innerHTML` is a real security risk in larger applications, because HTML inside that text will be treated as HTML rather than shown as characters. Here the text comes from a reputable weather service and the risk is negligible, and `innerHTML` is by far the clearest way to show the idea. The safer approaches, `document.createElement` and `textContent`, are worth learning as your next step, and Chapter 9 points you at them.

**`formatDay`**
The service gives dates as `"2026-07-24"`, which is precise and unfriendly. `new Date(...)` turns text into a date object, and `toLocaleDateString` formats it for humans, here as `Fri, 24 Jul`.

The `+ "T12:00:00"` is a small piece of defensiveness. A bare date like `"2026-07-24"` is interpreted as midnight in Greenwich, so anyone west of it sees the previous day's name. Anchoring to midday keeps every time zone on the correct date. This kind of thing is why experienced developers are wary of dates.

## Complete code at the end of this chapter

**`index.html`** is unchanged from Chapter 4.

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

## Common mistakes

**`Uncaught (in promise) TypeError: Cannot read properties of undefined (reading 'latitude')`**
The city lookup found nothing, so `data.results` was undefined and `[0]` gave you nothing. Usually a misspelled city or an invented one. Chapter 6 handles this properly; for now, try a large well known city.

**Searching for a two word city fails**
You left out `encodeURIComponent`.

**Nothing happens and the Console shows a CORS error**
The address is wrong, or you have changed it to a different service that does not allow browser requests. Check the address character by character against the ones printed above.

**`SyntaxError: Unexpected token < in JSON at position 0`**
You asked for JSON and received HTML, which nearly always means the server returned an error page. Paste the exact address into your browser to see what actually comes back.

**Seven cards appear, all showing `NaN`**
`NaN` means "not a number". You have misspelled a field name, so `daily.temperature_2m_max[i]` is undefined and rounding it produces nothing sensible. Field names must match the API exactly.

**All the dates are one day earlier than expected**
You left out the `+ "T12:00:00"` in `formatDay`.

**The cards appear in one long column instead of a grid**
`style.css` was not saved, or the class name in the generated HTML does not match the CSS selector.

**The Console shows `await is only valid in async functions`**
You used `await` inside a function you did not mark `async`.

**It works once, then stops working after many rapid clicks**
You may be hitting the service's rate limit and getting 429 responses. Wait a minute. This is exactly the kind of failure Chapter 6 teaches you to handle visibly rather than silently.

## By now you should be able to

- [ ] Explain what an API is and how it differs from a web page.
- [ ] Read a JSON response and pick a value out of a nested object or array.
- [ ] Explain what parallel arrays are and how to read matching values from them.
- [ ] Say what status codes 200, 404 and 500 mean.
- [ ] Explain why asynchronous code exists, and what `async` and `await` do.
- [ ] Build a request address with parameters, safely encoding user input.
- [ ] Chain two requests where the second depends on the first.
- [ ] Loop over data and generate HTML from it.
- [ ] Explain why an API that needs no key is the right choice for a public front end project.

Next: [Chapter 6, Loading and error states](06-loading-and-error-states.md)
