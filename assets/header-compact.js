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
    cs: { menu: "Menu", title: "Navigace", top: "Zpět nahoru", close: "Zavřít", app: "App Store" },
    th: { menu: "เมนู", title: "เมนู", top: "กลับขึ้นด้านบน", close: "ปิด", app: "App Store" },
    vi: { menu: "Menu", title: "Điều hướng", top: "Lên đầu trang", close: "Đóng", app: "App Store" },
    tr: { menu: "Menü", title: "Menü", top: "Yukarı dön", close: "Kapat", app: "App Store" },
    id: { menu: "Menu", title: "Menu", top: "Kembali ke atas", close: "Tutup", app: "App Store" },
  };

  function getLabels() {
    const raw = String(document.documentElement.lang || "en").toLowerCase();
    if (UI[raw]) return UI[raw];
    const base = raw.split("-")[0];
    return UI[base] || UI.en;
  }

  function buildHeaderDrawer(header, mq) {
    const brandBlock = header.querySelector(".site-brand-block");
    const nav = header.querySelector("nav.nav");
    if (!brandBlock || !nav) return null;

    const links = [...nav.querySelectorAll("a")];
    if (links.length === 0) return null;

    const labels = getLabels();
    const storeLink = links.find(a => a.classList.contains("nav-store"));
    const navLinks = links.filter(a => !a.classList.contains("nav-store"));

    const menuBtn = document.createElement("button");
    menuBtn.type = "button";
    menuBtn.className = "mobile-header-menu-btn";
    menuBtn.setAttribute("aria-expanded", "false");
    menuBtn.setAttribute("aria-controls", "mobile-fab-sheet");
    menuBtn.setAttribute("aria-label", labels.menu);
    menuBtn.innerHTML =
      '<svg width="18" height="18" viewBox="0 0 16 16" aria-hidden="true">' +
      '<path fill="currentColor" d="M2 3.25h12v1.5H2zm0 4h12v1.5H2zm0 4h12v1.5H2z"/>' +
      "</svg>";

    const mobileCta = brandBlock.querySelector(".mobile-store-cta");
    if (mobileCta) {
      mobileCta.insertAdjacentElement("afterend", menuBtn);
    } else {
      brandBlock.append(menuBtn);
    }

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
    document.body.append(backdrop);

    let open = false;
    function setOpen(next) {
      if (open === next) return;
      open = next;
      backdrop.hidden = !open;
      menuBtn.setAttribute("aria-expanded", String(open));
      document.body.style.overflow = open ? "hidden" : "";
      if (open) {
        closeBtn.focus();
      } else {
        menuBtn.focus();
      }
    }

    menuBtn.addEventListener("click", () => setOpen(!open));
    closeBtn.addEventListener("click", () => setOpen(false));
    backdrop.addEventListener("click", event => {
      if (event.target === backdrop) setOpen(false);
    });
    document.addEventListener("keydown", event => {
      if (open && event.key === "Escape") setOpen(false);
    });

    function syncViewport() {
      if (!mq.matches && open) setOpen(false);
    }

    return { syncViewport };
  }

  function initCompactHeader() {
    const header = document.querySelector(".terminal-header");
    if (!header) return;

    const mq = window.matchMedia("(max-width: 720px)");
    const langMenu = header.querySelector(".language-menu");
    const drawer = buildHeaderDrawer(header, mq);
    let compact = false;

    function update() {
      if (!mq.matches && drawer) drawer.syncViewport();
      // v3 header: large at the top, shrinks on scroll at every width.
      if (!mq.matches && !header.classList.contains("header-v3")) {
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
