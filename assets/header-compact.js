(() => {
  "use strict";

  const UI = {
    ja: { menu: "メニュー", title: "メニュー", top: "ページ上部へ戻る", close: "閉じる", app: "App Store で見る" },
    en: { menu: "Menu", title: "Navigation", top: "Back to top", close: "Close", app: "View on App Store" },
    ko: { menu: "메뉴", title: "메뉴", top: "맨 위로", close: "닫기", app: "App Store" },
    "zh-hans": { menu: "菜单", title: "导航菜单", top: "返回顶部", close: "关闭", app: "App Store" },
    "zh-hant": { menu: "選單", title: "導覽選單", top: "返回頂部", close: "關閉", app: "App Store" },
    de: { menu: "Menü", title: "Menü", top: "Nach oben", close: "Schließen", app: "App Store" },
    it: { menu: "Menu", title: "Menu", top: "Torna su", close: "Chiudi", app: "App Store" },
    fr: { menu: "Menu", title: "Menu", top: "Haut de page", close: "Fermer", app: "App Store" },
    ru: { menu: "Меню", title: "Меню", top: "Наверх", close: "Закрыть", app: "App Store" },
    pl: { menu: "Menu", title: "Menu", top: "Na górę", close: "Zamknij", app: "App Store" },
    es: { menu: "Menú", title: "Menú", top: "Volver arriba", close: "Cerrar", app: "App Store" },
    "pt-br": { menu: "Menu", title: "Menu", top: "Voltar ao topo", close: "Fechar", app: "App Store" },
  };

  function getLabels() {
    const raw = String(document.documentElement.lang || "en").toLowerCase();
    if (UI[raw]) return UI[raw];
    const base = raw.split("-")[0];
    return UI[base] || UI.en;
  }

  function buildFloatingMenu(header, mq) {
    const nav = header.querySelector("nav.nav");
    if (!nav) return null;

    const links = [...nav.querySelectorAll("a")];
    if (links.length === 0) return null;

    const labels = getLabels();
    const storeLink = links.find(a => a.classList.contains("nav-store"));
    const navLinks = links.filter(a => !a.classList.contains("nav-store"));

    const fab = document.createElement("button");
    fab.type = "button";
    fab.className = "mobile-fab";
    fab.hidden = true;
    fab.setAttribute("aria-expanded", "false");
    fab.setAttribute("aria-controls", "mobile-fab-sheet");
    fab.setAttribute("aria-label", labels.menu);
    fab.innerHTML =
      '<svg width="16" height="16" viewBox="0 0 16 16" aria-hidden="true">' +
      '<path fill="currentColor" d="M2 3.25h12v1.5H2zm0 4h12v1.5H2zm0 4h12v1.5H2z"/>' +
      "</svg>" +
      `<span>${labels.menu}</span>`;

    const backdrop = document.createElement("div");
    backdrop.className = "mobile-sheet-backdrop";
    backdrop.hidden = true;

    const sheet = document.createElement("div");
    sheet.id = "mobile-fab-sheet";
    sheet.className = "mobile-sheet";
    sheet.setAttribute("role", "dialog");
    sheet.setAttribute("aria-modal", "true");
    sheet.setAttribute("aria-label", labels.title);

    const head = document.createElement("div");
    head.className = "mobile-sheet-head";
    const heading = document.createElement("strong");
    heading.textContent = labels.title;
    const closeBtn = document.createElement("button");
    closeBtn.type = "button";
    closeBtn.className = "mobile-sheet-close";
    closeBtn.setAttribute("aria-label", labels.close);
    closeBtn.textContent = "×";
    head.append(heading, closeBtn);

    const list = document.createElement("nav");
    list.className = "mobile-sheet-nav";
    list.setAttribute("aria-label", labels.title);
    for (const src of navLinks) {
      const item = document.createElement("a");
      item.href = src.getAttribute("href") || "#";
      item.textContent = src.textContent.trim();
      if (src.getAttribute("aria-current") === "page") {
        item.setAttribute("aria-current", "page");
      }
      item.addEventListener("click", () => setOpen(false));
      list.append(item);
    }

    const actions = document.createElement("div");
    actions.className = "mobile-sheet-actions";

    const topBtn = document.createElement("button");
    topBtn.type = "button";
    topBtn.className = "mobile-sheet-top";
    topBtn.textContent = `↑ ${labels.top}`;
    topBtn.addEventListener("click", () => {
      setOpen(false);
      window.scrollTo({ top: 0, behavior: "smooth" });
    });
    actions.append(topBtn);

    if (storeLink) {
      const appBtn = document.createElement("a");
      appBtn.className = "mobile-sheet-store";
      appBtn.href = storeLink.getAttribute("href") || "https://apps.apple.com/app/scp-docs/id6765882660";
      appBtn.target = "_blank";
      appBtn.rel = "noopener noreferrer";
      appBtn.textContent = `${labels.app} ↗`;
      appBtn.addEventListener("click", () => setOpen(false));
      actions.append(appBtn);
    }

    sheet.append(head, list, actions);
    backdrop.append(sheet);
    document.body.append(fab, backdrop);

    let open = false;
    function setOpen(next) {
      if (open === next) return;
      open = next;
      backdrop.hidden = !open;
      fab.setAttribute("aria-expanded", String(open));
      document.body.style.overflow = open ? "hidden" : "";
      if (open) {
        closeBtn.focus();
      } else if (!fab.hidden) {
        fab.focus();
      }
    }

    fab.addEventListener("click", () => setOpen(!open));
    closeBtn.addEventListener("click", () => setOpen(false));
    backdrop.addEventListener("click", event => {
      if (event.target === backdrop) setOpen(false);
    });
    document.addEventListener("keydown", event => {
      if (open && event.key === "Escape") setOpen(false);
    });

    function syncVisibility(isCompact) {
      const consentVisible = Boolean(document.querySelector("#analytics-consent"));
      const shouldShow = mq.matches && isCompact && !consentVisible;
      fab.hidden = !shouldShow;
      if (!mq.matches && open) setOpen(false);
    }

    return { syncVisibility };
  }

  function initCompactHeader() {
    const header = document.querySelector(".terminal-header");
    if (!header) return;

    const mq = window.matchMedia("(max-width: 720px)");
    const langMenu = header.querySelector(".language-menu");
    const floating = buildFloatingMenu(header, mq);
    let compact = false;

    function update() {
      if (!mq.matches) {
        if (compact) {
          compact = false;
          header.classList.remove("is-compact");
        }
        if (floating) floating.syncVisibility(false);
        return;
      }
      if (langMenu && langMenu.open) {
        if (floating) floating.syncVisibility(compact);
        return;
      }

      const y = window.scrollY || window.pageYOffset || 0;
      if (!compact && y > 56) {
        compact = true;
        header.classList.add("is-compact");
      } else if (compact && y < 16) {
        compact = false;
        header.classList.remove("is-compact");
      }
      if (floating) floating.syncVisibility(compact);
    }

    window.addEventListener("scroll", update, { passive: true });
    window.addEventListener("resize", update, { passive: true });
    if (typeof MutationObserver === "function") {
      const observer = new MutationObserver(() => {
        if (floating) floating.syncVisibility(compact);
      });
      observer.observe(document.body, { childList: true });
    }
    update();
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", initCompactHeader, { once: true });
  } else {
    initCompactHeader();
  }
})();
