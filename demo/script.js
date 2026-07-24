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
