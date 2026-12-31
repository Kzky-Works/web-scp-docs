const SCPDocsReadingLists = (() => {
  "use strict";

  const CJK_LOCALES = new Set(["ja", "ko", "zh-hans", "zh-hant"]);

  function articleAppURL(article, baseURL) {
    const route = new URL(article.openUrl, baseURL);
    return `scpdocs://open?${route.searchParams.toString()}`;
  }

  function openArticleInApp(article, pageLocation) {
    pageLocation.href = articleAppURL(article, pageLocation.href);
  }

  function estimateReadingTime(characters, locale, ui) {
    const chars = Number(characters || 0);
    if (!Number.isFinite(chars) || chars <= 0) return "";
    const loc = String(locale || "en").toLowerCase();
    const cpm = CJK_LOCALES.has(loc) ? 550 : 1100;
    if (chars < cpm) {
      return ui?.under_minute || (loc === "ja" ? "1分未満" : "< 1 min");
    }
    const minutes = Math.max(1, Math.round(chars / cpm));
    const prefix = ui?.approx_prefix ?? (loc === "ja" ? "約" : "~");
    const unit = ui?.minute_word || (loc === "ja" ? "分" : "min");
    if (loc === "ja" || loc === "zh-hans" || loc === "zh-hant") {
      return `${prefix}${minutes}${unit}`;
    }
    return `${prefix}${minutes} ${unit}`;
  }

  function resolveInitialThemeId(themes, search, hash) {
    if (!Array.isArray(themes) || themes.length === 0) return "";
    const ids = new Set(themes.map(theme => theme.id));
    try {
      const params = new URLSearchParams(search || "");
      const q = (params.get("theme") || "").trim();
      if (q && ids.has(q)) return q;
    } catch (_) {
      // ignore malformed query strings
    }
    const cleanHash = String(hash || "").replace(/^#/, "").trim();
    if (cleanHash && ids.has(cleanHash)) return cleanHash;
    return themes[0].id;
  }

  return { articleAppURL, openArticleInApp, estimateReadingTime, resolveInitialThemeId };
})();

if (typeof document !== "undefined") {
  (() => {
    "use strict";

    const themeList = document.querySelector("#reading-theme-list");
    if (!themeList) return;

    const categoryBar = document.querySelector("#reading-category-bar");
    const panel = document.querySelector("#reading-list-panel");
    const status = document.querySelector("#reading-list-status");
    const references = document.querySelector("#reading-list-references");
    const total = document.querySelector("#reading-list-total");
    const page = document.querySelector("[data-reading-locale]");
    const locale = page?.dataset.readingLocale || "ja";
    const assetLocale = page?.dataset.readingAssets || locale.toLowerCase();
    let ui = {
      number_locale: locale,
      article_word: locale === "ja" ? "記事" : "articles",
      character_word: locale === "ja" ? "文字" : "chars",
      minute_word: locale === "ja" ? "分" : "min",
      approx_prefix: locale === "ja" ? "約" : "~",
      under_minute: locale === "ja" ? "1分未満" : "< 1 min",
      share_button: locale === "ja" ? "この選書を共有" : "Copy shelf link",
      share_copied: locale === "ja" ? "URLをコピーしました" : "Link copied",
      error: "The collections could not be loaded.",
      kind_labels: {},
    };

    function isAppleMobile() {
      return /iPad|iPhone|iPod/.test(navigator.userAgent)
        || (navigator.platform === "MacIntel" && navigator.maxTouchPoints > 1);
    }

    function configureArticleLink(link, article) {
      link.href = isAppleMobile()
        ? SCPDocsReadingLists.articleAppURL(article, window.location.href)
        : article.url;
      if (!isAppleMobile()) {
        link.target = "_blank";
        link.rel = "noopener noreferrer";
      }
      link.addEventListener("click", event => {
        if (!isAppleMobile()) return;
        event.preventDefault();
        SCPDocsReadingLists.openArticleInApp(article, window.location);
      });
    }

    function detail(article) {
      const score = Number(article.score || 0);
      const parts = [ui.kind_labels[article.kindKey] || article.kind || article.kindKey].filter(Boolean);
      if (article.objectClass) parts.push(article.objectClass);
      const chars = Number(article.characters || 0);
      if (chars) {
        const est = SCPDocsReadingLists.estimateReadingTime(chars, locale, ui);
        if (est) parts.push(est);
        parts.push(`${chars.toLocaleString(ui.number_locale)} ${ui.character_word}`);
      }
      if (score !== 0 || article.kind !== "Canon") {
        parts.push(`Wiki ${score > 0 ? "+" : ""}${score}`);
      }
      return parts.join(" · ");
    }

    function shelfShareURL(themeId) {
      const url = new URL(window.location.href);
      url.searchParams.set("theme", themeId);
      url.hash = "";
      return url.toString();
    }

    function copyText(text) {
      if (navigator.clipboard && typeof navigator.clipboard.writeText === "function") {
        return navigator.clipboard.writeText(text);
      }
      return new Promise((resolve, reject) => {
        try {
          const area = document.createElement("textarea");
          area.value = text;
          area.setAttribute("readonly", "");
          area.style.position = "fixed";
          area.style.opacity = "0";
          document.body.appendChild(area);
          area.select();
          document.execCommand("copy");
          document.body.removeChild(area);
          resolve();
        } catch (err) {
          reject(err);
        }
      });
    }

    const SCP_ID_RE = /^scp-(?:[a-z]{2,3}-)?\d+(?:-(?:jp|ko|fr|ru|cn|es|pl|cs|de|it|pt|pt-br|th|vn|zh|zh-tr|tr|id|ua|int|j|ex|arc|d|cu|v)){0,2}$/i;

    const NO_IMG_SVG = '<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="3" y="5" width="18" height="14" rx="2"/><circle cx="8.5" cy="10" r="1.5"/><path d="M21 16l-5-5-4 4-2-2-5 5"/></svg><span>NO IMAGE</span>';

    function readingLenBadge(chars) {
      const n = Number(chars || 0);
      if (!Number.isFinite(n) || n <= 0) return "";
      if (locale === "ja") {
        if (n < 5000) return "短編";
        if (n < 15000) return "中編";
        return "長編";
      }
      return SCPDocsReadingLists.estimateReadingTime(n, locale, ui);
    }

    function articleRow(article, index, notes, fallbackReason) {
      const item = document.createElement("li");
      item.className = "reading-list-article art-row";

      const head = document.createElement("div");
      head.className = "art-row-head";

      const link = document.createElement("a");
      link.className = "art-row-link";
      link.href = article.url;
      link.target = "_blank";
      link.rel = "noopener noreferrer";

      const isScp = SCP_ID_RE.test(String(article.id || ""));
      const codeLabel = isScp ? String(article.id).toUpperCase() : (ui.kind_labels[article.kindKey] || article.kind || "Tale");

      const topRow = document.createElement("div");
      topRow.className = "art-row-top";
      const codeEl = document.createElement("span");
      codeEl.className = "art-row-code";
      codeEl.textContent = codeLabel;
      topRow.append(codeEl);

      const lenLbl = readingLenBadge(article.characters);
      if (lenLbl) {
        const c = document.createElement("span");
        c.className = "art-chip";
        c.textContent = lenLbl;
        topRow.append(c);
      }
      const score = Number(article.score || 0);
      if (score !== 0 || article.kind !== "Canon") {
        const s = document.createElement("span");
        s.className = "art-chip art-chip-score";
        s.textContent = `${score > 0 ? "+" : ""}${score}`;
        topRow.append(s);
      }

      const titleEl = document.createElement("b");
      titleEl.className = "art-row-title";
      titleEl.textContent = article.title;
      link.append(topRow, titleEl);

      const ocRaw = String(article.objectClass || "").toLowerCase();
      const visibleTags = (article.tags || [])
        .filter(t => t && t.toLowerCase() !== ocRaw && t.toLowerCase() !== String(article.id || "").toLowerCase())
        .slice(0, 3);
      if (ocRaw || visibleTags.length > 0) {
        const tagRow = document.createElement("div");
        tagRow.className = "art-row-tags";
        if (ocRaw) {
          const oc = document.createElement("span");
          oc.className = `art-oc-badge oc-${ocRaw.replace(/[^a-z-]/g, "")}`;
          oc.textContent = ocRaw === "esoteric-class" ? "Esoteric" : ocRaw.charAt(0).toUpperCase() + ocRaw.slice(1);
          tagRow.append(oc);
        }
        for (const t of visibleTags) {
          const chip = document.createElement("span");
          chip.className = "art-chip art-chip-tag";
          chip.textContent = t;
          tagRow.append(chip);
        }
        link.append(tagRow);
      }

      const thumbWrap = document.createElement("a");
      thumbWrap.className = "art-row-thumb-wrap";
      thumbWrap.href = article.url;
      thumbWrap.target = "_blank";
      thumbWrap.rel = "noopener noreferrer";
      thumbWrap.setAttribute("aria-hidden", "true");
      thumbWrap.tabIndex = -1;
      const showEmpty = () => {
        thumbWrap.classList.add("is-empty");
        thumbWrap.innerHTML = NO_IMG_SVG;
      };
      if (article.img) {
        const img = document.createElement("img");
        img.className = "art-row-thumb";
        img.src = article.img;
        img.alt = "";
        img.loading = "lazy";
        img.decoding = "async";
        img.referrerPolicy = "no-referrer";
        img.addEventListener("error", showEmpty, { once: true });
        thumbWrap.append(img);
      } else {
        showEmpty();
      }

      head.append(link, thumbWrap);
      item.append(head);

      const reasonText = notes?.reason || fallbackReason || article.desc || "";
      if (reasonText) {
        const reason = document.createElement("p");
        reason.className = "reading-list-reason art-row-desc";
        reason.textContent = reasonText;
        item.append(reason);
      }
      if (notes?.originalUrl && notes?.author) {
        const credit = document.createElement("p");
        credit.className = "reading-list-meta";
        const original = document.createElement("a");
        original.href = notes.originalUrl;
        original.target = "_blank";
        original.rel = "noopener noreferrer";
        original.textContent = `原作: ${notes.author}`;
        const license = document.createElement("a");
        license.href = notes.licenseUrl || "";
        license.textContent = notes.license || "";
        credit.append(original, " · ", license);
        item.append(credit);
      }
      if (isAppleMobile()) {
        const foot = document.createElement("div");
        foot.className = "art-row-foot";
        const app = document.createElement("a");
        app.className = "art-row-app";
        app.href = SCPDocsReadingLists.articleAppURL(article, window.location.href);
        app.textContent = locale === "ja" ? "アプリで開く" : (locale === "ko" ? "앱에서 열기" : "App");
        app.addEventListener("click", event => {
          event.preventDefault();
          SCPDocsReadingLists.openArticleInApp(article, window.location);
        });
        foot.append(app);
        item.append(foot);
      }
      if (typeof SCPDocsExplainerLinks !== "undefined") {
        SCPDocsExplainerLinks.attachExplainers(item, article, locale);
      }
      return item;
    }

    function render(payload, catalog) {
      const themes = Array.isArray(payload.themes) ? payload.themes : [];
      if (themes.length === 0 || catalog.length === 0) throw new Error("empty reading data");
      const articlesByID = new Map(catalog.map(article => [article.id, article]));
      const globalReasons = payload.articleReasons || {};
      let activeThemeId = SCPDocsReadingLists.resolveInitialThemeId(
        themes,
        window.location.search,
        window.location.hash,
      );
      let activeCategory = "all";

      function syncURL(themeId, { push = false } = {}) {
        try {
          const url = new URL(window.location.href);
          if (!push && themeId === themes[0].id && !url.searchParams.has("theme")) return;
          url.searchParams.set("theme", themeId);
          url.hash = "";
          const target = url.pathname + url.search;
          if (push && window.location.pathname + window.location.search !== target) {
            window.history.pushState({ readingTheme: themeId }, "", target);
          } else {
            window.history.replaceState({ readingTheme: themeId }, "", target);
          }
        } catch (_) {
          // ignore restricted history environments
        }
      }

      const pickerDrawer = document.querySelector("#reading-picker-drawer");
      const pickerLabel = pickerDrawer?.querySelector(".reading-picker-label");
      function setPickerState({ open, picked }) {
        if (!pickerDrawer) return;
        pickerDrawer.open = open;
        if (pickerLabel) {
          pickerLabel.textContent = picked
            ? (pickerDrawer.dataset.labelOther || pickerLabel.textContent)
            : (pickerDrawer.dataset.labelPick || pickerLabel.textContent);
        }
      }
      const hasQueryTheme = new URLSearchParams(window.location.search).has("theme");
      setPickerState({ open: !hasQueryTheme, picked: hasQueryTheme });

      function renderTheme(theme, options = {}) {
        activeThemeId = theme.id;
        const resolved = theme.articleIds.map(id => articlesByID.get(id)).filter(Boolean);
        const header = document.createElement("div");
        header.className = "reading-list-header";
        const copy = document.createElement("div");
        const heading = document.createElement("h2");
        heading.textContent = theme.title;
        const description = document.createElement("p");
        description.textContent = theme.description;
        copy.append(heading, description);

        const actions = document.createElement("div");
        actions.className = "reading-list-header-actions";
        const count = document.createElement("p");
        count.className = "reading-list-count";
        count.textContent = `${resolved.length.toLocaleString(ui.number_locale)} ${ui.article_word}`;
        const shareBtn = document.createElement("button");
        shareBtn.type = "button";
        shareBtn.className = "reading-share-btn";
        shareBtn.dataset.readingShare = theme.id;
        shareBtn.textContent = ui.share_button;
        shareBtn.addEventListener("click", () => {
          const shareUrl = shelfShareURL(theme.id);
          copyText(shareUrl).then(() => {
            shareBtn.textContent = ui.share_copied;
            shareBtn.dataset.copied = "true";
            window.setTimeout(() => {
              shareBtn.textContent = ui.share_button;
              delete shareBtn.dataset.copied;
            }, 1800);
          }).catch(() => {
            window.prompt(ui.share_button, shareUrl);
          });
        });
        actions.append(count, shareBtn);
        if (locale === "ja" || locale === "en") {
          const dedLink = document.createElement("a");
          dedLink.className = "reading-share-btn";
          dedLink.href = `reading/${locale}/${theme.id}.html`;
          dedLink.textContent = locale === "ja" ? "専用ページ →" : "Dedicated page →";
          actions.append(dedLink);
        }
        header.append(copy, actions);

        const list = document.createElement("ol");
        list.className = "reading-list-articles art-rows";
        list.replaceChildren(
          ...resolved.map((article, index) =>
            articleRow(article, index, theme.articleNotes?.[article.id], globalReasons[article.id]),
          ),
        );
        panel.replaceChildren(header, list);

        for (const button of themeList.querySelectorAll("button[data-reading-theme]")) {
          button.setAttribute("aria-pressed", String(button.dataset.readingTheme === theme.id));
        }
        if (options.collapsePicker) {
          setPickerState({ open: false, picked: true });
          if (window.scrollY > 0) window.scrollTo({ top: 0, behavior: "instant" });
        }
        if (options.updateURL) syncURL(theme.id, { push: Boolean(options.pushHistory) });
      }

      function applyCategory(categoryId) {
        activeCategory = categoryId;
        themeList.dataset.filtered = categoryId === "all" ? "false" : "true";
        let firstVisibleTheme = null;
        let activeStillVisible = false;
        for (const button of themeList.querySelectorAll("button[data-reading-theme]")) {
          const visible = categoryId === "all" || button.dataset.readingCategory === categoryId;
          button.hidden = !visible;
          if (visible) {
            if (!firstVisibleTheme) {
              firstVisibleTheme = themes.find(t => t.id === button.dataset.readingTheme) || null;
            }
            if (button.dataset.readingTheme === activeThemeId) {
              activeStillVisible = true;
            }
          }
        }
        if (categoryBar) {
          for (const btn of categoryBar.querySelectorAll("button[data-reading-category]")) {
            btn.setAttribute("aria-pressed", String(btn.dataset.readingCategory === categoryId));
          }
        }
        if (!activeStillVisible && firstVisibleTheme) {
          renderTheme(firstVisibleTheme, { updateURL: true });
        }
      }

      // Build category filter bar
      const categories = Array.isArray(payload.categories) ? payload.categories : [];
      if (categoryBar && categories.length > 0) {
        const counts = { all: themes.length };
        for (const theme of themes) {
          if (theme.category) counts[theme.category] = (counts[theme.category] || 0) + 1;
        }
        const catButtons = categories
          .filter(cat => cat.id === "all" || (counts[cat.id] || 0) > 0)
          .map(cat => {
            const btn = document.createElement("button");
            btn.type = "button";
            btn.className = "reading-cat-btn";
            btn.dataset.readingCategory = cat.id;
            btn.setAttribute("aria-pressed", String(cat.id === "all"));
            const badge = document.createElement("span");
            badge.className = "reading-cat-count";
            badge.textContent = String(counts[cat.id] || 0);
            btn.append(`${cat.label} `, badge);
            btn.addEventListener("click", () => applyCategory(cat.id));
            return btn;
          });
        categoryBar.replaceChildren(...catButtons);
      }

      // Build theme shelf buttons
      const buttons = themes.map(theme => {
        const button = document.createElement("button");
        button.type = "button";
        button.dataset.readingTheme = theme.id;
        if (theme.category) button.dataset.readingCategory = theme.category;
        button.setAttribute("aria-pressed", "false");
        const label = document.createElement("strong");
        label.textContent = theme.label;
        const count = document.createElement("span");
        count.textContent = `${theme.articleIds.length.toLocaleString(ui.number_locale)} ${ui.article_word}`;
        button.append(label, count);
        button.addEventListener("click", () => {
          renderTheme(theme, { updateURL: true, pushHistory: true, collapsePicker: true });
        });
        return button;
      });
      themeList.replaceChildren(...buttons);
      themeList.dataset.filtered = "false";
      if (total) total.textContent = themes.length.toLocaleString(ui.number_locale);

      window.addEventListener("popstate", () => {
        const params = new URLSearchParams(window.location.search);
        const qTheme = params.get("theme");
        if (!qTheme) {
          setPickerState({ open: true, picked: false });
          return;
        }
        const matched = themes.find(t => t.id === qTheme);
        if (matched) {
          renderTheme(matched, { updateURL: false, collapsePicker: true });
        }
      });

      const sourceLinks = (Array.isArray(payload.references) ? payload.references : []).map(reference => {
        const link = document.createElement("a");
        link.href = reference.url;
        link.target = "_blank";
        link.rel = "noopener noreferrer";
        link.textContent = `${reference.label} ↗`;
        return link;
      });
      references.replaceChildren(...sourceLinks);

      const initialTheme = themes.find(t => t.id === activeThemeId) || themes[0];
      renderTheme(initialTheme, { updateURL: false });
      if (initialTheme.id !== themes[0].id) {
        const activeBtn = themeList.querySelector(`button[data-reading-theme="${initialTheme.id}"]`);
        if (activeBtn && typeof activeBtn.scrollIntoView === "function") {
          activeBtn.scrollIntoView({ behavior: "instant", inline: "nearest", block: "nearest" });
        }
      }
    }

    async function start() {
      try {
        const recommendationsResponse = await fetch(`assets/recommendations-${assetLocale}.json`, { cache: "no-cache" });
        if (!recommendationsResponse.ok) throw new Error("reading data unavailable");
        const recommendations = await recommendationsResponse.json();
        if (recommendations.ui) ui = { ...ui, ...recommendations.ui };
        if (Array.isArray(recommendations.articles)) {
          render(recommendations, recommendations.articles);
          return;
        }
        const catalogResponse = await fetch("assets/discovery-ja.json", { cache: "no-cache" });
        if (!catalogResponse.ok) throw new Error("reading catalog unavailable");
        const catalogPayload = await catalogResponse.json();
        render(recommendations, Array.isArray(catalogPayload.articles) ? catalogPayload.articles : []);
      } catch (_) {
        if (status) status.textContent = ui.error;
      }
    }

    start();
  })();
}
