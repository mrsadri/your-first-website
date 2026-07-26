(function () {
  "use strict";

  var MOBILE_QUERY = "(max-width: 800px)";

  function init() {
    var sidebar = document.querySelector(".sidebar");
    if (!sidebar) {
      return;
    }

    // On narrow viewports the sidebar is an inline <details>, not an
    // off-canvas overlay: leaving it open by default (as the markup does,
    // so desktop always shows the full nav) buries the page content below
    // ~27 links on a phone. Start collapsed there, and close it again
    // after the reader picks a link, matching how mobile nav menus behave
    // elsewhere on the web.
    var isMobile = window.matchMedia(MOBILE_QUERY).matches;
    if (isMobile) {
      sidebar.removeAttribute("open");
      sidebar.querySelectorAll(".chapter-list a").forEach(function (link) {
        link.addEventListener("click", function () {
          sidebar.removeAttribute("open");
        });
      });
    }

    // Scroll the current page's sidebar entry into view. Useful on desktop
    // where the sidebar is a tall, permanently scrollable list and the
    // active item (e.g. skill 15 of 18) can otherwise load off-screen.
    var current = sidebar.querySelector('a[aria-current="page"]');
    if (current && !isMobile) {
      current.scrollIntoView({ block: "center" });
    }
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", init);
  } else {
    init();
  }
})();
