const SCPDocsRecommendCore = (() => {
  "use strict";

  const CJK_LOCALES = new Set(["ja", "ko", "zh-hans", "zh-hant"]);

  const ELEMENT_AXIS = {
    "fear.none": "fearLevel",
    "fear.slight": "fearLevel",
    "fear.scary": "fearLevel",
    "fear.psychological": "fearKind",
    "fear.body": "fearKind",
    "aftertaste.warm": "aftertaste",
    "aftertaste.refreshing": "aftertaste",
    "aftertaste.bittersweet": "aftertaste",
    "aftertaste.thought": "aftertaste",
    "aftertaste.hopeless": "aftertaste",
    "aftertaste.twist": "twist",
    "mood.heartwarming": "mood",
    "mood.humorous": "mood",
    "mood.melancholic": "mood",
    "mood.whimsical": "mood",
    "mood.absurd": "mood",
    "mood.dark": "mood",
    "theme.time": "theme",
    "theme.space": "theme",
    "theme.memory": "theme",
    "theme.reality": "theme",
    "theme.cosmos": "theme",
    "theme.machine": "theme",
    "theme.animals": "theme",
    "theme.family": "theme",
    "theme.food": "theme",
    "theme.legend": "theme",
    "theme.myth": "theme",
    "format.exploration": "format",
    "format.interview": "format",
    "format.experiment": "format",
    "format.unusual": "format",
    "reading.easy": "difficulty",
    "reading.short": "length",
    "reading.medium": "length",
    "reading.long": "length",
    "standing.classic": "standing",
    "standing.hidden": "standing",
  };

  function articleAppURL(article, baseURL) {
    const route = new URL(article.openUrl, baseURL);
    return `scpdocs://open?${route.searchParams.toString()}`;
  }

  function estimateReadingTime(characters, locale) {
    const chars = Number(characters || 0);
    if (!Number.isFinite(chars) || chars <= 0) return "";
    const loc = String(locale || "en").toLowerCase();
    const cpm = CJK_LOCALES.has(loc) ? 550 : 1100;
    if (chars < cpm) return loc === "ja" ? "1分未満" : "< 1 min";
    const mins = Math.max(1, Math.round(chars / cpm));
    return loc === "ja" ? `約${mins}分` : `~${mins} min`;
  }

  function findSeeds(query, seeds, articlesMap, limit = 12) {
    const raw = String(query || "").trim().toLowerCase().replace(/[‐‑‒–—―ー−]/g, "-");
    if (!raw) return [];
    const stripped = raw.startsWith("scp") ? raw.slice(3).replace(/^[-\s]+/, "") : raw;
    const padded = /^\d{1,3}$/.test(stripped) ? stripped.padStart(3, "0") : stripped;
    const scored = [];
    for (const seed of seeds) {
      const art = articlesMap[seed.id];
      if (!art) continue;
      const slug = seed.id.startsWith("scp-") ? seed.id.slice(4) : seed.id;
      let rank = 0;
      if (stripped && slug === padded) rank = 4;
      else if (stripped && (slug.startsWith(padded) || slug.endsWith(`-${padded}`))) rank = 3;
      else if (seed.id.includes(raw)) rank = 2;
      else if (String(art.title || "").toLowerCase().includes(raw)) rank = 1;
      if (rank > 0) scored.push({ seed, art, rank });
    }
    scored.sort((a, b) => (b.rank - a.rank) || ((b.art.score || 0) - (a.art.score || 0)));
    return scored.slice(0, limit).map(x => x.art);
  }

  function shuffle(list, rng = Math.random) {
    const copy = [...list];
    for (let i = copy.length - 1; i > 0; i -= 1) {
      const j = Math.floor(rng() * (i + 1));
      [copy[i], copy[j]] = [copy[j], copy[i]];
    }
    return copy;
  }

  /**
   * Search pre-aggregated taste index using TasteSearchEngine semantics:
   * - Same axis = OR, different axes = AND
   * - Selected seeds boost their precomputed nearness picks & attach leansTo reason
   * - Relaxes gracefully if strict multi-axis intersection is empty
   */
  function searchTaste(data, conditions, { count = 5, excludeIds = [], rng = Math.random } = {}) {
    const seedsMap = new Map((data.seeds || []).map(s => [s.id, s.near || []]));
    const elementsMap = data.elements || {};
    const articles = data.articles || {};

    const seedIds = (conditions.seeds || []).filter(id => seedsMap.has(id));
    const seedSet = new Set(seedIds);
    const selectedElements = (conditions.elements || []).filter(e => Array.isArray(elementsMap[e]));
    const excluded = new Set([...excludeIds, ...seedIds]);

    // Group selected elements by axis (OR within axis, AND across axes)
    const byAxis = new Map();
    for (const elem of selectedElements) {
      const axis = ELEMENT_AXIS[elem] || elem;
      if (!byAxis.has(axis)) byAxis.set(axis, new Set());
      for (const aid of elementsMap[elem]) byAxis.get(axis).add(aid);
    }
    const axisSets = [...byAxis.values()];

    // Collect seed nearness map: articleId -> { bonus, leansTo, nearRank }
    const seedNearInfo = new Map();
    for (const sid of seedIds) {
      const nears = seedsMap.get(sid) || [];
      nears.forEach((aid, idx) => {
        if (seedSet.has(aid)) return;
        const pts = (nears.length - idx) / nears.length;
        const prev = seedNearInfo.get(aid);
        if (!prev) {
          seedNearInfo.set(aid, { bonus: pts, leansTo: sid, hits: 1 });
        } else {
          prev.bonus += pts * 0.85;
          prev.hits += 1;
        }
      });
    }

    function candidatePool(minAxesMatched) {
      const out = [];
      const universe = new Set();
      if (axisSets.length === 0) {
        for (const aid of seedNearInfo.keys()) universe.add(aid);
      } else {
        for (const s of axisSets) for (const aid of s) universe.add(aid);
        for (const aid of seedNearInfo.keys()) universe.add(aid);
      }

      for (const aid of universe) {
        if (seedSet.has(aid) || !articles[aid]) continue;
        let matchedAxes = 0;
        for (const s of axisSets) {
          if (s.has(aid)) matchedAxes += 1;
        }
        if (axisSets.length > 0 && matchedAxes < minAxesMatched) continue;
        const near = seedNearInfo.get(aid);
        const art = articles[aid];
        const scoreNorm = Math.min(1, Math.max(0, Number(art.score || 0)) / 500);
        const matchedElems = selectedElements.filter(e => (elementsMap[e] || []).includes(aid));
        const totalScore =
          (near ? near.bonus * 3.0 + near.hits * 0.8 : 0)
          + matchedAxes * 1.4
          + scoreNorm * 0.55
          + rng() * 0.35;
        out.push({
          article: art,
          leansTo: near ? articles[near.leansTo] || null : null,
          matchedElements: matchedElems,
          score: totalScore,
        });
      }
      out.sort((a, b) => (b.score - a.score) || ((b.article.score || 0) - (a.article.score || 0)));
      return out;
    }

    let pool = [];
    let relaxed = false;
    if (axisSets.length === 0 && seedIds.length === 0) {
      return { picks: [], totalPool: 0, relaxed: false, wrapped: false };
    }

    if (axisSets.length === 0) {
      pool = candidatePool(0);
    } else {
      for (let req = axisSets.length; req >= 1; req -= 1) {
        pool = candidatePool(req);
        if (pool.length > 0) {
          relaxed = req < axisSets.length;
          break;
        }
      }
    }

    const totalPool = pool.length;
    const fresh = pool.filter(item => !excluded.has(item.article.id));
    const wrapped = fresh.length === 0 && excludeIds.length > 0 && pool.length > 0;
    const source = fresh.length > 0 ? fresh : pool;

    // Pick top window with slight variety so redraws feel genuinely fresh
    const windowSize = Math.min(source.length, Math.max(count * 3, 15));
    const topSlice = source.slice(0, windowSize);
    const picks = seedIds.length > 0 && axisSets.length === 0 && excludeIds.length === 0
      ? topSlice.slice(0, count)
      : shuffle(topSlice, rng).slice(0, Math.min(count, topSlice.length));

    return { picks, totalPool, relaxed, wrapped };
  }

  function buildShareText(picks, locale, pageURL, customShare) {
    const lines = picks.slice(0, 3).map((item, idx) => {
      const a = item.article || item;
      return `${idx + 1}. ${a.id.toUpperCase()} — ${a.title}`;
    });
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
        "好みから選んだおすすめSCP：",
        ...lines,
        "",
        `記事の中身・好きな作品から探す 👉 ${pageURL}`,
        "via @SCPdocs #SCP #SCPdocs",
      ].join("\n");
    }
    return [
      "SCP Picks Matched by Taste:",
      ...lines,
      "",
      `Find SCPs by liked files & content 👉 ${pageURL}`,
      "via @SCPdocs #SCP #SCPdocs",
    ].join("\n");
  }

  return {
    ELEMENT_AXIS,
    articleAppURL,
    buildShareText,
    estimateReadingTime,
    findSeeds,
    searchTaste,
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
    const tastePath = main.dataset?.tasteCatalog || `assets/taste-${locale}.json`;
    const canonicalEl = document.querySelector('link[rel="canonical"]');
    const pageCanonical = (canonicalEl && canonicalEl.href)
      || (locale === "en" ? "https://scpdocs.link/recommend.html" : `https://scpdocs.link/recommend-${locale}.html`);
    const numLocale = NUM_LOCALES[locale] || "en-US";
    const APP_STORE_URL = "https://apps.apple.com/app/scp-docs/id6765882660";

    const i18nNode = document.querySelector("#recommend-i18n");
    let embeddedI18n = null;
    if (i18nNode) {
      try {
        embeddedI18n = JSON.parse(i18nNode.textContent || "null");
      } catch (_) {
        embeddedI18n = null;
      }
    }

    const DEFAULT_GROUPS_JA = [
      {
        id: "fear", label: "怖さ", open: true,
        items: [
          ["fear.none", "怖くない"], ["fear.slight", "少し怖い"], ["fear.scary", "怖い"],
          ["fear.psychological", "心理的恐怖"], ["fear.body", "人体・ホラー寄り"],
        ],
      },
      {
        id: "aftertaste", label: "読後感・仕掛け", open: true,
        items: [
          ["aftertaste.warm", "温かい"], ["aftertaste.refreshing", "すっきり"],
          ["aftertaste.bittersweet", "切ない・ほろ苦い"], ["aftertaste.thought", "考えさせられる"],
          ["aftertaste.hopeless", "後味が重い"], ["aftertaste.twist", "どんでん返しあり"],
        ],
      },
      {
        id: "mood", label: "雰囲気", open: false,
        items: [
          ["mood.heartwarming", "心温まる"], ["mood.humorous", "ユーモア"],
          ["mood.melancholic", "静か・切ない"], ["mood.whimsical", "不思議・幻想"],
          ["mood.absurd", "不条理"], ["mood.dark", "ダーク"],
        ],
      },
      {
        id: "theme", label: "テーマ", open: false,
        items: [
          ["theme.time", "時間"], ["theme.space", "空間・異次元"], ["theme.memory", "記憶・反ミーム"],
          ["theme.reality", "現実改変"], ["theme.cosmos", "宇宙"], ["theme.machine", "機械・AI"],
          ["theme.animals", "生きもの・動物"], ["theme.family", "家族・人間関係"],
          ["theme.food", "食べもの"], ["theme.legend", "怪談・都市伝説"], ["theme.myth", "歴史・神話"],
        ],
      },
      {
        id: "format", label: "形式", open: false,
        items: [
          ["format.exploration", "探索記録"], ["format.interview", "インタビュー"],
          ["format.experiment", "実験記録"], ["format.unusual", "仕掛け・特殊形式"],
        ],
      },
      {
        id: "reading", label: "長さ・読みやすさ", open: false,
        items: [
          ["reading.easy", "読みやすい"], ["reading.short", "短め（〜5分）"],
          ["reading.medium", "ほどよい（5〜15分）"], ["reading.long", "長編（15分〜）"],
        ],
      },
      {
        id: "standing", label: "定番・穴場", open: false,
        items: [
          ["standing.classic", "定番・高評価"], ["standing.hidden", "穴場・知る人ぞ知る"],
        ],
      },
    ];

    const DEFAULT_GROUPS_EN = [
      {
        id: "fear", label: "Scare level", open: true,
        items: [
          ["fear.none", "Not scary"], ["fear.slight", "Mild unease"], ["fear.scary", "Scary"],
          ["fear.psychological", "Psychological horror"], ["fear.body", "Body / visceral"],
        ],
      },
      {
        id: "aftertaste", label: "Aftertaste & twist", open: true,
        items: [
          ["aftertaste.warm", "Warm"], ["aftertaste.refreshing", "Clean & uplifting"],
          ["aftertaste.bittersweet", "Bittersweet"], ["aftertaste.thought", "Thought-provoking"],
          ["aftertaste.hopeless", "Bleak / heavy"], ["aftertaste.twist", "Has a twist"],
        ],
      },
      {
        id: "mood", label: "Tone & mood", open: false,
        items: [
          ["mood.heartwarming", "Heartwarming"], ["mood.humorous", "Humorous"],
          ["mood.melancholic", "Melancholic"], ["mood.whimsical", "Whimsical"],
          ["mood.absurd", "Absurd"], ["mood.dark", "Dark"],
        ],
      },
      {
        id: "theme", label: "Themes", open: false,
        items: [
          ["theme.time", "Time"], ["theme.space", "Space & dimensions"], ["theme.memory", "Memory & antimemetics"],
          ["theme.reality", "Reality bending"], ["theme.cosmos", "Cosmos"], ["theme.machine", "Tech & AI"],
          ["theme.animals", "Animals & creatures"], ["theme.family", "Family & bonds"],
          ["theme.food", "Food & drink"], ["theme.legend", "Folklore & urban legend"], ["theme.myth", "History & myth"],
        ],
      },
      {
        id: "format", label: "Format", open: false,
        items: [
          ["format.exploration", "Exploration log"], ["format.interview", "Interview log"],
          ["format.experiment", "Experiment log"], ["format.unusual", "Format / meta"],
        ],
      },
      {
        id: "reading", label: "Length & readability", open: false,
        items: [
          ["reading.easy", "Easy to read"], ["reading.short", "Short (< 5 min)"],
          ["reading.medium", "Medium (5–15 min)"], ["reading.long", "Long epic (15+ min)"],
        ],
      },
      {
        id: "standing", label: "Recognition", open: false,
        items: [
          ["standing.classic", "Classics / top rated"], ["standing.hidden", "Hidden gems"],
        ],
      },
    ];

    const GROUPS = (embeddedI18n && Array.isArray(embeddedI18n.groups) && embeddedI18n.groups.length > 0)
      ? embeddedI18n.groups
      : (locale === "ja" ? DEFAULT_GROUPS_JA : DEFAULT_GROUPS_EN);

    const ELEM_LABELS = new Map();
    for (const g of GROUPS) {
      for (const [id, label] of g.items) ELEM_LABELS.set(id, label);
    }

    const defaultUI = locale === "ja"
      ? {
        loading: "記事データを読み込んでいます…",
        loadError: "データを読み込めませんでした。再読み込みしてお試しください。",
        seedHeading: "好きなSCPから探す（任意・最大2本）",
        seedSub: "定番180本から選ぶと、記事の中身や雰囲気が近い作品を探します。",
        seedPlaceholder: "番号やタイトルで絞り込む（例：173、040-jp、3001）",
        seedPresetsLabel: "人気の定番から選ぶ",
        elemHeading: "記事の中身から選ぶ（複数選択OK・任意）",
        elemSub: "怖さ・読後感・雰囲気・テーマ・形式などを自由に組み合わせられます。",
        searchBtn: "好みに合うSCPを探す",
        clearBtn: "条件をクリア",
        needClue: "好きなSCPを1本選ぶか、記事の中身のチップを1つ以上選んでください。",
        resultEyebrow: "TASTE PICKS · 厳選5本",
        resultTitle: "あなたの好みに近いSCP",
        poolTemplate: "条件に合う候補 {n} 本から厳選",
        relaxedNote: "すべての条件に同時一致する候補が少なかったため、近い条件まで少し広げて選出しました。",
        nearReasonTemplate: "{seed} に雰囲気が近い",
        charsTemplate: "{n}文字",
        openApp: "SCP Docsで開く",
        openOfficial: "公式Wikiで読む ↗",
        redraw: "別の5本を引き直す",
        redrawSub: "同じ条件で再選出",
        shareX: "結果をXでシェア ↗",
        appUpsellKicker: "FULL EXPERIENCE IN THE APP",
        appUpsellTitle: "24,000本以上すべてから探すなら iOS アプリで",
        appUpsellDesc: "Webお試し版は人気の定番シード180本と主要要素に対応しています。SCP Docs（iOS）では、世界中の公式サイトの24,000本以上のSCP報告書すべてから、好きな記事1〜3本の自由選択・読書履歴からの自動おすすめ・未読フィルタまで使えます。",
        appUpsellBtn: "App Store で無料入手 ↗",
      }
      : {
        loading: "Loading article taste index…",
        loadError: "Could not load the taste index. Please reload and try again.",
        seedHeading: "Start from SCPs you like (optional, up to 2)",
        seedSub: "Pick from 180 popular reports to find entries with a closely matching feel.",
        seedPlaceholder: "Filter by number or title (e.g. 173, 3001, 093)",
        seedPresetsLabel: "Quick popular picks",
        elemHeading: "Pick by article content (optional, combine freely)",
        elemSub: "Mix scare level, aftertaste, twists, mood, themes, format, and reading length.",
        searchBtn: "Find matching SCPs",
        clearBtn: "Clear selection",
        needClue: "Choose at least one liked SCP or content chip above to find matches.",
        resultEyebrow: "TASTE PICKS · TOP 5",
        resultTitle: "SCPs Matched to Your Taste",
        poolTemplate: "Selected from {n} matching reports",
        relaxedNote: "Few articles matched every chip strictly, so we widened slightly to keep results strong.",
        nearReasonTemplate: "Similar feel to {seed}",
        charsTemplate: "{n} chars",
        openApp: "Open in SCP Docs",
        openOfficial: "Read on Official Wiki ↗",
        redraw: "Draw 5 more",
        redrawSub: "Same preferences",
        shareX: "Share picks on X ↗",
        appUpsellKicker: "FULL EXPERIENCE IN THE APP",
        appUpsellTitle: "Explore all 24,000+ reports in the iOS app",
        appUpsellDesc: "This web preview uses 180 popular seeds and core content chips. In SCP Docs for iPhone & iPad, match against all 24,000+ SCP reports worldwide from any 1–3 articles you love, automatic reading-history recommendations, and unread filters.",
        appUpsellBtn: "Get SCP Docs on App Store ↗",
      };

    const mergedUI = { ...defaultUI, ...(embeddedI18n && embeddedI18n.ui ? embeddedI18n.ui : {}) };
    const UI = {
      ...mergedUI,
      poolInfo: n => String(mergedUI.poolTemplate || defaultUI.poolTemplate).replace("{n}", Number(n).toLocaleString(numLocale)),
      nearReason: seed => String(mergedUI.nearReasonTemplate || defaultUI.nearReasonTemplate).replace("{seed}", seed),
      chars: n => String(mergedUI.charsTemplate || defaultUI.charsTemplate).replace("{n}", Number(n).toLocaleString(numLocale)),
    };
    const customShare = embeddedI18n && embeddedI18n.share ? embeddedI18n.share : null;

    let tasteData = null;
    const selectedSeeds = [];
    const selectedElements = new Set();
    const expandedGroups = new Set(GROUPS.filter(g => g.open).map(g => g.id));
    let shownIds = [];
    let lastResult = null;
    let seedQuery = "";

    function isAppleMobile() {
      return /iPad|iPhone|iPod/.test(navigator.userAgent)
        || (navigator.platform === "MacIntel" && navigator.maxTouchPoints > 1);
    }

    function toggleSeed(id) {
      const idx = selectedSeeds.indexOf(id);
      if (idx >= 0) {
        selectedSeeds.splice(idx, 1);
      } else if (selectedSeeds.length < 2) {
        selectedSeeds.push(id);
      } else {
        selectedSeeds.shift();
        selectedSeeds.push(id);
      }
      seedQuery = "";
      shownIds = [];
      render();
    }

    function toggleElement(elemId) {
      if (selectedElements.has(elemId)) selectedElements.delete(elemId);
      else selectedElements.add(elemId);
      shownIds = [];
      render();
    }

    function runSearch({ scrollToResults = false } = {}) {
      if (!tasteData) return;
      if (selectedSeeds.length === 0 && selectedElements.size === 0) {
        lastResult = null;
        render();
        return;
      }
      lastResult = SCPDocsRecommendCore.searchTaste(
        tasteData,
        { seeds: [...selectedSeeds], elements: [...selectedElements] },
        { count: 5, excludeIds: shownIds },
      );
      if (lastResult.wrapped) {
        shownIds = lastResult.picks.map(p => p.article.id);
      } else {
        shownIds = [...shownIds, ...lastResult.picks.map(p => p.article.id)];
      }
      render();
      if (scrollToResults) {
        const resEl = root.querySelector("#taste-results");
        if (resEl && typeof resEl.scrollIntoView === "function") {
          resEl.scrollIntoView({ behavior: "smooth", block: "start" });
        }
      }
    }

    function buildResultsSection() {
      if (!lastResult) return null;
      const section = document.createElement("div");
      section.id = "taste-results";
      section.className = "taste-results";

      const { picks, totalPool, relaxed } = lastResult;
      const shareText = SCPDocsRecommendCore.buildShareText(picks, locale, pageCanonical, customShare);
      const xIntent = `https://twitter.com/intent/tweet?text=${encodeURIComponent(shareText)}`;

      const head = document.createElement("div");
      head.className = "quiz-result-head";
      head.innerHTML = `
        <div>
          <h3 class="quiz-question" style="margin:0;">${UI.resultTitle}</h3>
          <p class="ft-muted" style="margin:4px 0 0;">${UI.poolInfo(totalPool)}</p>
        </div>
      `;
      section.append(head);

      if (relaxed) {
        const note = document.createElement("p");
        note.className = "quiz-relax-note";
        note.textContent = UI.relaxedNote;
        section.append(note);
      }

      const grid = document.createElement("div");
      grid.className = "art-rows";
      const NO_IMG_SVG = '<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="3" y="5" width="18" height="14" rx="2"/><circle cx="8.5" cy="10" r="1.5"/><path d="M21 16l-5-5-4 4-2-2-5 5"/></svg><span>NO IMAGE</span>';

      for (const pick of picks) {
        const article = pick.article;
        const card = document.createElement("div");
        card.className = "art-row";

        const head = document.createElement("div");
        head.className = "art-row-head";

        const link = document.createElement("a");
        link.className = "art-row-link";
        link.href = article.url;
        link.target = "_blank";
        link.rel = "noopener noreferrer";

        const topRow = document.createElement("div");
        topRow.className = "art-row-top";
        const codeEl = document.createElement("span");
        codeEl.className = "art-row-code";
        codeEl.textContent = article.id.toUpperCase();
        topRow.append(codeEl);

        const chars = Number(article.characters || 0);
        const lenLbl = locale === "ja" && chars > 0
          ? (chars < 5000 ? "短編" : (chars < 15000 ? "中編" : "長編"))
          : SCPDocsRecommendCore.estimateReadingTime(chars, locale);
        if (lenLbl) {
          const c = document.createElement("span");
          c.className = "art-chip";
          c.textContent = lenLbl;
          topRow.append(c);
        }
        const sc = Number(article.score || 0);
        const sChip = document.createElement("span");
        sChip.className = "art-chip art-chip-score";
        sChip.textContent = `${sc > 0 ? "+" : ""}${sc.toLocaleString(numLocale)}`;
        topRow.append(sChip);

        const titleEl = document.createElement("b");
        titleEl.className = "art-row-title";
        titleEl.textContent = article.title;
        link.append(topRow, titleEl);

        const ocRaw = String(article.objectClass || "").toLowerCase();
        const SKIP_TAGS = new Set(["scp", "jp", "en", "cn", "ko", "fr", "ru", "de", "pl", "es", "it", "pt", "th", "vn", "cs", "tr", "id", "zh", "int", "tale", "canon", "goi-format", "featured", "注目記事", "注目の翻訳記事"]);
        const visibleTags = (article.tags || [])
          .filter(t => t && !SKIP_TAGS.has(t.toLowerCase()) && t.toLowerCase() !== ocRaw && t.toLowerCase() !== String(article.id || "").toLowerCase())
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
        card.append(head);

        const descText = article.reason || article.desc || "";
        if (descText) {
          const descP = document.createElement("p");
          descP.className = "art-row-desc";
          descP.textContent = descText;
          card.append(descP);
        }

        // Match reason badges
        const badges = document.createElement("div");
        badges.className = "taste-match-badges";
        if (pick.leansTo) {
          const b = document.createElement("span");
          b.className = "taste-reason-badge is-seed";
          b.textContent = UI.nearReason(pick.leansTo.id.toUpperCase());
          badges.append(b);
        }
        for (const eid of pick.matchedElements.slice(0, 3)) {
          const lbl = ELEM_LABELS.get(eid);
          if (!lbl) continue;
          const b = document.createElement("span");
          b.className = "taste-reason-badge";
          b.textContent = lbl;
          badges.append(b);
        }
        if (badges.childElementCount > 0) card.append(badges);

        if (isAppleMobile()) {
          const foot = document.createElement("div");
          foot.className = "art-row-foot";
          const appBtn = document.createElement("a");
          appBtn.className = "art-row-app";
          appBtn.href = SCPDocsRecommendCore.articleAppURL(article, window.location.href);
          appBtn.textContent = locale === "ja" ? "アプリで開く" : (locale === "ko" ? "앱에서 열기" : "App");
          foot.append(appBtn);
          card.append(foot);
        }
        if (typeof SCPDocsExplainerLinks !== "undefined") {
          SCPDocsExplainerLinks.attachExplainers(card, article, locale);
        }
        grid.append(card);
      }
      section.append(grid);

      const footerActions = document.createElement("div");
      footerActions.className = "quiz-result-actions";

      const redrawBtn = document.createElement("button");
      redrawBtn.type = "button";
      redrawBtn.className = "btn-primary";
      redrawBtn.innerHTML = `<span class="btn-main">${UI.redraw}</span><span class="btn-sub">${UI.redrawSub}</span>`;
      redrawBtn.addEventListener("click", () => runSearch({ scrollToResults: false }));

      const shareLink = document.createElement("a");
      shareLink.className = "btn-ghost";
      shareLink.href = xIntent;
      shareLink.target = "_blank";
      shareLink.rel = "noopener noreferrer";
      shareLink.innerHTML = `<span class="btn-main">${UI.shareX}</span><span class="btn-sub">@SCPdocs · #SCP</span>`;

      footerActions.append(redrawBtn, shareLink);
      section.append(footerActions);

      // App upsell differentiating full 24,000+ profile engine
      const upsell = document.createElement("div");
      upsell.className = "taste-app-upsell";
      upsell.innerHTML = `
        <div>
          <h4 style="margin:0 0 6px;color:var(--ink);font-family:var(--font-serif);font-size:18px;">${UI.appUpsellTitle}</h4>
          <p style="margin:0;color:var(--ink-soft);font-size:14px;line-height:1.6;">${UI.appUpsellDesc}</p>
        </div>
        <a class="btn-solid" href="${APP_STORE_URL}" target="_blank" rel="noopener noreferrer">${UI.appUpsellBtn}</a>
      `;
      section.append(upsell);

      return section;
    }

    function syncStickyCtaPosition() {
      const bar = document.querySelector("#taste-sticky-cta");
      if (!bar) return;
      const consent = document.querySelector(".analytics-consent");
      if (consent && !consent.hidden) {
        const rect = consent.getBoundingClientRect();
        if (rect.height > 0) {
          const offset = Math.max(0, Math.ceil(window.innerHeight - rect.top) + 6);
          bar.style.bottom = `${offset}px`;
          return;
        }
      }
      bar.style.bottom = "0px";
    }

    if (typeof MutationObserver !== "undefined") {
      const consentObserver = new MutationObserver(() => syncStickyCtaPosition());
      consentObserver.observe(document.body, { childList: true, subtree: false, attributes: true });
    }
    window.addEventListener("resize", syncStickyCtaPosition);

    function render() {
      const hasClue = selectedSeeds.length > 0 || selectedElements.size > 0;
      const shell = document.createElement("div");
      shell.className = hasClue ? "quiz-shell taste-shell has-sticky-cta" : "quiz-shell taste-shell";

      // --- Content element groups FIRST (one-tap selection in initial viewport) ---
      const elemSec = document.createElement("section");
      elemSec.className = "taste-block";
      const eHead = document.createElement("h2");
      eHead.className = "taste-block-title";
      eHead.textContent = UI.elemHeading;
      const eSub = document.createElement("p");
      eSub.className = "taste-block-sub";
      eSub.textContent = UI.elemSub;
      elemSec.append(eHead, eSub);

      const groupsWrap = document.createElement("div");
      groupsWrap.className = "taste-groups";
      for (const group of GROUPS) {
        const availableItems = group.items.filter(([eid]) => (tasteData.elements[eid] || []).length > 0);
        if (availableItems.length === 0) continue;
        const isOpen = expandedGroups.has(group.id);
        const pickedInGroup = availableItems.filter(([eid]) => selectedElements.has(eid)).map(([, lbl]) => lbl);

        const gBox = document.createElement("div");
        gBox.className = "taste-group";

        const toggle = document.createElement("button");
        toggle.type = "button";
        toggle.className = "taste-group-toggle";
        toggle.setAttribute("aria-expanded", String(isOpen));
        toggle.innerHTML =
          `<strong>${group.label}</strong>`
          + (pickedInGroup.length ? `<span class="taste-group-picked">${pickedInGroup.join(" · ")}</span>` : "")
          + `<span class="taste-group-chevron" aria-hidden="true">${isOpen ? "−" : "+"}</span>`;
        toggle.addEventListener("click", () => {
          if (expandedGroups.has(group.id)) expandedGroups.delete(group.id);
          else expandedGroups.add(group.id);
          render();
        });
        gBox.append(toggle);

        if (isOpen) {
          const chips = document.createElement("div");
          chips.className = "taste-chip-row";
          for (const [eid, lbl] of availableItems) {
            const cBtn = document.createElement("button");
            cBtn.type = "button";
            cBtn.className = "taste-chip";
            cBtn.dataset.tasteElement = eid;
            cBtn.setAttribute("aria-pressed", String(selectedElements.has(eid)));
            cBtn.textContent = lbl;
            cBtn.addEventListener("click", () => toggleElement(eid));
            chips.append(cBtn);
          }
          gBox.append(chips);
        }
        groupsWrap.append(gBox);
      }
      elemSec.append(groupsWrap);
      shell.append(elemSec);

      // --- Liked SCP seed selector SECOND ---
      const seedSec = document.createElement("section");
      seedSec.className = "taste-block";
      const sHead = document.createElement("h2");
      sHead.className = "taste-block-title";
      sHead.textContent = UI.seedHeading;
      const sSub = document.createElement("p");
      sSub.className = "taste-block-sub";
      sSub.textContent = UI.seedSub;
      seedSec.append(sHead, sSub);

      if (selectedSeeds.length > 0) {
        const chosenWrap = document.createElement("div");
        chosenWrap.className = "taste-selected-seeds";
        for (const sid of selectedSeeds) {
          const art = tasteData.articles[sid];
          if (!art) continue;
          const btn = document.createElement("button");
          btn.type = "button";
          btn.className = "taste-seed-pill is-selected";
          btn.textContent = `${art.id.toUpperCase()} — ${art.title} ×`;
          btn.addEventListener("click", () => toggleSeed(sid));
          chosenWrap.append(btn);
        }
        seedSec.append(chosenWrap);
      }

      const searchRow = document.createElement("div");
      searchRow.className = "taste-seed-search";
      const input = document.createElement("input");
      input.type = "search";
      input.value = seedQuery;
      input.placeholder = UI.seedPlaceholder;
      input.autocomplete = "off";
      input.setAttribute("aria-label", UI.seedHeading);
      const suggestBox = document.createElement("div");
      suggestBox.className = "taste-seed-suggestions";

      function updateSuggestions() {
        suggestBox.replaceChildren();
        if (!seedQuery.trim()) return;
        const hits = SCPDocsRecommendCore.findSeeds(seedQuery, tasteData.seeds, tasteData.articles, 8);
        for (const art of hits) {
          const b = document.createElement("button");
          b.type = "button";
          b.className = "taste-suggest-item";
          if (selectedSeeds.includes(art.id)) b.setAttribute("aria-pressed", "true");
          b.innerHTML = `<strong>${art.id.toUpperCase()}</strong><span>${art.title}</span>`;
          b.addEventListener("click", () => toggleSeed(art.id));
          suggestBox.append(b);
        }
      }

      input.addEventListener("input", () => {
        seedQuery = input.value;
        updateSuggestions();
      });
      searchRow.append(input, suggestBox);
      seedSec.append(searchRow);
      updateSuggestions();

      const presetsWrap = document.createElement("div");
      presetsWrap.className = "taste-seed-presets";
      presetsWrap.setAttribute("aria-label", UI.seedPresetsLabel);
      for (const sid of (tasteData.featuredSeeds || []).slice(0, 8)) {
        const art = tasteData.articles[sid];
        if (!art) continue;
        const btn = document.createElement("button");
        btn.type = "button";
        btn.className = "taste-chip";
        btn.setAttribute("aria-pressed", String(selectedSeeds.includes(sid)));
        btn.textContent = `${art.id.toUpperCase()} ${art.title.slice(0, 14)}${art.title.length > 14 ? "…" : ""}`;
        btn.addEventListener("click", () => toggleSeed(sid));
        presetsWrap.append(btn);
      }
      seedSec.append(presetsWrap);
      shell.append(seedSec);

      if (!hasClue) {
        const hint = document.createElement("p");
        hint.className = "taste-hint";
        hint.textContent = UI.needClue;
        shell.append(hint);
      }

      const resultsEl = buildResultsSection();
      if (resultsEl) shell.append(resultsEl);

      // Sticky bottom CTA bar (shown ONLY when 1+ condition is selected; sits above consent banner)
      if (hasClue) {
        const stickyBar = document.createElement("div");
        stickyBar.id = "taste-sticky-cta";
        stickyBar.className = "taste-sticky-cta";
        const inner = document.createElement("div");
        inner.className = "taste-sticky-cta-inner";

        const searchBtn = document.createElement("button");
        searchBtn.type = "button";
        searchBtn.className = "btn-primary";
        searchBtn.innerHTML = `<span class="btn-main">${UI.searchBtn}</span>`;
        searchBtn.addEventListener("click", () => runSearch({ scrollToResults: true }));

        const clearBtn = document.createElement("button");
        clearBtn.type = "button";
        clearBtn.className = "pill";
        clearBtn.textContent = UI.clearBtn;
        clearBtn.addEventListener("click", () => {
          selectedSeeds.length = 0;
          selectedElements.clear();
          shownIds = [];
          lastResult = null;
          seedQuery = "";
          render();
        });

        inner.append(searchBtn, clearBtn);
        stickyBar.append(inner);
        shell.append(stickyBar);
      }

      root.replaceChildren(shell);
      syncStickyCtaPosition();
    }

    async function init() {
      root.innerHTML = `<p class="ft-muted" role="status">${UI.loading}</p>`;
      try {
        const res = await fetch(tastePath, { cache: "no-cache" });
        if (!res.ok) throw new Error(`HTTP ${res.status}`);
        tasteData = await res.json();
        if (!tasteData || !tasteData.articles || Object.keys(tasteData.articles).length === 0) {
          throw new Error("empty taste index");
        }
        render();
      } catch (_) {
        root.innerHTML = `<p class="card" role="alert">${UI.loadError}</p>`;
      }
    }

    init();
  })();
}
