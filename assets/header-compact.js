(() => {
  "use strict";

  function initCompactHeader() {
    const header = document.querySelector(".terminal-header");
    if (!header) return;

    const mq = window.matchMedia("(max-width: 720px)");
    const langMenu = header.querySelector(".language-menu");
    let compact = false;

    function update() {
      if (!mq.matches) {
        if (compact) {
          compact = false;
          header.classList.remove("is-compact");
        }
        return;
      }
      if (langMenu && langMenu.open) return;

      const y = window.scrollY || window.pageYOffset || 0;
      if (!compact && y > 56) {
        compact = true;
        header.classList.add("is-compact");
      } else if (compact && y < 16) {
        compact = false;
        header.classList.remove("is-compact");
      }
    }

    window.addEventListener("scroll", update, { passive: true });
    window.addEventListener("resize", update, { passive: true });
    update();
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", initCompactHeader, { once: true });
  } else {
    initCompactHeader();
  }
})();
