(function () {
  "use strict";

  var STORAGE_KEY = "bde-theme";

  function systemPrefersDark() {
    return window.matchMedia("(prefers-color-scheme: dark)").matches;
  }

  function effectiveTheme() {
    try {
      var stored = window.localStorage.getItem(STORAGE_KEY);
      if (stored === "dark" || stored === "light") {
        return stored;
      }
    } catch (error) {
      /* localStorage unavailable (private mode, disabled) — fall through */
    }
    return systemPrefersDark() ? "dark" : "light";
  }

  function init() {
    var button = document.getElementById("theme-toggle");
    if (!button) {
      return;
    }

    function updateButton() {
      var isDark = effectiveTheme() === "dark";
      button.setAttribute("aria-pressed", isDark ? "true" : "false");
      button.textContent = isDark ? "Light mode" : "Dark mode";
    }

    updateButton();

    button.addEventListener("click", function () {
      var next = effectiveTheme() === "dark" ? "light" : "dark";
      try {
        window.localStorage.setItem(STORAGE_KEY, next);
      } catch (error) {
        /* nothing to persist to — the toggle still works for this load */
      }
      document.documentElement.setAttribute("data-theme", next);
      updateButton();
    });
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", init);
  } else {
    init();
  }
})();
