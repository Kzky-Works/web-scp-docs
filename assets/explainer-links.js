const SCPDocsExplainerLinks = (() => {
  "use strict";

  const SCP_CODE_RE = /^scp-[a-z0-9-]+$/i;

  // Verified direct explainer URLs for iconic entries; all other entries use site search (zero 404).
  const VERIFIED_DIRECT_JA = {
    "scp-173": {
      aniwota: "https://w.atwiki.jp/aniwotawiki/pages/36585.html",
      pixiv: "https://dic.pixiv.net/a/SCP-173",
    },
  };

  function normalizeQuery(raw) {
    const cleaned = String(raw || "")
      .normalize("NFKC")
      .replace(/[‐‑–—−]/g, "-")
      .replace(/\s+/g, " ")
      .trim();
    if (!cleaned) return "";
    if (/^\d{3,4}(?:-jp|-ex|-j)?$/i.test(cleaned)) {
      return `SCP-${cleaned.toUpperCase()}`;
    }
    if (SCP_CODE_RE.test(cleaned)) {
      return cleaned.toUpperCase();
    }
    return cleaned.slice(0, 48);
  }

  function queryForArticle(article) {
    if (!article) return "";
    const id = String(article.id || "").trim();
    if (SCP_CODE_RE.test(id)) return id.toUpperCase();
    return normalizeQuery(article.title || id);
  }

  function linksForQuery(query, locale) {
    const q = normalizeQuery(query);
    if (!q) return [];
    const loc = String(locale || "").toLowerCase();
    const key = q.toLowerCase();
    const encoded = encodeURIComponent(q);

    if (loc === "ja" || loc.startsWith("ja-")) {
      const direct = VERIFIED_DIRECT_JA[key] || {};
      return [
        {
          id: "aniwota",
          label: "アニヲタWiki",
          url: direct.aniwota || `https://w.atwiki.jp/aniwotawiki/search?keyword=${encoded}`,
        },
        {
          id: "pixiv",
          label: "ピクシブ百科事典",
          url: direct.pixiv || `https://dic.pixiv.net/search?query=${encoded}`,
        },
        {
          id: "nicopedia",
          label: "ニコニコ大百科",
          url: `https://dic.nicovideo.jp/s/${encoded}`,
        },
      ];
    }

    if (loc === "en" || loc.startsWith("en-")) {
      return [
        {
          id: "scpdeclassified",
          label: "r/SCPDeclassified",
          url: `https://www.reddit.com/r/SCPDeclassified/search/?q=${encoded}&restrict_sr=1`,
        },
        {
          id: "exploring",
          label: "The Exploring Series",
          url: `https://www.youtube.com/@TheExploringSeries/search?query=${encoded}`,
        },
      ];
    }

    return [];
  }

  function linksForArticle(article, locale) {
    return linksForQuery(queryForArticle(article), locale);
  }

  function createExplainerRow(article, locale) {
    if (typeof document === "undefined") return null;
    const links = linksForArticle(article, locale);
    if (links.length === 0) return null;

    const isJa = String(locale || "").toLowerCase().startsWith("ja");
    const row = document.createElement("div");
    row.className = "explainer-links";

    const label = document.createElement("span");
    label.className = "explainer-links-label";
    label.textContent = isJa ? "解説を探す:" : "Explainers:";
    row.append(label);

    links.forEach((item, index) => {
      if (index > 0) {
        const sep = document.createElement("span");
        sep.className = "explainer-links-sep";
        sep.setAttribute("aria-hidden", "true");
        sep.textContent = "·";
        row.append(sep);
      }
      const a = document.createElement("a");
      a.href = item.url;
      a.target = "_blank";
      a.rel = "noopener noreferrer";
      a.textContent = `${item.label} ↗`;
      row.append(a);
    });

    return row;
  }

  return {
    createExplainerRow,
    linksForArticle,
    linksForQuery,
    normalizeQuery,
    queryForArticle,
  };
})();

if (typeof module !== "undefined" && module.exports) {
  module.exports = SCPDocsExplainerLinks;
}

if (typeof document !== "undefined") {
  (() => {
    "use strict";

    function initLookupWidget() {
      const form = document.querySelector("#explainer-lookup-form");
      if (!form) return;
      const input = form.querySelector("#explainer-lookup-query");
      const results = document.querySelector("#explainer-lookup-results");
      if (!input || !results) return;

      const locale = String(form.dataset.lookupLocale || document.documentElement.lang || "en").toLowerCase();
      const isJa = locale.startsWith("ja");

      function renderLinks(rawValue) {
        const query = SCPDocsExplainerLinks.normalizeQuery(rawValue) || "SCP-173";
        const encoded = encodeURIComponent(query);
        const siteLinks = SCPDocsExplainerLinks.linksForQuery(query, locale);
        const allLinks = isJa
          ? [
              { label: "SCP Docs 記事検索", url: `discover-ja.html?q=${encoded}`, internal: true },
              ...siteLinks,
              { label: "SCP-JP 公式検索", url: `https://scp-jp.wikidot.com/search:site/q/${encoded}`, internal: false },
            ]
          : [
              { label: "SCP Docs Search", url: `discover.html?q=${encoded}`, internal: true },
              ...siteLinks,
              { label: "SCP Wiki Search", url: `https://scp-wiki.wikidot.com/search:site/q/${encoded}`, internal: false },
            ];

        const nodes = allLinks.map(item => {
          const a = document.createElement("a");
          a.className = item.internal ? "lookup-chip lookup-chip-primary" : "lookup-chip";
          a.href = item.url;
          if (!item.internal) {
            a.target = "_blank";
            a.rel = "noopener noreferrer";
          }
          a.textContent = item.internal ? `${query} — ${item.label} →` : `${query} — ${item.label} ↗`;
          return a;
        });
        results.replaceChildren(...nodes);
      }

      input.addEventListener("input", () => renderLinks(input.value));
      form.addEventListener("submit", event => {
        event.preventDefault();
        renderLinks(input.value);
      });
      form.querySelectorAll("[data-lookup-preset]").forEach(btn => {
        btn.addEventListener("click", () => {
          input.value = btn.dataset.lookupPreset || "";
          renderLinks(input.value);
        });
      });

      renderLinks(input.value || "SCP-173");
    }

    if (document.readyState === "loading") {
      document.addEventListener("DOMContentLoaded", initLookupWidget, { once: true });
    } else {
      initLookupWidget();
    }
  })();
}
