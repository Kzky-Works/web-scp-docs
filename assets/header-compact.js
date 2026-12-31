(() => {
  "use strict";

  const UI = {
    ja: { menu: "メニュー", title: "メニュー", top: "ページ上部へ戻る", close: "閉じる", app: "App Store で見る" },
    en: { menu: "Menu", title: "Menu", top: "Back to top", close: "Close", app: "View on App Store" },
    ko: { menu: "메뉴", title: "메뉴", top: "맨 위로", close: "닫기", app: "App Store" },
    "zh-hans": { menu: "菜单", title: "菜单", top: "返回顶部", close: "关闭", app: "App Store" },
    "zh-hant": { menu: "選單", title: "選單", top: "返回頂部", close: "關閉", app: "App Store" },
    de: { menu: "Menü", title: "Menü", top: "Nach oben", close: "Schließen", app: "App Store" },
    it: { menu: "Menu", title: "Menu", top: "Torna su", close: "Chiudi", app: "App Store" },
    fr: { menu: "Menu", title: "Menu", top: "Haut de page", close: "Fermer", app: "App Store" },
    ru: { menu: "Меню", title: "Меню", top: "Наверх", close: "Закрыть", app: "App Store" },
    pl: { menu: "Menu", title: "Menu", top: "Na górę", close: "Zamknij", app: "App Store" },
    es: { menu: "Menú", title: "Menú", top: "Volver arriba", close: "Cerrar", app: "App Store" },
    "pt-br": { menu: "Menu", title: "Menu", top: "Voltar ao topo", close: "Fechar", app: "App Store" },
    cs: { menu: "Menu", title: "Menu", top: "Zpět nahoru", close: "Zavřít", app: "App Store" },
    th: { menu: "เมนู", title: "เมนู", top: "กลับขึ้นด้านบน", close: "ปิด", app: "App Store" },
    vi: { menu: "Menu", title: "Menu", top: "Lên đầu trang", close: "Đóng", app: "App Store" },
    tr: { menu: "Menü", title: "Menü", top: "Yukarı dön", close: "Kapat", app: "App Store" },
    id: { menu: "Menu", title: "Menu", top: "Kembali ke atas", close: "Tutup", app: "App Store" },
  };

  function getLabels() {
    const raw = String(document.documentElement.lang || "en").toLowerCase();
    if (UI[raw]) return UI[raw];
    const base = raw.split("-")[0];
    return UI[base] || UI.en;
  }

  function buildSiteDrawer(header) {
    const menuBtn = header.querySelector(".hdr-menu-btn");
    const source = header.querySelector(".hdr-drawer-source");
    if (!menuBtn) return;

    const labels = getLabels();
    const rawLinks = source ? [...source.querySelectorAll("a")] : [];
    const storeLink = rawLinks.find(a => a.classList.contains("nav-store"));
    const drawerLinks = rawLinks.filter(a => !a.classList.contains("nav-store"));

    const backdrop = document.createElement("div");
    backdrop.className = "mobile-sheet-backdrop";
    backdrop.hidden = true;

    const sheet = document.createElement("div");
    sheet.id = "site-drawer";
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
    for (const src of drawerLinks) {
      const item = document.createElement("a");
      item.href = src.getAttribute("href") || "#";
      item.textContent = src.textContent.trim();
      item.addEventListener("click", () => setOpen(false));
      list.append(item);
    }

    const actions = document.createElement("div");
    actions.className = "mobile-sheet-actions";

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

    const topBtn = document.createElement("button");
    topBtn.type = "button";
    topBtn.className = "mobile-sheet-top";
    topBtn.textContent = `↑ ${labels.top}`;
    topBtn.addEventListener("click", () => {
      setOpen(false);
      window.scrollTo({ top: 0, behavior: "smooth" });
    });
    actions.append(topBtn);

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
      if (open) closeBtn.focus();
      else menuBtn.focus();
    }

    menuBtn.addEventListener("click", () => setOpen(!open));
    closeBtn.addEventListener("click", () => setOpen(false));
    backdrop.addEventListener("click", event => {
      if (event.target === backdrop) setOpen(false);
    });
    document.addEventListener("keydown", event => {
      if (open && event.key === "Escape") setOpen(false);
    });
  }

  function initCompactHeader() {
    const header = document.querySelector(".terminal-header");
    if (!header) return;

    const langMenu = header.querySelector(".language-menu");
    buildSiteDrawer(header);
    let compact = false;

    function update() {
      if (langMenu && langMenu.open) return;
      const y = window.scrollY || window.pageYOffset || 0;
      if (!compact && y > 72) {
        compact = true;
        header.classList.add("is-compact");
      } else if (compact && y < 16) {
        compact = false;
        header.classList.remove("is-compact");
      }
    }

    window.addEventListener("scroll", update, { passive: true });
    update();
  }

  function dropHeroPhoto(img) {
    img.closest(".art-hero").classList.add("no-photo");
    img.closest(".art-hero-photo").remove();
  }

  // この defer スクリプトより先に読み込みに失敗した写真も片付ける
  const heroPhoto = document.querySelector(".art-hero-photo img");
  if (heroPhoto && heroPhoto.complete && heroPhoto.naturalWidth === 0) dropHeroPhoto(heroPhoto);

  document.addEventListener("error", event => {
    const img = event.target;
    if (!img || img.tagName !== "IMG") return;
    if (img.closest(".art-hero-photo")) dropHeroPhoto(img);
    if (!img.classList.contains("art-row-thumb")) return;
    const wrap = img.closest(".art-row-thumb-wrap");
    if (!wrap || wrap.classList.contains("is-empty")) return;
    wrap.classList.add("is-empty");
    wrap.replaceChildren();
  }, true);

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", initCompactHeader, { once: true });
  } else {
    initCompactHeader();
  }
})();
