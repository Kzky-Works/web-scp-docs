(() => {
  "use strict";

  function wireTabGroup(tabs, panels, attrTab, attrPanel) {
    if (tabs.length === 0 || panels.length === 0) return;

    function activate(targetKey, moveFocus = false) {
      for (const tab of tabs) {
        const active = tab.dataset[attrTab] === targetKey;
        tab.setAttribute("aria-selected", String(active));
        tab.tabIndex = active ? 0 : -1;
        if (active && moveFocus) tab.focus();
      }
      for (const panel of panels) {
        panel.hidden = panel.dataset[attrPanel] !== targetKey;
      }
    }

    for (const tab of tabs) {
      tab.addEventListener("click", () => activate(tab.dataset[attrTab]));
      tab.addEventListener("keydown", event => {
        const index = tabs.indexOf(tab);
        if (event.key === "ArrowRight") {
          event.preventDefault();
          activate(tabs[(index + 1) % tabs.length].dataset[attrTab], true);
        } else if (event.key === "ArrowLeft") {
          event.preventDefault();
          activate(tabs[(index - 1 + tabs.length) % tabs.length].dataset[attrTab], true);
        }
      });
    }
  }

  function initFreshFeed(section) {
    wireTabGroup(
      [...section.querySelectorAll('[role="tab"][data-fresh-tab]')],
      [...section.querySelectorAll('[role="tabpanel"][data-fresh-panel]')],
      "freshTab",
      "freshPanel",
    );
    wireTabGroup(
      [...section.querySelectorAll('[role="tab"][data-fresh-branch]')],
      [...section.querySelectorAll('[role="tabpanel"][data-fresh-branch-panel]')],
      "freshBranch",
      "freshBranchPanel",
    );
  }

  function start() {
    document.querySelectorAll(".fresh-feed-section").forEach(initFreshFeed);
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", start, { once: true });
  } else {
    start();
  }
})();
