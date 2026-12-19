const SCPDocsRecommendCore = (() => {
  "use strict";

  function matchesLength(article, length) {
    const characters = Number(article.characters || 0);
    if (!length || length === "any") return true;
    if (length === "short") return characters > 0 && characters < 5_000;
    if (length === "medium") return characters >= 5_000 && characters < 15_000;
    if (length === "long") return characters >= 15_000;
    return true;
  }

  function matchesMood(article, mood) {
    if (!mood || mood === "any") return true;
    return Array.isArray(article.modes) && article.modes.includes(mood);
  }

  function matchesStyle(article, style) {
    if (!style || style === "any") return true;
    const score = Number(article.score || 0);
    if (style === "classic") {
      return (Array.isArray(article.modes) && article.modes.includes("popular")) || score >= 100;
    }
    if (style === "hidden") return Array.isArray(article.modes) && article.modes.includes("hidden");
    if (style === "recent") return Number(article.createdAt || 0) > 0;
    return true;
  }

  function seededPick(pool, count, rng = Math.random) {
    const copy = [...pool];
    for (let i = copy.length - 1; i > 0; i -= 1) {
      const j = Math.floor(rng() * (i + 1));
      [copy[i], copy[j]] = [copy[j], copy[i]];
    }
    return copy.slice(0, count);
  }

  function recommend(articles, answers, { count = 3, excludeIds = [], rng = Math.random } = {}) {
    const excluded = new Set(excludeIds);
    const stages = [
      { level: 0, filter: a => matchesMood(a, answers.mood) && matchesLength(a, answers.length) && matchesStyle(a, answers.style) },
      { level: 1, filter: a => matchesMood(a, answers.mood) && matchesLength(a, answers.length) },
      { level: 2, filter: a => matchesMood(a, answers.mood) },
      { level: 3, filter: () => true },
    ];

    for (const stage of stages) {
      let pool = articles.filter(stage.filter);
      if (pool.length === 0) continue;
      if (answers.style === "recent" && stage.level === 0) {
        pool = [...pool]
          .sort((a, b) => Number(b.createdAt || 0) - Number(a.createdAt || 0))
          .slice(0, Math.min(200, pool.length));
      } else if (answers.style === "classic" && stage.level === 0) {
        pool = [...pool]
          .sort((a, b) => Number(b.score || 0) - Number(a.score || 0))
          .slice(0, Math.min(400, pool.length));
      }
      const fresh = pool.filter(a => !excluded.has(a.id));
      const source = fresh.length >= count ? fresh : (fresh.length > 0 ? fresh : pool);
      const picks = seededPick(source, Math.min(count, source.length), rng);
      return {
        picks,
        totalPool: pool.length,
        relaxationLevel: stage.level,
        wrapped: fresh.length === 0 && excluded.size > 0,
      };
    }

    return { picks: [], totalPool: 0, relaxationLevel: 3, wrapped: false };
  }

  function articleAppURL(article, baseURL) {
    const route = new URL(article.openUrl, baseURL);
    return `scpdocs://open?${route.searchParams.toString()}`;
  }

  function buildShareText(picks, locale, pageURL, customShare) {
    const lines = picks.map((article, idx) => `${idx + 1}. ${article.id.toUpperCase()} — ${article.title}`);
    if (customShare && customShare.heading && customShare.cta) {
      return [
        customShare.heading,
        ...lines,
        "",
        `${customShare.cta} 👉 ${pageURL}`,
        "via @SCPdocs #SCP #SCPdocs",
      ].join("\n");
    }
    if (locale === "ja") {
      return [
        "SCP 3問おすすめ診断の結果：",
        ...lines,
        "",
        `診断はこちら 👉 ${pageURL}`,
        "via @SCPdocs #SCP #SCPdocs",
      ].join("\n");
    }
    return [
      "My 3-Question SCP Picks:",
      ...lines,
      "",
      `Try the picker 👉 ${pageURL}`,
      "via @SCPdocs #SCP #SCPdocs",
    ].join("\n");
  }

  return {
    articleAppURL,
    buildShareText,
    matchesLength,
    matchesMood,
    matchesStyle,
    recommend,
  };
})();

if (typeof document !== "undefined") {
  (() => {
    "use strict";

    const root = document.querySelector("#recommend-app");
    if (!root) return;

    const main = document.querySelector("main[data-recommend-locale]") || document.documentElement;
    const rawLocale = String(main.dataset?.recommendLocale || document.documentElement.lang || "en").toLowerCase();
    const NUM_LOCALES = {
      en: "en-US", ja: "ja-JP", fr: "fr-FR", ru: "ru-RU", ko: "ko-KR", es: "es-ES",
      pl: "pl-PL", cs: "cs-CZ", de: "de-DE", it: "it-IT", "pt-br": "pt-BR",
      th: "th-TH", vi: "vi-VN", "zh-hans": "zh-CN", "zh-hant": "zh-TW", tr: "tr-TR", id: "id-ID",
    };
    const locale = NUM_LOCALES[rawLocale] ? rawLocale : (rawLocale.startsWith("ja") ? "ja" : "en");
    const catalogPath = main.dataset?.recommendCatalog || `assets/discovery-${locale}.json`;
    const canonicalEl = document.querySelector('link[rel="canonical"]');
    const pageCanonical = (canonicalEl && canonicalEl.href)
      || (locale === "en" ? "https://scpdocs.link/recommend.html" : `https://scpdocs.link/recommend-${locale}.html`);
    const numLocale = NUM_LOCALES[locale] || "en-US";
    const i18nNode = document.querySelector("#recommend-i18n");
    let embeddedI18n = null;
    if (i18nNode) {
      try {
        embeddedI18n = JSON.parse(i18nNode.textContent || "null");
      } catch (_) {
        embeddedI18n = null;
      }
    }

    const QUESTIONS = (embeddedI18n && Array.isArray(embeddedI18n.questions) && embeddedI18n.questions.length === 3)
      ? embeddedI18n.questions
      : locale === "ja"
      ? [
        {
          key: "mood",
          eyebrow: "QUESTION 1 / 3",
          title: "今の気分・読みたいテイストは？",
          options: [
            { value: "eerie", label: "ゾクッと怖い・ホラー", sub: "ホラー、認識災害、不気味な異常存在" },
            { value: "strange", label: "不思議・SF・頭を使う", sub: "反ミーム、現実改変、時間・異次元" },
            { value: "world", label: "物語・世界観に浸る", sub: "Tale、Canon、要注意団体（GoI）" },
            { value: "any", label: "なんでもOK（おまかせ）", sub: "ジャンルを絞らず広く提案" },
          ],
        },
        {
          key: "length",
          eyebrow: "QUESTION 2 / 3",
          title: "いま読める長さは？",
          options: [
            { value: "short", label: "サクッと短め", sub: "5,000文字未満・数分で読了" },
            { value: "medium", label: "ほどよい長さ", sub: "5,000〜15,000文字・読み応えあり" },
            { value: "long", label: "じっくり長編", sub: "15,000文字以上・腰を据えて読む" },
            { value: "any", label: "長さは問わない", sub: "短編から長編まですべて対象" },
          ],
        },
        {
          key: "style",
          eyebrow: "QUESTION 3 / 3",
          title: "定番と穴場、どっちがいい？",
          options: [
            { value: "classic", label: "まずは定番・高評価", sub: "Wiki評価 +100 以上の人気記事" },
            { value: "hidden", label: "隠れた名作・穴場", sub: "評価 +15〜+80 の知る人ぞ知る記事" },
            { value: "recent", label: "最近の新着から", sub: "比較的新しく投稿された記事" },
            { value: "any", label: "おまかせ", sub: "評価帯を絞らずランダムに選出" },
          ],
        },
      ]
      : [
        {
          key: "mood",
          eyebrow: "QUESTION 1 / 3",
          title: "What mood are you in?",
          options: [
            { value: "eerie", label: "Chilling Horror", sub: "Horror, cognitohazards, and unsettling anomalies" },
            { value: "strange", label: "Mind-Bending & Sci-Fi", sub: "Antimemetics, reality-bending, time & dimensions" },
            { value: "world", label: "Stories & Lore", sub: "Tales, Canons, and Groups of Interest" },
            { value: "any", label: "Surprise Me", sub: "Open to any genre or theme" },
          ],
        },
        {
          key: "length",
          eyebrow: "QUESTION 2 / 3",
          title: "How much time do you have?",
          options: [
            { value: "short", label: "Quick Read", sub: "Under 5,000 chars · a few minutes" },
            { value: "medium", label: "Medium Read", sub: "5,000–15,000 chars · balanced depth" },
            { value: "long", label: "Deep Dive", sub: "15,000+ chars · immersive long reads" },
            { value: "any", label: "Any Length", sub: "From flash reads to epics" },
          ],
        },
        {
          key: "style",
          eyebrow: "QUESTION 3 / 3",
          title: "Classics or hidden gems?",
          options: [
            { value: "classic", label: "Classics & Top Rated", sub: "Wiki score +100 and above" },
            { value: "hidden", label: "Hidden Gems", sub: "Under-the-radar picks (+15 to +80)" },
            { value: "recent", label: "Recent Additions", sub: "Newer entries in the catalog" },
            { value: "any", label: "Anything Goes", sub: "Draw across the entire score range" },
          ],
        },
      ];

    const defaultUI = locale === "ja"
      ? {
        loading: "カタログを読み込んでいます…",
        loadError: "カタログを読み込めませんでした。再読み込みしてお試しください。",
        back: "← 前の質問へ",
        resultEyebrow: "DIAGNOSIS RESULT · 3 PICKS",
        resultTitle: "いまのあなたにおすすめの3本",
        poolTemplate: "候補 {n} 本から選出",
        relaxedNote: "条件に完全一致する記事が少なかったため、近い条件まで少し広げて選出しました。",
        charsTemplate: "{n}文字",
        openApp: "SCP Docsで開く",
        openOfficial: "公式Wikiで読む ↗",
        redraw: "別の3本を引き直す",
        redrawSub: "同じ条件で再抽選",
        restart: "もう一度診断する",
        shareX: "結果をXでシェア ↗",
      }
      : {
        loading: "Loading SCP catalog…",
        loadError: "Could not load the catalog. Please reload and try again.",
        back: "← Previous question",
        resultEyebrow: "DIAGNOSIS RESULT · 3 PICKS",
        resultTitle: "3 SCP Articles Picked for You",
        poolTemplate: "Drawn from {n} matching articles",
        relaxedNote: "Few articles matched every constraint strictly, so we widened the pool slightly to find great fits.",
        charsTemplate: "{n} chars",
        openApp: "Open in SCP Docs",
        openOfficial: "Read on Official Wiki ↗",
        redraw: "Draw 3 more",
        redrawSub: "Same answers",
        restart: "Start over",
        shareX: "Share picks on X ↗",
      };
    const mergedUI = { ...defaultUI, ...(embeddedI18n && embeddedI18n.ui ? embeddedI18n.ui : {}) };
    const UI = {
      ...mergedUI,
      poolInfo: n => String(mergedUI.poolTemplate || defaultUI.poolTemplate).replace("{n}", Number(n).toLocaleString(numLocale)),
      chars: n => String(mergedUI.charsTemplate || defaultUI.charsTemplate).replace("{n}", Number(n).toLocaleString(numLocale)),
    };
    const customShare = embeddedI18n && embeddedI18n.share ? embeddedI18n.share : null;

    let catalog = [];
    let step = 0;
    let answers = { mood: "any", length: "any", style: "any" };
    let shownIds = [];
    let currentResult = null;

    function isAppleMobile() {
      return /iPad|iPhone|iPod/.test(navigator.userAgent)
        || (navigator.platform === "MacIntel" && navigator.maxTouchPoints > 1);
    }

    function renderStep() {
      const q = QUESTIONS[step];
      const progressDots = QUESTIONS.map((_, idx) => {
        const cls = idx < step ? "is-done" : idx === step ? "is-active" : "";
        return `<span class="quiz-dot ${cls}" aria-hidden="true"></span>`;
      }).join("");

      const buttons = q.options.map(opt => `
        <button type="button" class="quiz-option" data-value="${opt.value}">
          <strong>${opt.label}</strong>
          <span>${opt.sub}</span>
        </button>
      `).join("");

      root.innerHTML = `
        <div class="quiz-shell">
          <div class="quiz-top">
            <p class="section-label" style="margin:0;">${q.eyebrow}</p>
            <div class="quiz-progress">${progressDots}</div>
          </div>
          <h3 class="quiz-question">${q.title}</h3>
          <div class="quiz-options">${buttons}</div>
          ${step > 0 ? `<div class="quiz-nav"><button type="button" class="pill" id="quiz-back">${UI.back}</button></div>` : ""}
        </div>
      `;

      root.querySelectorAll(".quiz-option").forEach(btn => {
        btn.addEventListener("click", () => {
          answers[q.key] = btn.dataset.value;
          if (step < QUESTIONS.length - 1) {
            step += 1;
            renderStep();
          } else {
            shownIds = [];
            drawAndRender();
          }
        });
      });

      const backBtn = root.querySelector("#quiz-back");
      if (backBtn) {
        backBtn.addEventListener("click", () => {
          step = Math.max(0, step - 1);
          renderStep();
        });
      }
    }

    function drawAndRender() {
      currentResult = SCPDocsRecommendCore.recommend(catalog, answers, {
        count: 3,
        excludeIds: shownIds,
      });
      if (currentResult.wrapped) {
        shownIds = currentResult.picks.map(a => a.id);
      } else {
        shownIds = [...shownIds, ...currentResult.picks.map(a => a.id)];
      }
      renderResult();
    }

    function renderResult() {
      const { picks, totalPool, relaxationLevel } = currentResult;
      const shareText = SCPDocsRecommendCore.buildShareText(picks, locale, pageCanonical, customShare);
      const xIntent = `https://twitter.com/intent/tweet?text=${encodeURIComponent(shareText)}`;

      const shell = document.createElement("div");
      shell.className = "quiz-shell";

      const header = document.createElement("div");
      header.className = "quiz-result-head";
      header.innerHTML = `
        <div>
          <p class="section-label" style="margin:0 0 6px;">${UI.resultEyebrow}</p>
          <h3 class="quiz-question" style="margin:0;">${UI.resultTitle}</h3>
          <p class="ft-muted" style="margin:6px 0 0;">${UI.poolInfo(totalPool)}</p>
        </div>
      `;
      shell.append(header);

      if (relaxationLevel > 0) {
        const note = document.createElement("p");
        note.className = "quiz-relax-note";
        note.textContent = UI.relaxedNote;
        shell.append(note);
      }

      const grid = document.createElement("div");
      grid.className = "quiz-results-grid";
      for (const article of picks) {
        const card = document.createElement("article");
        card.className = "search-result-card";

        const heading = document.createElement("div");
        heading.className = "search-result-heading";
        const idEl = document.createElement("p");
        idEl.className = "discovery-file";
        idEl.textContent = article.id.toUpperCase();
        const metaParts = [article.kind];
        if (article.objectClass) metaParts.push(article.objectClass);
        if (article.characters) metaParts.push(UI.chars(Number(article.characters)));
        metaParts.push(`Wiki ${Number(article.score || 0) > 0 ? "+" : ""}${Number(article.score || 0).toLocaleString(numLocale)}`);
        const metaEl = document.createElement("p");
        metaEl.className = "discovery-meta";
        metaEl.textContent = metaParts.join(" · ");
        heading.append(idEl, metaEl);

        const titleEl = document.createElement("h4");
        titleEl.className = "quiz-card-title";
        const link = document.createElement("a");
        link.textContent = article.title;
        link.href = isAppleMobile() ? SCPDocsRecommendCore.articleAppURL(article, window.location.href) : article.url;
        if (!isAppleMobile()) {
          link.target = "_blank";
          link.rel = "noopener noreferrer";
        }
        titleEl.append(link);

        const tagsEl = document.createElement("div");
        tagsEl.className = "discovery-tags";
        for (const tag of (article.tags || []).slice(0, 5)) {
          const span = document.createElement("span");
          span.textContent = tag;
          tagsEl.append(span);
        }

        const actions = document.createElement("div");
        actions.className = "discovery-actions";
        if (isAppleMobile()) {
          const appBtn = document.createElement("a");
          appBtn.className = "pill pill-primary";
          appBtn.href = SCPDocsRecommendCore.articleAppURL(article, window.location.href);
          appBtn.textContent = UI.openApp;
          actions.append(appBtn);
        }
        const wikiBtn = document.createElement("a");
        wikiBtn.className = "pill";
        wikiBtn.href = article.url;
        wikiBtn.target = "_blank";
        wikiBtn.rel = "noopener noreferrer";
        wikiBtn.textContent = UI.openOfficial;
        actions.append(wikiBtn);

        card.append(heading, titleEl, tagsEl, actions);
        if (typeof SCPDocsExplainerLinks !== "undefined") {
          SCPDocsExplainerLinks.attachExplainers(card, article, locale);
        }
        grid.append(card);
      }
      shell.append(grid);

      const footerActions = document.createElement("div");
      footerActions.className = "quiz-result-actions";

      const redrawBtn = document.createElement("button");
      redrawBtn.type = "button";
      redrawBtn.className = "btn-primary";
      redrawBtn.innerHTML = `<span class="btn-main">${UI.redraw}</span><span class="btn-sub">${UI.redrawSub || "Same answers"}</span>`;
      redrawBtn.addEventListener("click", () => drawAndRender());

      const shareLink = document.createElement("a");
      shareLink.className = "btn-ghost";
      shareLink.href = xIntent;
      shareLink.target = "_blank";
      shareLink.rel = "noopener noreferrer";
      shareLink.innerHTML = `<span class="btn-main">${UI.shareX}</span><span class="btn-sub">@SCPdocs · #SCP</span>`;

      const restartBtn = document.createElement("button");
      restartBtn.type = "button";
      restartBtn.className = "pill";
      restartBtn.textContent = UI.restart;
      restartBtn.addEventListener("click", () => {
        step = 0;
        shownIds = [];
        renderStep();
      });

      footerActions.append(redrawBtn, shareLink, restartBtn);
      shell.append(footerActions);

      root.replaceChildren(shell);
    }

    async function init() {
      root.innerHTML = `<p class="ft-muted" role="status">${UI.loading}</p>`;
      try {
        const res = await fetch(catalogPath, { cache: "no-cache" });
        if (!res.ok) throw new Error(`HTTP ${res.status}`);
        const payload = await res.json();
        catalog = Array.isArray(payload.articles) ? payload.articles : [];
        if (catalog.length === 0) throw new Error("empty catalog");
        renderStep();
      } catch (_) {
        root.innerHTML = `<p class="card" role="alert">${UI.loadError}</p>`;
      }
    }

    init();
  })();
}
