const SCPDocsSearch = (() => {
  "use strict";

  const PAGE_SIZE = 24;

  function normalize(value) {
    return String(value || "")
      .normalize("NFKC")
      .toLocaleLowerCase("ja")
      .replace(/[‐‑–—−]/g, "-")
      .replace(/\s+/g, " ")
      .trim();
  }

  function searchableText(article) {
    return normalize([
      article.id,
      article.title,
      article.kind,
      article.objectClass,
      ...(article.tags || []),
    ].join(" "));
  }

  function parseState(params) {
    const positiveInteger = value => {
      const parsed = Number.parseInt(value, 10);
      return Number.isFinite(parsed) && parsed > 0 ? parsed : 1;
    };
    return {
      query: String(params.get("q") || ""),
      tag: String(params.get("tag") || ""),
      kind: String(params.get("kind") || ""),
      objectClass: String(params.get("class") || ""),
      length: String(params.get("length") || ""),
      minimumScore: Number.parseInt(params.get("score") || "", 10) || 0,
      sort: String(params.get("sort") || "relevance"),
      mode: String(params.get("mode") || ""),
      page: positiveInteger(params.get("page")),
    };
  }

  function stateParameters(state) {
    const params = new URLSearchParams();
    if (state.query.trim()) params.set("q", state.query.trim());
    if (state.tag) params.set("tag", state.tag);
    if (state.kind) params.set("kind", state.kind);
    if (state.objectClass) params.set("class", state.objectClass);
    if (state.length) params.set("length", state.length);
    if (state.minimumScore) params.set("score", String(state.minimumScore));
    if (state.sort !== "relevance") params.set("sort", state.sort);
    if (state.mode) params.set("mode", state.mode);
    if (state.page > 1) params.set("page", String(state.page));
    return params;
  }

  function matchesLength(article, length) {
    const characters = Number(article.characters || 0);
    if (!length) return true;
    if (length === "short") return characters > 0 && characters < 5_000;
    if (length === "medium") return characters >= 5_000 && characters < 15_000;
    if (length === "long") return characters >= 15_000;
    return true;
  }

  function articleAppURL(article, baseURL) {
    const route = new URL(article.openUrl, baseURL);
    return `scpdocs://open?${route.searchParams.toString()}`;
  }

  function openArticleInApp(article, pageLocation) {
    pageLocation.href = articleAppURL(article, pageLocation.href);
  }

  function relevance(article, needle) {
    if (!needle) return Number(article.score || 0);
    const id = normalize(article.id);
    const title = normalize(article.title);
    const tags = (article.tags || []).map(normalize);
    let score = 0;
    if (id === needle) score += 2_000;
    else if (id.startsWith(needle)) score += 900;
    else if (id.includes(needle)) score += 500;
    if (title === needle) score += 1_600;
    else if (title.startsWith(needle)) score += 750;
    else if (title.includes(needle)) score += 450;
    if (tags.includes(needle)) score += 350;
    score += Math.min(Number(article.score || 0), 500) / 10;
    return score;
  }

  function filterArticles(articles, state) {
    const needle = normalize(state.query);
    const tokens = needle.split(" ").filter(Boolean);
    const filtered = articles.filter(article => {
      const haystack = article.searchableText || searchableText(article);
      if (tokens.some(token => !haystack.includes(token))) return false;
      if (state.tag && !(article.tags || []).some(tag => normalize(tag) === normalize(state.tag))) return false;
      if (state.kind && article.kind !== state.kind) return false;
      if (state.objectClass && article.objectClass !== state.objectClass) return false;
      if (!matchesLength(article, state.length)) return false;
      if (state.minimumScore && Number(article.score || 0) < state.minimumScore) return false;
      if (state.mode && !(article.modes || []).includes(state.mode)) return false;
      return true;
    });

    const compareID = (left, right) => String(left.id).localeCompare(String(right.id), "ja", { numeric: true });
    filtered.sort((left, right) => {
      if (state.sort === "score") return Number(right.score || 0) - Number(left.score || 0) || compareID(left, right);
      if (state.sort === "shortest") return Number(left.characters || 0) - Number(right.characters || 0) || compareID(left, right);
      if (state.sort === "longest") return Number(right.characters || 0) - Number(left.characters || 0) || compareID(left, right);
      if (state.sort === "newest") return Number(right.createdAt || 0) - Number(left.createdAt || 0) || compareID(left, right);
      return relevance(right, needle) - relevance(left, needle) || compareID(left, right);
    });
    return filtered;
  }

  function tagDirectory(articles) {
    const counts = new Map();
    for (const article of articles) {
      for (const tag of (article.tags || [])) {
        const label = String(tag || "").trim();
        if (!label) continue;
        const key = normalize(label);
        const entry = counts.get(key) || { label, count: 0 };
        entry.count += 1;
        counts.set(key, entry);
      }
    }
    return [...counts.values()];
  }

  return {
    PAGE_SIZE,
    articleAppURL,
    filterArticles,
    normalize,
    openArticleInApp,
    parseState,
    searchableText,
    stateParameters,
    tagDirectory,
  };
})();

if (typeof document !== "undefined") {
  (() => {
    "use strict";

    const form = document.querySelector("#catalog-search");
    if (!form) return;

    const main = document.querySelector("main[data-discovery-locale]") || document.documentElement;
    const rawLocale = String(main.dataset?.discoveryLocale || document.documentElement.lang || "ja").toLowerCase();
    const locale = rawLocale.startsWith("en") ? "en" : "ja";
    const catalogPath = main.dataset?.discoveryCatalog || (locale === "en" ? "assets/discovery-en.json" : "assets/discovery-ja.json");
    const numberLocale = locale === "en" ? "en-US" : "ja-JP";

    const UI = {
      ja: {
        chars: count => `${count.toLocaleString("ja-JP")}文字`,
        noTags: "一致するタグがありません。",
        tagsPartial: (total, visible) => `${total.toLocaleString("ja-JP")}タグ中、${visible.toLocaleString("ja-JP")}タグを表示`,
        tagsAll: total => `${total.toLocaleString("ja-JP")}タグを表示`,
        showMoreTags: "さらに表示",
        showAllTags: "すべてのタグを見る",
        openApp: "SCP Docsで開く",
        openOfficial: "公式Wikiで読む ↗",
        prev: "前へ",
        next: "次へ",
        noResults: "条件に合う記事が見つかりませんでした。検索語や条件を減らしてみてください。",
        resultsRange: (total, first, last) => `${total.toLocaleString("ja-JP")}件中 ${first.toLocaleString("ja-JP")}〜${last.toLocaleString("ja-JP")}件を表示`,
        loadError: "記事カタログを読み込めませんでした。時間をおいて再読み込みしてください。",
        tagLoadError: "タグ一覧を読み込めませんでした。時間をおいて再読み込みしてください。",
      },
      en: {
        chars: count => `${count.toLocaleString("en-US")} chars`,
        noTags: "No matching tags found.",
        tagsPartial: (total, visible) => `Showing ${visible.toLocaleString("en-US")} of ${total.toLocaleString("en-US")} tags`,
        tagsAll: total => `Showing ${total.toLocaleString("en-US")} tags`,
        showMoreTags: "Show more",
        showAllTags: "Show all tags",
        openApp: "Open in SCP Docs",
        openOfficial: "Read on Official Wiki ↗",
        prev: "Previous",
        next: "Next",
        noResults: "No matching articles found. Try broadening your search or clearing a filter.",
        resultsRange: (total, first, last) => `Showing ${first.toLocaleString("en-US")}–${last.toLocaleString("en-US")} of ${total.toLocaleString("en-US")} articles`,
        loadError: "Could not load the article catalog. Please reload and try again.",
        tagLoadError: "Could not load the tag directory. Please reload and try again.",
      },
    }[locale];

    const query = document.querySelector("#catalog-query");
    const kind = document.querySelector("#filter-kind");
    const objectClass = document.querySelector("#filter-object-class");
    const length = document.querySelector("#filter-length");
    const minimumScore = document.querySelector("#filter-score");
    const sort = document.querySelector("#filter-sort");
    const reset = document.querySelector("#search-reset");
    const status = document.querySelector("#search-status");
    const results = document.querySelector("#search-results");
    const pagination = document.querySelector("#search-pagination");
    const tagFilter = document.querySelector("#tag-filter");
    const tagList = document.querySelector("#tag-list");
    const tagStatus = document.querySelector("#tag-status");
    const tagShowAll = document.querySelector("#tag-show-all");
    const activeTag = document.querySelector("#active-tag");
    const activeTagName = document.querySelector("#active-tag-name");
    const clearTag = document.querySelector("#clear-tag");
    const presetButtons = [...document.querySelectorAll("[data-search-preset]")];
    let catalog = [];
    let tags = [];
    let tagLimit = 48;
    let showAllTags = false;
    let state = SCPDocsSearch.parseState(new URLSearchParams(window.location.search));

    function isAppleMobile() {
      return /iPad|iPhone|iPod/.test(navigator.userAgent)
        || (navigator.platform === "MacIntel" && navigator.maxTouchPoints > 1);
    }

    function appURL(article) {
      return SCPDocsSearch.articleAppURL(article, window.location.href);
    }

    function openInstalledApp(event, article) {
      if (!isAppleMobile()) return;
      event.preventDefault();
      SCPDocsSearch.openArticleInApp(article, window.location);
    }

    function configureArticleLink(link, article) {
      link.href = isAppleMobile() ? appURL(article) : article.url;
      if (!isAppleMobile()) {
        link.target = "_blank";
        link.rel = "noopener noreferrer";
      }
      link.addEventListener("click", event => openInstalledApp(event, article));
    }

    function formatScore(value) {
      const score = Number(value || 0);
      return `Wiki ${score > 0 ? "+" : ""}${score}`;
    }

    function detail(article) {
      const parts = [article.kind];
      if (article.objectClass) parts.push(article.objectClass);
      if (article.characters) parts.push(UI.chars(Number(article.characters)));
      parts.push(formatScore(article.score));
      return parts.join(" · ");
    }

    function applyTag(tag) {
      state.tag = tag;
      state.mode = "";
      state.page = 1;
      render(true);
      form.scrollIntoView({ behavior: "smooth", block: "start" });
    }

    function renderTags() {
      if (!tagList) return;
      const needle = SCPDocsSearch.normalize(tagFilter.value);
      const filtered = tags.filter(tag => !needle || SCPDocsSearch.normalize(tag.label).includes(needle));
      const sorted = [...filtered].sort((left, right) => {
        if (!showAllTags && !needle) return right.count - left.count || left.label.localeCompare(right.label, locale);
        return left.label.localeCompare(right.label, locale);
      });
      const visible = sorted.slice(0, tagLimit);
      const chips = visible.map(tag => {
        const button = document.createElement("button");
        button.type = "button";
        button.className = "tag-directory-chip";
        button.setAttribute("aria-pressed", String(SCPDocsSearch.normalize(tag.label) === SCPDocsSearch.normalize(state.tag)));
        const label = document.createElement("span");
        label.textContent = tag.label;
        const count = document.createElement("span");
        count.className = "tag-directory-count";
        count.textContent = tag.count.toLocaleString(numberLocale);
        button.append(label, count);
        button.addEventListener("click", () => applyTag(tag.label));
        return button;
      });
      tagList.replaceChildren(...chips);
      if (filtered.length === 0) {
        tagStatus.textContent = UI.noTags;
      } else if (visible.length < filtered.length) {
        tagStatus.textContent = UI.tagsPartial(filtered.length, visible.length);
      } else {
        tagStatus.textContent = UI.tagsAll(filtered.length);
      }
      tagShowAll.hidden = visible.length >= filtered.length;
      tagShowAll.textContent = showAllTags || needle ? UI.showMoreTags : UI.showAllTags;
      activeTag.hidden = !state.tag;
      activeTagName.textContent = state.tag;
    }

    function articleCard(article) {
      const card = document.createElement("article");
      card.className = "search-result-card";

      const heading = document.createElement("div");
      heading.className = "search-result-heading";
      const file = document.createElement("p");
      file.className = "discovery-file";
      file.textContent = article.id;
      const meta = document.createElement("p");
      meta.className = "discovery-meta";
      meta.textContent = detail(article);
      heading.append(file, meta);

      const title = document.createElement("h3");
      const titleLink = document.createElement("a");
      titleLink.textContent = article.title;
      configureArticleLink(titleLink, article);
      title.append(titleLink);

      const tags = document.createElement("div");
      tags.className = "discovery-tags";
      for (const tag of (article.tags || []).slice(0, 6)) {
        const chip = document.createElement("button");
        chip.type = "button";
        chip.textContent = tag;
        chip.addEventListener("click", () => applyTag(tag));
        tags.append(chip);
      }

      const actions = document.createElement("div");
      actions.className = "discovery-actions";
      if (isAppleMobile()) {
        const app = document.createElement("a");
        app.className = "pill pill-primary";
        app.href = appURL(article);
        app.textContent = UI.openApp;
        app.addEventListener("click", event => openInstalledApp(event, article));
        actions.append(app);
      }
      const official = document.createElement("a");
      official.className = "pill";
      official.href = article.url;
      official.target = "_blank";
      official.rel = "noopener noreferrer";
      official.textContent = UI.openOfficial;
      actions.append(official);

      const explainers =
        typeof SCPDocsExplainerLinks !== "undefined"
          ? SCPDocsExplainerLinks.createExplainerRow(article, locale)
          : null;
      if (explainers) {
        card.append(heading, title, tags, actions, explainers);
      } else {
        card.append(heading, title, tags, actions);
      }
      return card;
    }

    function pageButton(label, page, disabled = false, current = false) {
      const button = document.createElement("button");
      button.type = "button";
      button.textContent = label;
      button.disabled = disabled;
      if (current) button.setAttribute("aria-current", "page");
      button.addEventListener("click", () => {
        state.page = page;
        render(true);
        status.scrollIntoView({ behavior: "smooth", block: "start" });
      });
      return button;
    }

    function renderPagination(totalPages) {
      if (totalPages <= 1) {
        pagination.replaceChildren();
        return;
      }
      const items = [pageButton(UI.prev, Math.max(1, state.page - 1), state.page === 1)];
      const start = Math.max(1, Math.min(state.page - 2, totalPages - 4));
      const end = Math.min(totalPages, start + 4);
      for (let page = start; page <= end; page += 1) {
        items.push(pageButton(String(page), page, false, page === state.page));
      }
      items.push(pageButton(UI.next, Math.min(totalPages, state.page + 1), state.page === totalPages));
      pagination.replaceChildren(...items);
    }

    function syncControls() {
      query.value = state.query;
      kind.value = state.kind;
      objectClass.value = state.objectClass;
      length.value = state.length;
      minimumScore.value = String(state.minimumScore || "");
      sort.value = state.sort;
      for (const button of presetButtons) {
        button.setAttribute("aria-pressed", String(button.dataset.searchPreset === state.mode));
      }
      renderTags();
    }

    function updateURL(push) {
      const params = SCPDocsSearch.stateParameters(state);
      const target = `${window.location.pathname}${params.size ? `?${params}` : ""}`;
      window.history[push ? "pushState" : "replaceState"]({}, "", target);
    }

    function render(push = false) {
      syncControls();
      const matched = SCPDocsSearch.filterArticles(catalog, state);
      const totalPages = Math.max(1, Math.ceil(matched.length / SCPDocsSearch.PAGE_SIZE));
      state.page = Math.min(state.page, totalPages);
      const start = (state.page - 1) * SCPDocsSearch.PAGE_SIZE;
      const visible = matched.slice(start, start + SCPDocsSearch.PAGE_SIZE);
      results.replaceChildren(...visible.map(articleCard));
      renderPagination(totalPages);
      updateURL(push);

      if (matched.length === 0) {
        status.textContent = UI.noResults;
        return;
      }
      const first = start + 1;
      const last = start + visible.length;
      status.textContent = UI.resultsRange(matched.length, first, last);
    }

    function readControls() {
      state = {
        query: query.value,
        tag: state.tag,
        kind: kind.value,
        objectClass: objectClass.value,
        length: length.value,
        minimumScore: Number.parseInt(minimumScore.value || "0", 10) || 0,
        sort: sort.value,
        mode: state.mode,
        page: 1,
      };
    }

    async function start() {
      try {
        const response = await fetch(catalogPath, { cache: "no-cache" });
        if (!response.ok) throw new Error(`HTTP ${response.status}`);
        const payload = await response.json();
        catalog = (Array.isArray(payload.articles) ? payload.articles : []).map(article => ({
          ...article,
          searchableText: SCPDocsSearch.searchableText(article),
        }));
        if (catalog.length === 0) throw new Error("empty catalog");
        tags = SCPDocsSearch.tagDirectory(catalog);
        form.querySelectorAll("input, select, button").forEach(control => { control.disabled = false; });
        document.querySelectorAll(".tag-directory input, .tag-directory button").forEach(control => { control.disabled = false; });
        presetButtons.forEach(button => { button.disabled = false; });
        render();
      } catch (_) {
        status.textContent = UI.loadError;
        tagStatus.textContent = UI.tagLoadError;
      }
    }

    form.addEventListener("submit", event => {
      event.preventDefault();
      readControls();
      render(true);
    });
    for (const control of [kind, objectClass, length, minimumScore, sort]) {
      control.addEventListener("change", () => {
        readControls();
        render(true);
      });
    }
    for (const button of presetButtons) {
      button.addEventListener("click", () => {
        state.mode = state.mode === button.dataset.searchPreset ? "" : button.dataset.searchPreset;
        state.page = 1;
        render(true);
      });
    }
    reset.addEventListener("click", () => {
      state = SCPDocsSearch.parseState(new URLSearchParams());
      tagFilter.value = "";
      tagLimit = 48;
      showAllTags = false;
      render(true);
    });
    tagFilter.addEventListener("input", () => {
      tagLimit = 80;
      showAllTags = true;
      renderTags();
    });
    tagShowAll.addEventListener("click", () => {
      if (!showAllTags && !tagFilter.value.trim()) {
        showAllTags = true;
        tagLimit = tags.length;
      } else {
        showAllTags = true;
        tagLimit += 80;
      }
      renderTags();
    });
    clearTag.addEventListener("click", () => {
      state.tag = "";
      state.page = 1;
      render(true);
    });
    window.addEventListener("popstate", () => {
      state = SCPDocsSearch.parseState(new URLSearchParams(window.location.search));
      render();
    });

    start();
  })();
}
