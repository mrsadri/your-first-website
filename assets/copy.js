(function () {
  "use strict";

  function createAnnouncer() {
    var el = document.createElement("div");
    el.className = "sr-only";
    el.setAttribute("role", "status");
    el.setAttribute("aria-live", "polite");
    document.body.appendChild(el);
    return el;
  }

  function announce(announcer, message) {
    announcer.textContent = "";
    window.setTimeout(function () {
      announcer.textContent = message;
    }, 30);
  }

  function fallbackCopy(text) {
    var textarea = document.createElement("textarea");
    textarea.value = text;
    textarea.setAttribute("readonly", "");
    textarea.style.position = "absolute";
    textarea.style.left = "-9999px";
    document.body.appendChild(textarea);
    textarea.select();
    var succeeded = false;
    try {
      succeeded = document.execCommand("copy");
    } catch (error) {
      succeeded = false;
    }
    document.body.removeChild(textarea);
    return succeeded;
  }

  function copyText(text) {
    if (navigator.clipboard && navigator.clipboard.writeText) {
      return navigator.clipboard.writeText(text).catch(function () {
        return fallbackCopy(text) ? Promise.resolve() : Promise.reject();
      });
    }
    return fallbackCopy(text) ? Promise.resolve() : Promise.reject();
  }

  function setState(button, state, label) {
    button.setAttribute("data-state", state);
    var textEl = button.querySelector(".copy-button-label");
    if (textEl) {
      textEl.textContent = label;
    }
  }

  function handleCopy(button, announcer) {
    var block = button.closest(".code-block");
    if (!block) {
      return;
    }
    var codeEl = block.querySelector("pre code");
    if (!codeEl) {
      return;
    }
    var text = codeEl.textContent.replace(/\n$/, "");

    copyText(text)
      .then(function () {
        setState(button, "copied", "Copied");
        announce(announcer, "Code copied to clipboard.");
        window.clearTimeout(button._resetTimer);
        button._resetTimer = window.setTimeout(function () {
          setState(button, "idle", "Copy");
        }, 2000);
      })
      .catch(function () {
        setState(button, "error", "Couldn't copy");
        announce(announcer, "Copying the code failed. Please select and copy it manually.");
        window.clearTimeout(button._resetTimer);
        button._resetTimer = window.setTimeout(function () {
          setState(button, "idle", "Copy");
        }, 2000);
      });
  }

  function init() {
    var buttons = document.querySelectorAll(".copy-button");
    if (buttons.length === 0) {
      return;
    }
    var announcer = createAnnouncer();
    buttons.forEach(function (button) {
      button.addEventListener("click", function () {
        handleCopy(button, announcer);
      });
    });
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", init);
  } else {
    init();
  }
})();
