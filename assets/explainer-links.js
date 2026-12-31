const SCPDocsExplainerLinks = (() => {
  "use strict";

  const SCP_CODE_RE = /^scp-(?:[a-z]{2,3}-)?\d{3,4}(?:-[a-z0-9]{1,4})*$/i;
  let cachedEntries = null;
  let loadPromise = null;

  function normalizeId(raw) {
    const cleaned = String(raw || "")
      .normalize("NFKC")
      .replace(/[‐‑–—−]/g, "-")
      .replace(/\s+/g, " ")
      .trim();
    if (!cleaned) return "";
    if (/^\d{3,4}(?:-[a-z0-9]{1,4})*$/i.test(cleaned)) {
      return `scp-${cleaned.toLowerCase()}`;
    }
    if (SCP_CODE_RE.test(cleaned)) {
      return cleaned.toLowerCase();
    }
    return cleaned.toLowerCase();
  }

  function formatCode(id) {
    const norm = normalizeId(id);
    return SCP_CODE_RE.test(norm) ? norm.toUpperCase() : norm;
  }

  function appendCurated(out, record, allowedLangs) {
    if (!Array.isArray(record.curated)) return;
    for (const item of record.curated) {
      if (!item || !item.url || !item.label) continue;
      const itemLang = String(item.lang || "").toLowerCase();
      if (allowedLangs.includes(itemLang)) {
        out.push({ id: "curated", label: item.label, url: item.url });
      }
    }
  }

  function linksForArticle(article, locale, entriesMap = cachedEntries) {
    if (!article || !entriesMap) return [];
    const id = normalizeId(typeof article === "string" ? article : article.id);
    if (!id) return [];
    const record = entriesMap[id];
    if (!record) return [];

    const loc = String(locale || "").toLowerCase();
    const out = [];

    if (loc === "ja" || loc.startsWith("ja-")) {
      if (record.aniwota) out.push({ id: "aniwota", label: "アニヲタWiki", url: record.aniwota });
      if (record.pixiv) out.push({ id: "pixiv", label: "ピクシブ百科事典", url: record.pixiv });
      if (record.nicopedia) out.push({ id: "nicopedia", label: "ニコニコ大百科", url: record.nicopedia });
      if (record.yt_404studio) out.push({ id: "yt_404studio", label: "404studio (YouTube)", url: record.yt_404studio });
      if (record.yt_sally) out.push({ id: "yt_sally", label: "サリーの部屋 (YouTube)", url: record.yt_sally });
      appendCurated(out, record, ["ja"]);
      return out;
    }

    if (loc === "en" || loc.startsWith("en-")) {
      if (record.scpdeclassified) {
        out.push({ id: "scpdeclassified", label: "r/SCPDeclassified", url: record.scpdeclassified });
      }
      if (record.yt_exploring) {
        out.push({ id: "yt_exploring", label: "The Exploring Series (YouTube)", url: record.yt_exploring });
      }
      if (record.yt_volgun) {
        out.push({ id: "yt_volgun", label: "The Volgun (YouTube)", url: record.yt_volgun });
      }
      if (record.yt_site42) {
        out.push({ id: "yt_site42", label: "Site-42 (YouTube)", url: record.yt_site42 });
      }
      appendCurated(out, record, ["en"]);
      return out;
    }

    if (loc === "ko" || loc.startsWith("ko-")) {
      if (record.namuwiki) out.push({ id: "namuwiki", label: "나무위키", url: record.namuwiki });
      appendCurated(out, record, ["ko"]);
      return out;
    }

    if (loc === "zh-hans" || loc === "zh-cn" || loc === "zh-hant" || loc === "zh-tw" || loc === "zh") {
      if (record.moegirl) out.push({ id: "moegirl", label: "萌娘百科", url: record.moegirl });
      appendCurated(out, record, ["zh", loc]);
      return out;
    }

    if (loc === "de" || loc.startsWith("de-")) {
      if (record.yt_de_official) {
        out.push({ id: "yt_de_official", label: "SCP Foundation DE (YouTube)", url: record.yt_de_official });
      }
      appendCurated(out, record, ["de"]);
      return out;
    }

    if (loc === "it" || loc.startsWith("it-")) {
      if (record.yt_it_ferdinand) {
        out.push({ id: "yt_it_ferdinand", label: "Dr. D. Ferdinand (YouTube)", url: record.yt_it_ferdinand });
      }
      appendCurated(out, record, ["it"]);
      return out;
    }

    if (loc === "fr" || loc.startsWith("fr-")) {
      if (record.yt_fr_archives) {
        out.push({ id: "yt_fr_archives", label: "Archives Fondation SCP (YouTube)", url: record.yt_fr_archives });
      }
      appendCurated(out, record, ["fr"]);
      return out;
    }

    if (loc === "ru" || loc.startsWith("ru-")) {
      if (record.yt_ru_protocols) {
        out.push({ id: "yt_ru_protocols", label: "Протоколы SCP (YouTube)", url: record.yt_ru_protocols });
      }
      appendCurated(out, record, ["ru"]);
      return out;
    }

    if (loc === "pl" || loc.startsWith("pl-")) {
      if (record.yt_pl_piofli) {
        out.push({ id: "yt_pl_piofli", label: "piofli (YouTube)", url: record.yt_pl_piofli });
      }
      appendCurated(out, record, ["pl"]);
      return out;
    }

    if (loc === "cs" || loc.startsWith("cs-")) {
      if (record.yt_cs_archivy) {
        out.push({ id: "yt_cs_archivy", label: "Nadační Archivy (YouTube)", url: record.yt_cs_archivy });
      }
      appendCurated(out, record, ["cs"]);
      return out;
    }

    if (loc === "tr" || loc.startsWith("tr-")) {
      if (record.yt_tr_scptr) {
        out.push({ id: "yt_tr_scptr", label: "SCP Türkiye (YouTube)", url: record.yt_tr_scptr });
      }
      appendCurated(out, record, ["tr"]);
      return out;
    }

    if (loc === "vi" || loc.startsWith("vi-")) {
      if (record.yt_vn_official) {
        out.push({ id: "yt_vn_official", label: "SCP Foundation Vietnam (YouTube)", url: record.yt_vn_official });
      }
      appendCurated(out, record, ["vi"]);
      return out;
    }

    return [];
  }

  function labelForLocale(locale) {
    const loc = String(locale || "").toLowerCase();
    if (loc.startsWith("ja")) return "解説:";
    if (loc.startsWith("ko")) return "해설:";
    if (loc === "zh-hant" || loc === "zh-tw") return "解說:";
    if (loc.startsWith("zh")) return "解说:";
    if (loc.startsWith("de")) return "Erklärung / Audio:";
    if (loc.startsWith("it")) return "Spiegazione:";
    if (loc.startsWith("fr")) return "Audio / Explication:";
    if (loc.startsWith("ru")) return "Разбор:";
    if (loc.startsWith("pl")) return "Omówienie:";
    if (loc.startsWith("cs")) return "Záznam / Audio:";
    if (loc.startsWith("tr")) return "Açıklama:";
    if (loc.startsWith("vi")) return "Giải thích:";
    return "Explainer:";
  }

  function loadIndex() {
    if (cachedEntries) return Promise.resolve(cachedEntries);
    if (loadPromise) return loadPromise;
    if (typeof fetch !== "function") return Promise.resolve({});
    loadPromise = fetch("assets/explainer-index.json", { cache: "default" })
      .then(res => (res.ok ? res.json() : null))
      .then(payload => {
        cachedEntries = (payload && payload.entries) || {};
        return cachedEntries;
      })
      .catch(() => {
        cachedEntries = {};
        return cachedEntries;
      });
    return loadPromise;
  }

  function toggleLabelForLocale(locale) {
    const loc = String(locale || "").toLowerCase();
    if (loc.startsWith("ja")) return "解説あり";
    if (loc.startsWith("ko")) return "해설 있음";
    if (loc === "zh-hant" || loc === "zh-tw") return "有解說";
    if (loc.startsWith("zh")) return "有解说";
    if (loc.startsWith("de")) return "Erklärung";
    if (loc.startsWith("it")) return "Spiegazione";
    if (loc.startsWith("fr")) return "Explication";
    if (loc.startsWith("ru")) return "Есть разбор";
    if (loc.startsWith("pl")) return "Omówienie";
    if (loc.startsWith("cs")) return "Rozbor";
    if (loc.startsWith("tr")) return "Açıklama";
    if (loc.startsWith("vi")) return "Có giải thích";
    return "Explainers";
  }

  function shortLabelForLocale(locale) {
    const loc = String(locale || "").toLowerCase();
    if (loc.startsWith("ja")) return "解説";
    if (loc.startsWith("ko")) return "해설";
    if (loc === "zh-hant" || loc === "zh-tw") return "解說";
    if (loc.startsWith("zh")) return "解说";
    if (loc.startsWith("de")) return "Erklärung";
    if (loc.startsWith("it")) return "Spiegazione";
    if (loc.startsWith("fr")) return "Explication";
    if (loc.startsWith("ru")) return "Разбор";
    if (loc.startsWith("pl")) return "Omówienie";
    if (loc.startsWith("cs")) return "Rozbor";
    if (loc.startsWith("tr")) return "Açıklama";
    if (loc.startsWith("vi")) return "Giải thích";
    return "Explainers";
  }

  function buildExplainerBar(links, locale) {
    if (typeof document === "undefined" || !links || links.length === 0) return null;
    const bar = document.createElement("div");
    bar.className = "explainer-links art-row-exp-bar";

    const lbl = document.createElement("span");
    lbl.className = "art-row-exp-label";
    lbl.textContent = shortLabelForLocale(locale);
    bar.append(lbl);

    for (const item of links) {
      const a = document.createElement("a");
      a.href = item.url;
      a.target = "_blank";
      a.rel = "noopener noreferrer";
      a.textContent = `${item.label} ↗`;
      bar.append(a);
    }
    return bar;
  }

  function createExplainerRow(article, locale, entriesMap = cachedEntries) {
    return buildExplainerBar(linksForArticle(article, locale, entriesMap), locale);
  }

  function attachExplainers(container, article, locale) {
    if (!container || typeof document === "undefined") return;
    const apply = entriesMap => {
      const row = container.classList?.contains("art-row")
        ? container
        : (container.closest?.(".art-row") || container);
      if (row.querySelector(".art-row-exp-bar")) return;
      const bar = buildExplainerBar(linksForArticle(article, locale, entriesMap), locale);
      if (!bar) return;
      let foot = row.querySelector(":scope > .art-row-foot");
      if (!foot) {
        foot = document.createElement("div");
        foot.className = "art-row-foot";
        row.append(foot);
      }
      foot.prepend(bar);
    };
    if (cachedEntries) {
      apply(cachedEntries);
    } else {
      loadIndex().then(apply);
    }
  }

  return {
    attachExplainers,
    createExplainerRow,
    formatCode,
    linksForArticle,
    loadIndex,
    normalizeId,
  };
})();

if (typeof document !== "undefined") {
  (() => {
    "use strict";

    // Preload index once on pages that include this helper.
    SCPDocsExplainerLinks.loadIndex();

    function initLookupWidget() {
      const form = document.querySelector("#explainer-lookup-form");
      if (!form) return;
      const input = form.querySelector("#explainer-lookup-query");
      const results = document.querySelector("#explainer-lookup-results");
      if (!input || !results) return;

      const rawLocale = String(form.dataset.lookupLocale || document.documentElement.lang || "en").toLowerCase();
      const discoverHref = form.dataset.discoverHref || (rawLocale === "en" ? "discover.html" : `discover-${rawLocale}.html`);
      const LOOKUP_COPY = {
        ja: { view: c => `${c} — SCP Docs で見る →`, empty: c => `${c} の直接解説ページは未収録です` },
        en: { view: c => `${c} — View in SCP Docs →`, empty: c => `No direct explainer page indexed for ${c} yet` },
        fr: { view: c => `${c} — Voir dans SCP Docs →`, empty: c => `Aucune explication directe indexée pour ${c} pour l'instant` },
        ru: { view: c => `${c} — Открыть в SCP Docs →`, empty: c => `Прямой разбор для ${c} пока не добавлен` },
        ko: { view: c => `${c} — SCP Docs에서 보기 →`, empty: c => `${c}의 직접 해설 페이지가 아직 등록되지 않았습니다` },
        es: { view: c => `${c} — Ver en SCP Docs →`, empty: c => `Aún no hay una explicación directa indexada para ${c}` },
        pl: { view: c => `${c} — Zobacz w SCP Docs →`, empty: c => `Brak jeszcze zindeksowanego omówienia dla ${c}` },
        cs: { view: c => `${c} — Zobrazit v SCP Docs →`, empty: c => `Pro ${c} zatím není indexovaný přímý rozbor` },
        de: { view: c => `${c} — In SCP Docs ansehen →`, empty: c => `Für ${c} ist noch keine direkte Erklärung indexiert` },
        it: { view: c => `${c} — Vedi su SCP Docs →`, empty: c => `Nessuna spiegazione diretta ancora indicizzata per ${c}` },
        "pt-br": { view: c => `${c} — Ver no SCP Docs →`, empty: c => `Ainda não há explicação direta indexada para ${c}` },
        th: { view: c => `${c} — ดูใน SCP Docs →`, empty: c => `ยังไม่มีลิงก์อธิบายโดยตรงสำหรับ ${c}` },
        vi: { view: c => `${c} — Xem trong SCP Docs →`, empty: c => `Chưa có trang giải thích trực tiếp cho ${c}` },
        "zh-hans": { view: c => `${c} — 在 SCP Docs 查看 →`, empty: c => `暂未收录 ${c} 的直达解说页面` },
        "zh-hant": { view: c => `${c} — 在 SCP Docs 查看 →`, empty: c => `尚未收錄 ${c} 的直達解說頁面` },
        tr: { view: c => `${c} — SCP Docs'ta gör →`, empty: c => `${c} için henüz doğrudan açıklama bağlantısı yok` },
        id: { view: c => `${c} — Lihat di SCP Docs →`, empty: c => `Belum ada tautan penjelasan langsung untuk ${c}` },
      };
      const ui = LOOKUP_COPY[rawLocale] || LOOKUP_COPY[rawLocale.split("-")[0]] || LOOKUP_COPY.en;

      async function renderLinks(rawValue) {
        const entries = await SCPDocsExplainerLinks.loadIndex();
        const normId = SCPDocsExplainerLinks.normalizeId(rawValue || "SCP-173");
        const code = SCPDocsExplainerLinks.formatCode(normId) || "SCP-173";
        let directLinks = SCPDocsExplainerLinks.linksForArticle(normId, rawLocale, entries);
        let fallbackEn = false;
        if (directLinks.length === 0 && !rawLocale.startsWith("en") && !rawLocale.startsWith("ja")) {
          const enLinks = SCPDocsExplainerLinks.linksForArticle(normId, "en", entries);
          if (enLinks.length > 0) {
            directLinks = enLinks;
            fallbackEn = true;
          }
        }

        const nodes = [];
        const appSearch = document.createElement("a");
        appSearch.className = "lookup-chip lookup-chip-primary";
        appSearch.href = `${discoverHref}?q=${encodeURIComponent(code)}`;
        appSearch.textContent = ui.view(code);
        nodes.push(appSearch);

        if (directLinks.length > 0) {
          for (const item of directLinks) {
            const a = document.createElement("a");
            a.className = "lookup-chip";
            a.href = item.url;
            a.target = "_blank";
            a.rel = "noopener noreferrer";
            a.textContent = fallbackEn ? `${code} — ${item.label} (EN) ↗` : `${code} — ${item.label} ↗`;
            nodes.push(a);
          }
        } else {
          const empty = document.createElement("span");
          empty.className = "lookup-empty";
          empty.textContent = ui.empty(code);
          nodes.push(empty);
        }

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
