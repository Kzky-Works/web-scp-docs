const SCPDocsCardMakerCore = (() => {
  "use strict";

  const VALID_COUNTS = [4, 6, 9];
  const VALID_THEMES = ["dossier", "terminal", "sigma9"];

  function normalize(value) {
    return String(value || "")
      .normalize("NFKC")
      .toLowerCase()
      .replace(/[‐‑–—−]/g, "-")
      .replace(/\s+/g, " ")
      .trim();
  }

  function clampCount(value) {
    const num = Number(value);
    return VALID_COUNTS.includes(num) ? num : 9;
  }

  function normalizeTheme(value) {
    return VALID_THEMES.includes(value) ? value : "dossier";
  }

  function addArticle(selected, article, maxCount) {
    if (!article || !article.id) return selected;
    if (selected.some(item => item.id === article.id)) return selected;
    if (selected.length >= maxCount) return selected;
    return [...selected, article];
  }

  function removeArticle(selected, id) {
    return selected.filter(item => item.id !== id);
  }

  function moveArticle(selected, index, delta) {
    const target = index + delta;
    if (index < 0 || target < 0 || index >= selected.length || target >= selected.length) {
      return selected;
    }
    const next = [...selected];
    [next[index], next[target]] = [next[target], next[index]];
    return next;
  }

  function searchMatches(catalog, query, limit = 18) {
    const needle = normalize(query);
    if (!needle) {
      return [...catalog]
        .sort((a, b) => Number(b.score || 0) - Number(a.score || 0))
        .slice(0, limit);
    }
    const tokens = needle.split(" ").filter(Boolean);
    const scored = [];
    for (const article of catalog) {
      const id = normalize(article.id);
      const title = normalize(article.title);
      const tags = (article.tags || []).map(normalize);
      const haystack = `${id} ${title} ${tags.join(" ")}`;
      if (tokens.some(token => !haystack.includes(token))) continue;
      let rank = Math.min(Number(article.score || 0), 1000) / 20;
      if (id === needle) rank += 2000;
      else if (id.startsWith(needle)) rank += 900;
      else if (id.includes(needle)) rank += 500;
      if (title === needle) rank += 1500;
      else if (title.includes(needle)) rank += 450;
      if (tags.includes(needle)) rank += 300;
      scored.push({ article, rank });
    }
    scored.sort((a, b) => b.rank - a.rank);
    return scored.slice(0, limit).map(entry => entry.article);
  }

  function randomFill(catalog, selected, targetCount, rng = Math.random) {
    const seen = new Set(selected.map(item => item.id));
    const pool = catalog.filter(item => !seen.has(item.id) && Number(item.score || 0) >= 50);
    const source = pool.length >= (targetCount - selected.length) ? pool : catalog.filter(item => !seen.has(item.id));
    const copy = [...source];
    for (let i = copy.length - 1; i > 0; i -= 1) {
      const j = Math.floor(rng() * (i + 1));
      [copy[i], copy[j]] = [copy[j], copy[i]];
    }
    return [...selected, ...copy.slice(0, Math.max(0, targetCount - selected.length))];
  }

  function buildPostText({ title, selected, locale, pageURL }) {
    const ids = selected.map(item => item.id.toUpperCase()).join(" / ");
    if (locale === "ja") {
      return [
        title || `私を構成するSCP ${selected.length}選`,
        ids,
        "",
        `カード作成 👉 ${pageURL}`,
        "via @SCPdocs #SCP #SCPdocs",
      ].join("\n");
    }
    return [
      title || `My Top ${selected.length} SCPs`,
      ids,
      "",
      `Make yours 👉 ${pageURL}`,
      "via @SCPdocs #SCP #SCPdocs",
    ].join("\n");
  }

  return {
    VALID_COUNTS,
    VALID_THEMES,
    addArticle,
    buildPostText,
    clampCount,
    moveArticle,
    normalize,
    normalizeTheme,
    randomFill,
    removeArticle,
    searchMatches,
  };
})();

if (typeof document !== "undefined") {
  (() => {
    "use strict";

    const canvas = document.querySelector("#card-maker-canvas");
    if (!canvas) return;

    const main = document.querySelector("main[data-card-locale]") || document.documentElement;
    const locale = String(main.dataset?.cardLocale || document.documentElement.lang || "en").toLowerCase().startsWith("ja") ? "ja" : "en";
    const catalogPath = main.dataset?.cardCatalog || (locale === "ja" ? "assets/discovery-ja.json" : "assets/discovery-en.json");
    const pageCanonical = locale === "ja" ? "https://scpdocs.link/card-maker-ja.html" : "https://scpdocs.link/card-maker.html";

    const titleInput = document.querySelector("#card-title-input");
    const handleInput = document.querySelector("#card-handle-input");
    const countButtons = [...document.querySelectorAll("[data-card-count]")];
    const themeButtons = [...document.querySelectorAll("[data-card-theme]")];
    const searchInput = document.querySelector("#card-search-input");
    const searchList = document.querySelector("#card-search-results");
    const selectedList = document.querySelector("#card-selected-list");
    const slotCountEl = document.querySelector("#card-slot-count");
    const randomFillBtn = document.querySelector("#card-random-fill");
    const clearAllBtn = document.querySelector("#card-clear-all");
    const downloadBtn = document.querySelector("#card-download-png");
    const copyPostBtn = document.querySelector("#card-copy-post");
    const shareXLink = document.querySelector("#card-share-x");
    const statusEl = document.querySelector("#card-maker-status");

    const UI = locale === "ja"
      ? {
        defaultTitle: count => `私を構成するSCP ${count}選`,
        loading: "カタログを読み込んでいます…",
        ready: total => `${total.toLocaleString("ja-JP")}記事から検索してカードに追加できます。`,
        loadError: "カタログを読み込めませんでした。再読み込みしてお試しください。",
        emptySlots: "左の検索欄から推しSCPを選ぶか、「おまかせ補完」を押してください。",
        add: "追加",
        added: "追加済み",
        full: "上限",
        copied: "投稿文をコピーしました！",
        downloaded: "PNGカードを保存しました！",
        emptyDownload: "まず1本以上のSCPを選んでください。",
        slotProgress: (n, max) => `${n} / ${max} 本選択中`,
      }
      : {
        defaultTitle: count => `My Top ${count} SCPs`,
        loading: "Loading SCP catalog…",
        ready: total => `Search across ${total.toLocaleString("en-US")} articles to build your card.`,
        loadError: "Could not load the catalog. Please reload and try again.",
        emptySlots: "Pick your favorite SCPs from the search list or tap Auto-fill.",
        add: "Add",
        added: "Added",
        full: "Full",
        copied: "Post text copied!",
        downloaded: "PNG card saved!",
        emptyDownload: "Pick at least 1 SCP article first.",
        slotProgress: (n, max) => `${n} / ${max} selected`,
      };

    const THEMES = {
      dossier: {
        bg: "#f4f0e6",
        grid: "rgba(31,36,40,0.045)",
        cardBg: "#fffdf8",
        cardBorder: "#bdb2a0",
        ink: "#18252d",
        inkSoft: "#4d555b",
        muted: "#72756f",
        accent: "#b72d2d",
        badgeBg: "#f3e8d8",
        footerBg: "#18252d",
        footerText: "#f4f0e6",
        stamp: "CLASSIFIED SELECTION",
      },
      terminal: {
        bg: "#10151b",
        grid: "rgba(255,255,255,0.04)",
        cardBg: "#18212b",
        cardBorder: "#324152",
        ink: "#f3f1ea",
        inkSoft: "#b9c2cb",
        muted: "#8291a1",
        accent: "#e54848",
        badgeBg: "#243140",
        footerBg: "#0a0e12",
        footerText: "#d8dee6",
        stamp: "FOUNDATION TERMINAL",
      },
      sigma9: {
        bg: "#f9f9f7",
        grid: "rgba(140,20,20,0.04)",
        cardBg: "#ffffff",
        cardBorder: "#cfcac2",
        ink: "#1a1a1a",
        inkSoft: "#4a4a4a",
        muted: "#767676",
        accent: "#990011",
        badgeBg: "#f4ecec",
        footerBg: "#4a1015",
        footerText: "#faf7f5",
        stamp: "SIGMA-9 ARCHIVE",
      },
    };

    const CLASS_COLORS = {
      safe: "#2e7d32",
      euclid: "#c47f17",
      keter: "#c62828",
      thaumiel: "#1565c0",
      apollyon: "#7b1fa2",
      archon: "#00695c",
      neutralized: "#616161",
      explained: "#455a64",
    };

    let catalog = [];
    let selected = [];
    let targetCount = 9;
    let theme = "dossier";
    let customTitleTouched = false;

    function currentTitle() {
      const val = titleInput.value.trim();
      return val || UI.defaultTitle(targetCount);
    }

    function wrapText(ctx, text, maxWidth, maxLines) {
      const chars = [...String(text || "")];
      const lines = [];
      let line = "";
      for (let i = 0; i < chars.length; i += 1) {
        const test = line + chars[i];
        if (ctx.measureText(test).width > maxWidth && line.length > 0) {
          lines.push(line.trim());
          line = chars[i];
          if (lines.length === maxLines - 1) {
            let rest = (line + chars.slice(i + 1).join("")).trim();
            while (rest.length > 1 && ctx.measureText(`${rest}…`).width > maxWidth) {
              rest = rest.slice(0, -1);
            }
            lines.push(rest.length < (line + chars.slice(i + 1).join("")).trim().length ? `${rest}…` : rest);
            return lines;
          }
        } else {
          line = test;
        }
      }
      if (line.trim()) lines.push(line.trim());
      return lines.slice(0, maxLines);
    }

    function drawCard() {
      const W = 1200;
      const H = 1500;
      canvas.width = W;
      canvas.height = H;
      const ctx = canvas.getContext("2d");
      const palette = THEMES[theme] || THEMES.dossier;

      // Background + archival ruled lines
      ctx.fillStyle = palette.bg;
      ctx.fillRect(0, 0, W, H);
      ctx.strokeStyle = palette.grid;
      ctx.lineWidth = 1;
      for (let y = 40; y < H; y += 36) {
        ctx.beginPath();
        ctx.moveTo(0, y);
        ctx.lineTo(W, y);
        ctx.stroke();
      }

      // Top accent bar
      ctx.fillStyle = palette.accent;
      ctx.fillRect(0, 0, W, 14);

      // Header section
      const pad = 56;
      ctx.fillStyle = palette.accent;
      ctx.font = '800 18px ui-monospace, "SF Mono", Menlo, monospace';
      ctx.fillText(`● FILE / ${palette.stamp}`, pad, 64);

      const handle = handleInput.value.trim();
      if (handle) {
        ctx.fillStyle = palette.muted;
        ctx.font = '700 22px ui-monospace, "SF Mono", Menlo, monospace';
        const displayHandle = handle.startsWith("@") ? handle : `@${handle}`;
        const tw = ctx.measureText(displayHandle).width;
        ctx.fillText(displayHandle, W - pad - tw, 64);
      }

      ctx.fillStyle = palette.ink;
      ctx.font = '800 54px system-ui, -apple-system, "Hiragino Sans", sans-serif';
      const titleLines = wrapText(ctx, currentTitle(), W - pad * 2, 1);
      ctx.fillText(titleLines[0] || "", pad, 136);

      ctx.strokeStyle = palette.cardBorder;
      ctx.lineWidth = 2;
      ctx.beginPath();
      ctx.moveTo(pad, 166);
      ctx.lineTo(W - pad, 166);
      ctx.stroke();

      // Grid geometry
      const cols = targetCount === 9 ? 3 : 2;
      const rows = Math.ceil(targetCount / cols);
      const gap = 20;
      const gridTop = 196;
      const footerH = 104;
      const gridBottom = H - footerH - 32;
      const gridW = W - pad * 2;
      const gridH = gridBottom - gridTop;
      const cellW = (gridW - gap * (cols - 1)) / cols;
      const cellH = (gridH - gap * (rows - 1)) / rows;

      for (let i = 0; i < targetCount; i += 1) {
        const col = i % cols;
        const row = Math.floor(i / cols);
        const x = pad + col * (cellW + gap);
        const y = gridTop + row * (cellH + gap);
        const article = selected[i];

        // Card container
        ctx.fillStyle = palette.cardBg;
        ctx.fillRect(x, y, cellW, cellH);
        ctx.strokeStyle = palette.cardBorder;
        ctx.lineWidth = 2;
        ctx.strokeRect(x, y, cellW, cellH);

        // Top red notch
        ctx.fillStyle = palette.accent;
        ctx.fillRect(x, y, Math.min(72, cellW * 0.25), 6);

        const inner = cols === 3 ? 22 : 28;
        const idxLabel = String(i + 1).padStart(2, "0");

        if (!article) {
          ctx.fillStyle = palette.muted;
          ctx.font = '800 26px ui-monospace, "SF Mono", Menlo, monospace';
          ctx.fillText(idxLabel, x + inner, y + inner + 26);
          ctx.font = '600 20px system-ui, -apple-system, "Hiragino Sans", sans-serif';
          ctx.fillText(locale === "ja" ? "未選択" : "Empty slot", x + inner, y + cellH / 2 + 6);
          continue;
        }

        // Index + Object class pill
        ctx.fillStyle = palette.muted;
        ctx.font = `800 ${cols === 3 ? 20 : 24}px ui-monospace, "SF Mono", Menlo, monospace`;
        ctx.fillText(idxLabel, x + inner, y + inner + 22);

        const oc = article.objectClass ? article.objectClass.toUpperCase() : article.kind;
        if (oc) {
          const pillColor = CLASS_COLORS[article.objectClass] || palette.accent;
          ctx.font = `800 ${cols === 3 ? 15 : 17}px ui-monospace, "SF Mono", Menlo, monospace`;
          const pillW = Math.min(cellW * 0.62, ctx.measureText(oc).width + 20);
          const pillX = x + cellW - inner - pillW;
          const pillY = y + inner;
          ctx.fillStyle = palette.badgeBg;
          ctx.fillRect(pillX, pillY, pillW, 28);
          ctx.fillStyle = pillColor;
          ctx.fillRect(pillX, pillY, 5, 28);
          ctx.fillStyle = palette.ink;
          ctx.fillText(oc, pillX + 12, pillY + 20, pillW - 18);
        }

        // Item ID
        ctx.fillStyle = palette.accent;
        ctx.font = `900 ${cols === 3 ? 28 : 34}px ui-monospace, "SF Mono", Menlo, monospace`;
        const idY = y + inner + (cols === 3 ? 72 : 84);
        ctx.fillText(article.id.toUpperCase(), x + inner, idY, cellW - inner * 2);

        // Article Title
        ctx.fillStyle = palette.ink;
        const titleSize = cols === 3 ? 25 : 30;
        const lineHeight = cols === 3 ? 34 : 40;
        ctx.font = `700 ${titleSize}px system-ui, -apple-system, "Hiragino Sans", sans-serif`;
        const maxTitleLines = cols === 3 ? 3 : (rows === 2 ? 4 : 3);
        const lines = wrapText(ctx, article.title, cellW - inner * 2, maxTitleLines);
        lines.forEach((line, li) => {
          ctx.fillText(line, x + inner, idY + 42 + li * lineHeight);
        });

        // Bottom metadata row (score + first 2 tags)
        const metaY = y + cellH - inner;
        const scoreVal = Number(article.score || 0);
        const scoreStr = `Wiki ${scoreVal > 0 ? "+" : ""}${scoreVal}`;
        const tagSlice = (article.tags || []).slice(0, cols === 3 ? 2 : 3).map(t => `#${t}`).join(" ");
        ctx.fillStyle = palette.inkSoft;
        ctx.font = `700 ${cols === 3 ? 16 : 18}px ui-monospace, "SF Mono", Menlo, monospace`;
        ctx.fillText(scoreStr, x + inner, metaY);
        if (tagSlice) {
          ctx.fillStyle = palette.muted;
          ctx.font = `600 ${cols === 3 ? 15 : 17}px system-ui, -apple-system, "Hiragino Sans", sans-serif`;
          const scoreW = ctx.measureText(scoreStr).width + 14;
          ctx.fillText(tagSlice, x + inner + scoreW, metaY, cellW - inner * 2 - scoreW);
        }
      }

      // Branded footer bar
      ctx.fillStyle = palette.footerBg;
      ctx.fillRect(0, H - footerH, W, footerH);
      ctx.fillStyle = palette.accent;
      ctx.fillRect(0, H - footerH, W, 4);

      ctx.fillStyle = palette.footerText;
      ctx.font = '900 32px system-ui, -apple-system, "Helvetica Neue", sans-serif';
      ctx.fillText("SCP docs", pad, H - 46);

      ctx.font = '700 20px ui-monospace, "SF Mono", Menlo, monospace';
      ctx.fillStyle = palette.footerText;
      const rightBrand = "scpdocs.link  ·  @SCPdocs";
      const rightW = ctx.measureText(rightBrand).width;
      ctx.fillText(rightBrand, W - pad - rightW, H - 52);

      ctx.font = '500 14px ui-monospace, "SF Mono", Menlo, monospace';
      ctx.fillStyle = "rgba(244,240,230,0.68)";
      const credit = "Metadata from official SCP Wiki (CC BY-SA 3.0)";
      const creditW = ctx.measureText(credit).width;
      ctx.fillText(credit, W - pad - creditW, H - 22);
    }

    function updateShareLinks() {
      const postText = SCPDocsCardMakerCore.buildPostText({
        title: currentTitle(),
        selected,
        locale,
        pageURL: pageCanonical,
      });
      shareXLink.href = `https://twitter.com/intent/tweet?text=${encodeURIComponent(postText)}`;
      slotCountEl.textContent = UI.slotProgress(selected.length, targetCount);
    }

    function renderSelectedList() {
      if (selected.length === 0) {
        selectedList.innerHTML = `<p class="ft-muted" style="margin:0;">${UI.emptySlots}</p>`;
        return;
      }
      const nodes = selected.map((article, idx) => {
        const row = document.createElement("div");
        row.className = "maker-slot-row";
        row.innerHTML = `
          <span class="maker-slot-num">${String(idx + 1).padStart(2, "0")}</span>
          <div class="maker-slot-info">
            <strong>${article.id.toUpperCase()}</strong>
            <span>${article.title}</span>
          </div>
          <div class="maker-slot-actions">
            <button type="button" data-move="-1" aria-label="Move up" ${idx === 0 ? "disabled" : ""}>↑</button>
            <button type="button" data-move="1" aria-label="Move down" ${idx === selected.length - 1 ? "disabled" : ""}>↓</button>
            <button type="button" data-remove="1" aria-label="Remove">×</button>
          </div>
        `;
        row.querySelector('[data-move="-1"]').addEventListener("click", () => {
          selected = SCPDocsCardMakerCore.moveArticle(selected, idx, -1);
          syncAll();
        });
        row.querySelector('[data-move="1"]').addEventListener("click", () => {
          selected = SCPDocsCardMakerCore.moveArticle(selected, idx, 1);
          syncAll();
        });
        row.querySelector('[data-remove="1"]').addEventListener("click", () => {
          selected = SCPDocsCardMakerCore.removeArticle(selected, article.id);
          syncAll();
        });
        return row;
      });
      selectedList.replaceChildren(...nodes);
    }

    function renderSearchResults() {
      const matches = SCPDocsCardMakerCore.searchMatches(catalog, searchInput.value, 16);
      const selectedIds = new Set(selected.map(item => item.id));
      const nodes = matches.map(article => {
        const row = document.createElement("div");
        row.className = "maker-pick-row";
        const isAdded = selectedIds.has(article.id);
        const isFull = selected.length >= targetCount;

        const info = document.createElement("div");
        info.className = "maker-pick-info";
        const idEl = document.createElement("strong");
        idEl.textContent = article.id.toUpperCase();
        const titleEl = document.createElement("span");
        titleEl.textContent = article.title;
        info.append(idEl, titleEl);

        const btn = document.createElement("button");
        btn.type = "button";
        btn.className = isAdded ? "pill pill-primary" : "pill";
        btn.textContent = isAdded ? UI.added : (isFull ? UI.full : UI.add);
        btn.disabled = isAdded || isFull;
        btn.addEventListener("click", () => {
          selected = SCPDocsCardMakerCore.addArticle(selected, article, targetCount);
          syncAll();
        });

        row.append(info, btn);
        return row;
      });
      searchList.replaceChildren(...nodes);
    }

    function syncAll() {
      for (const btn of countButtons) {
        btn.setAttribute("aria-pressed", String(Number(btn.dataset.cardCount) === targetCount));
      }
      for (const btn of themeButtons) {
        btn.setAttribute("aria-pressed", String(btn.dataset.cardTheme === theme));
      }
      renderSelectedList();
      renderSearchResults();
      drawCard();
      updateShareLinks();
    }

    countButtons.forEach(btn => {
      btn.addEventListener("click", () => {
        targetCount = SCPDocsCardMakerCore.clampCount(btn.dataset.cardCount);
        if (selected.length > targetCount) selected = selected.slice(0, targetCount);
        if (!customTitleTouched) titleInput.value = UI.defaultTitle(targetCount);
        syncAll();
      });
    });

    themeButtons.forEach(btn => {
      btn.addEventListener("click", () => {
        theme = SCPDocsCardMakerCore.normalizeTheme(btn.dataset.cardTheme);
        syncAll();
      });
    });

    titleInput.addEventListener("input", () => {
      customTitleTouched = true;
      drawCard();
      updateShareLinks();
    });
    handleInput.addEventListener("input", () => drawCard());
    searchInput.addEventListener("input", () => renderSearchResults());

    randomFillBtn.addEventListener("click", () => {
      selected = SCPDocsCardMakerCore.randomFill(catalog, selected, targetCount);
      syncAll();
    });

    clearAllBtn.addEventListener("click", () => {
      selected = [];
      syncAll();
    });

    downloadBtn.addEventListener("click", () => {
      if (selected.length === 0) {
        statusEl.textContent = UI.emptyDownload;
        return;
      }
      const link = document.createElement("a");
      link.download = `scp-docs-top-${targetCount}.png`;
      link.href = canvas.toDataURL("image/png");
      link.click();
      statusEl.textContent = UI.downloaded;
    });

    copyPostBtn.addEventListener("click", async () => {
      const postText = SCPDocsCardMakerCore.buildPostText({
        title: currentTitle(),
        selected,
        locale,
        pageURL: pageCanonical,
      });
      try {
        await navigator.clipboard.writeText(postText);
        statusEl.textContent = UI.copied;
      } catch (_) {
        statusEl.textContent = postText;
      }
    });

    async function init() {
      titleInput.value = UI.defaultTitle(targetCount);
      statusEl.textContent = UI.loading;
      drawCard();
      try {
        const res = await fetch(catalogPath, { cache: "no-cache" });
        if (!res.ok) throw new Error(`HTTP ${res.status}`);
        const payload = await res.json();
        catalog = Array.isArray(payload.articles) ? payload.articles : [];
        if (catalog.length === 0) throw new Error("empty catalog");

        const params = new URLSearchParams(window.location.search);
        const rawIds = params.get("ids");
        if (rawIds) {
          const byId = new Map(catalog.map(a => [a.id.toLowerCase(), a]));
          const prefilled = rawIds
            .split(",")
            .map(s => byId.get(s.trim().toLowerCase()))
            .filter(Boolean);
          if (prefilled.length > 0) {
            if (prefilled.length <= 4) targetCount = 4;
            else if (prefilled.length <= 6) targetCount = 6;
            else targetCount = 9;
            titleInput.value = UI.defaultTitle(targetCount);
            selected = prefilled.slice(0, targetCount);
          }
        }
        statusEl.textContent = UI.ready(catalog.length);
        syncAll();
      } catch (_) {
        statusEl.textContent = UI.loadError;
      }
    }

    init();
  })();
}
