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
      branch: String(params.get("branch") || "").toLowerCase(),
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
    if (state.branch) params.set("branch", state.branch);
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

  const BRANCH_CODES = new Set([
    "jp", "ko", "fr", "ru", "cn", "es", "pl", "cs", "de", "it",
    "pt", "pt-br", "th", "vn", "zh", "zh-tr", "tr", "id", "ua", "int",
  ]);

  function parseNumberQuery(needle) {
    const match = String(needle || "").match(/^(?:scp[-\s]*)?0*(\d+)(?:-([a-z]{2}(?:-[a-z]{2})?))?$/);
    if (!match) return null;
    const digits = match[1];
    const padded = digits.length < 3 ? digits.padStart(3, "0") : digits;
    const branch = match[2] || "";
    if (branch && !BRANCH_CODES.has(branch)) return null;
    const baseCanonical = `scp-${padded}`;
    return {
      digits,
      padded,
      branch,
      baseCanonical,
      canonical: branch ? `${baseCanonical}-${branch}` : baseCanonical,
    };
  }

  function relevance(article, needle, numQuery = parseNumberQuery(needle)) {
    if (!needle) return Number(article.score || 0);
    const id = normalize(article.id);
    const title = normalize(article.title);
    const tags = (article.tags || []).map(normalize);
    let score = 0;
    if (numQuery) {
      if (id === numQuery.canonical) {
        score += 20_000;
      } else if (!numQuery.branch && id.startsWith(`${numQuery.baseCanonical}-`)) {
        const suffix = id.slice(numQuery.baseCanonical.length + 1);
        if (BRANCH_CODES.has(suffix)) score += 12_000;
        else score += 6_000;
      }
    }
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

  function numberSortKey(article) {
    const id = normalize(article.id);
    const kind = String(article.kind || "");
    const m = id.match(/^scp-(?:[a-z]{2,3}-)?0*(\d+)(.*)$/);
    if (!m) return { group: 2, num: 0, extra: 1, id };
    const num = Number.parseInt(m[1], 10);
    const rest = m[2] || "";
    const isPlainOrBranch = rest === "" || (rest.startsWith("-") && BRANCH_CODES.has(rest.slice(1)));
    const isMainSeries = isPlainOrBranch && num >= 1 && kind !== "Joke SCP" && kind !== "SCP-EX";
    return {
      group: isMainSeries ? 0 : 1,
      num: Number.isFinite(num) ? num : 999999,
      extra: isPlainOrBranch ? 0 : 1,
      id,
    };
  }

  function filterArticles(articles, state) {
    const needle = normalize(state.query);
    const numQuery = parseNumberQuery(needle);
    const tokens = needle.split(" ").filter(Boolean);
    const filtered = articles.filter(article => {
      const haystack = article.searchableText || searchableText(article);
      const id = normalize(article.id);
      const numMatch = Boolean(numQuery && (
        id === numQuery.canonical
        || (!numQuery.branch && id.startsWith(`${numQuery.baseCanonical}-`))
        || haystack.includes(numQuery.canonical)
      ));
      if (!numMatch && tokens.some(token => !haystack.includes(token))) return false;
      if (state.branch && String(article.branch || "").toLowerCase() !== state.branch) return false;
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
      if (state.sort === "number") {
        const ka = numberSortKey(left);
        const kb = numberSortKey(right);
        return (ka.group - kb.group) || (ka.num - kb.num) || (ka.extra - kb.extra) || compareID(left, right);
      }
      if (state.sort === "score") return Number(right.score || 0) - Number(left.score || 0) || compareID(left, right);
      if (state.sort === "shortest") return Number(left.characters || 0) - Number(right.characters || 0) || compareID(left, right);
      if (state.sort === "longest") return Number(right.characters || 0) - Number(left.characters || 0) || compareID(left, right);
      if (state.sort === "newest") return Number(right.createdAt || 0) - Number(left.createdAt || 0) || compareID(left, right);
      return relevance(right, needle, numQuery) - relevance(left, needle, numQuery) || compareID(left, right);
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
    const rawLocale = String(main.dataset?.discoveryLocale || document.documentElement.lang || "en").toLowerCase();
    const NUM_LOCALES = {
      en: "en-US", ja: "ja-JP", fr: "fr-FR", ru: "ru-RU", ko: "ko-KR", es: "es-ES",
      pl: "pl-PL", cs: "cs-CZ", de: "de-DE", it: "it-IT", "pt-br": "pt-BR",
      th: "th-TH", vi: "vi-VN", "zh-hans": "zh-CN", "zh-hant": "zh-TW", tr: "tr-TR", id: "id-ID",
    };
    const locale = NUM_LOCALES[rawLocale] ? rawLocale : (NUM_LOCALES[rawLocale.split("-")[0]] ? rawLocale.split("-")[0] : "en");
    const catalogPath = main.dataset?.discoveryCatalog || `assets/discovery-${locale}.json`;
    const numberLocale = NUM_LOCALES[locale] || "en-US";
    const fmt = n => Number(n).toLocaleString(numberLocale);

    const UI_PACKS = {
      ja: {
        chars: c => `${fmt(c)}文字`, noTags: "一致するタグがありません。",
        tagsPartial: (t, v) => `${fmt(t)}タグ中、${fmt(v)}タグを表示`, tagsAll: t => `${fmt(t)}タグを表示`,
        showMoreTags: "さらに表示", showAllTags: "すべてのタグを見る",
        openApp: "SCP Docsで開く", openOfficial: "公式Wikiで読む ↗", prev: "前へ", next: "次へ",
        noResults: "条件に合う記事が見つかりませんでした。検索語や条件を減らしてみてください。",
        resultsRange: (t, f, l) => `${fmt(t)}件中 ${fmt(f)}〜${fmt(l)}件を表示`,
        loadError: "記事カタログを読み込めませんでした。時間をおいて再読み込みしてください。",
        tagLoadError: "タグ一覧を読み込めませんでした。時間をおいて再読み込みしてください。",
      },
      en: {
        chars: c => `${fmt(c)} chars`, noTags: "No matching tags found.",
        tagsPartial: (t, v) => `Showing ${fmt(v)} of ${fmt(t)} tags`, tagsAll: t => `Showing ${fmt(t)} tags`,
        showMoreTags: "Show more", showAllTags: "Show all tags",
        openApp: "Open in SCP Docs", openOfficial: "Read on Official Wiki ↗", prev: "Previous", next: "Next",
        noResults: "No matching articles found. Try broadening your search or clearing a filter.",
        resultsRange: (t, f, l) => `Showing ${fmt(f)}–${fmt(l)} of ${fmt(t)} articles`,
        loadError: "Could not load the article catalog. Please reload and try again.",
        tagLoadError: "Could not load the tag directory. Please reload and try again.",
      },
      fr: {
        chars: c => `${fmt(c)} car.`, noTags: "Aucun tag correspondant.",
        tagsPartial: (t, v) => `${fmt(v)} sur ${fmt(t)} tags`, tagsAll: t => `${fmt(t)} tags`,
        showMoreTags: "Afficher plus", showAllTags: "Voir tous les tags",
        openApp: "Ouvrir dans SCP Docs", openOfficial: "Lire sur le Wiki officiel ↗", prev: "Précédent", next: "Suivant",
        noResults: "Aucun article trouvé. Essayez d'élargir votre recherche ou de retirer un filtre.",
        resultsRange: (t, f, l) => `${fmt(f)}–${fmt(l)} sur ${fmt(t)} articles`,
        loadError: "Impossible de charger le catalogue. Veuillez recharger la page.",
        tagLoadError: "Impossible de charger les tags. Veuillez recharger la page.",
      },
      ru: {
        chars: c => `${fmt(c)} симв.`, noTags: "Подходящих тегов не найдено.",
        tagsPartial: (t, v) => `Показано ${fmt(v)} из ${fmt(t)} тегов`, tagsAll: t => `Всего тегов: ${fmt(t)}`,
        showMoreTags: "Показать ещё", showAllTags: "Все теги",
        openApp: "Открыть в SCP Docs", openOfficial: "Читать на официальном сайте ↗", prev: "Назад", next: "Далее",
        noResults: "Подходящих статей не найдено. Попробуйте изменить запрос или снять фильтр.",
        resultsRange: (t, f, l) => `Показано ${fmt(f)}–${fmt(l)} из ${fmt(t)} статей`,
        loadError: "Не удалось загрузить каталог статей. Попробуйте обновить страницу.",
        tagLoadError: "Не удалось загрузить список тегов. Попробуйте обновить страницу.",
      },
      ko: {
        chars: c => `${fmt(c)}자`, noTags: "일치하는 태그가 없습니다.",
        tagsPartial: (t, v) => `전체 ${fmt(t)}개 중 ${fmt(v)}개 태그 표시`, tagsAll: t => `${fmt(t)}개 태그 표시`,
        showMoreTags: "더 보기", showAllTags: "모든 태그 보기",
        openApp: "SCP Docs에서 열기", openOfficial: "공식 위키에서 읽기 ↗", prev: "이전", next: "다음",
        noResults: "조건에 맞는 문서를 찾지 못했습니다. 검색어나 필터를 줄여 보세요.",
        resultsRange: (t, f, l) => `총 ${fmt(t)}건 중 ${fmt(f)}–${fmt(l)}건 표시`,
        loadError: "문서 카탈로그를 불러오지 못했습니다. 새로고침해 주세요.",
        tagLoadError: "태그 목록을 불러오지 못했습니다. 새로고침해 주세요.",
      },
      es: {
        chars: c => `${fmt(c)} car.`, noTags: "No se encontraron etiquetas.",
        tagsPartial: (t, v) => `Mostrando ${fmt(v)} de ${fmt(t)} etiquetas`, tagsAll: t => `Mostrando ${fmt(t)} etiquetas`,
        showMoreTags: "Mostrar más", showAllTags: "Ver todas las etiquetas",
        openApp: "Abrir en SCP Docs", openOfficial: "Leer en la Wiki oficial ↗", prev: "Anterior", next: "Siguiente",
        noResults: "No se encontraron artículos. Prueba a ampliar la búsqueda o quitar un filtro.",
        resultsRange: (t, f, l) => `Mostrando ${fmt(f)}–${fmt(l)} de ${fmt(t)} artículos`,
        loadError: "No se pudo cargar el catálogo. Recarga la página e inténtalo de nuevo.",
        tagLoadError: "No se pudo cargar el directorio de etiquetas. Recarga la página.",
      },
      pl: {
        chars: c => `${fmt(c)} znaków`, noTags: "Brak pasujących tagów.",
        tagsPartial: (t, v) => `Wyświetlono ${fmt(v)} z ${fmt(t)} tagów`, tagsAll: t => `Wyświetlono ${fmt(t)} tagów`,
        showMoreTags: "Pokaż więcej", showAllTags: "Wszystkie tagi",
        openApp: "Otwórz w SCP Docs", openOfficial: "Czytaj na oficjalnej Wiki ↗", prev: "Poprzednia", next: "Następna",
        noResults: "Brak pasujących artykułów. Spróbuj zmienić zapytanie lub usunąć filtr.",
        resultsRange: (t, f, l) => `Wyświetlono ${fmt(f)}–${fmt(l)} z ${fmt(t)} artykułów`,
        loadError: "Nie udało się wczytać katalogu artykułów. Odśwież stronę.",
        tagLoadError: "Nie udało się wczytać listy tagów. Odśwież stronę.",
      },
      cs: {
        chars: c => `${fmt(c)} znaků`, noTags: "Žádné odpovídající štítky.",
        tagsPartial: (t, v) => `Zobrazeno ${fmt(v)} z ${fmt(t)} štítků`, tagsAll: t => `Zobrazeno ${fmt(t)} štítků`,
        showMoreTags: "Zobrazit více", showAllTags: "Všechny štítky",
        openApp: "Otevřít v SCP Docs", openOfficial: "Číst na oficiální Wiki ↗", prev: "Předchozí", next: "Další",
        noResults: "Nebyly nalezeny žádné články. Zkuste upravit hledání nebo zrušit filtr.",
        resultsRange: (t, f, l) => `Zobrazeno ${fmt(f)}–${fmt(l)} z ${fmt(t)} článků`,
        loadError: "Nepodařilo se načíst katalog článků. Obnovte stránku.",
        tagLoadError: "Nepodařilo se načíst seznam štítků. Obnovte stránku.",
      },
      de: {
        chars: c => `${fmt(c)} Zeichen`, noTags: "Keine passenden Tags gefunden.",
        tagsPartial: (t, v) => `${fmt(v)} von ${fmt(t)} Tags angezeigt`, tagsAll: t => `${fmt(t)} Tags angezeigt`,
        showMoreTags: "Mehr anzeigen", showAllTags: "Alle Tags anzeigen",
        openApp: "In SCP Docs öffnen", openOfficial: "Im offiziellen Wiki lesen ↗", prev: "Zurück", next: "Weiter",
        noResults: "Keine passenden Artikel gefunden. Bitte Suchbegriff oder Filter lockern.",
        resultsRange: (t, f, l) => `${fmt(f)}–${fmt(l)} von ${fmt(t)} Artikeln`,
        loadError: "Artikelkatalog konnte nicht geladen werden. Bitte Seite neu laden.",
        tagLoadError: "Tag-Übersicht konnte nicht geladen werden. Bitte Seite neu laden.",
      },
      it: {
        chars: c => `${fmt(c)} car.`, noTags: "Nessun tag corrispondente.",
        tagsPartial: (t, v) => `${fmt(v)} di ${fmt(t)} tag mostrati`, tagsAll: t => `${fmt(t)} tag mostrati`,
        showMoreTags: "Mostra altri", showAllTags: "Mostra tutti i tag",
        openApp: "Apri in SCP Docs", openOfficial: "Leggi sulla Wiki ufficiale ↗", prev: "Precedente", next: "Successivo",
        noResults: "Nessun articolo trovato. Prova ad ampliare la ricerca o rimuovere un filtro.",
        resultsRange: (t, f, l) => `${fmt(f)}–${fmt(l)} di ${fmt(t)} articoli`,
        loadError: "Impossibile caricare il catalogo. Ricarica la pagina.",
        tagLoadError: "Impossibile caricare i tag. Ricarica la pagina.",
      },
      "pt-br": {
        chars: c => `${fmt(c)} car.`, noTags: "Nenhuma tag correspondente.",
        tagsPartial: (t, v) => `Mostrando ${fmt(v)} de ${fmt(t)} tags`, tagsAll: t => `Mostrando ${fmt(t)} tags`,
        showMoreTags: "Mostrar mais", showAllTags: "Ver todas as tags",
        openApp: "Abrir no SCP Docs", openOfficial: "Ler na Wiki oficial ↗", prev: "Anterior", next: "Próxima",
        noResults: "Nenhum artigo encontrado. Tente ampliar a busca ou limpar um filtro.",
        resultsRange: (t, f, l) => `Mostrando ${fmt(f)}–${fmt(l)} de ${fmt(t)} artigos`,
        loadError: "Não foi possível carregar o catálogo. Recarregue a página.",
        tagLoadError: "Não foi possível carregar as tags. Recarregue a página.",
      },
      th: {
        chars: c => `${fmt(c)} ตัวอักษร`, noTags: "ไม่พบแท็กที่ตรงกัน",
        tagsPartial: (t, v) => `แสดง ${fmt(v)} จาก ${fmt(t)} แท็ก`, tagsAll: t => `แสดง ${fmt(t)} แท็ก`,
        showMoreTags: "แสดงเพิ่มเติม", showAllTags: "ดูแท็กทั้งหมด",
        openApp: "เปิดใน SCP Docs", openOfficial: "อ่านบนวิกิทางการ ↗", prev: "ก่อนหน้า", next: "ถัดไป",
        noResults: "ไม่พบบทความที่ตรงเงื่อนไข ลองปรับคำค้นหาหรือลดตัวกรอง",
        resultsRange: (t, f, l) => `แสดง ${fmt(f)}–${fmt(l)} จาก ${fmt(t)} บทความ`,
        loadError: "ไม่สามารถโหลดแค็ตตาล็อกบทความได้ โปรดรีโหลดหน้านี้",
        tagLoadError: "ไม่สามารถโหลดรายการแท็กได้ โปรดรีโหลดหน้านี้",
      },
      vi: {
        chars: c => `${fmt(c)} ký tự`, noTags: "Không tìm thấy thẻ phù hợp.",
        tagsPartial: (t, v) => `Hiển thị ${fmt(v)} / ${fmt(t)} thẻ`, tagsAll: t => `Hiển thị ${fmt(t)} thẻ`,
        showMoreTags: "Xem thêm", showAllTags: "Xem tất cả thẻ",
        openApp: "Mở trong SCP Docs", openOfficial: "Đọc trên Wiki chính thức ↗", prev: "Trước", next: "Tiếp",
        noResults: "Không tìm thấy bài viết phù hợp. Hãy thử đổi từ khóa hoặc bỏ bớt bộ lọc.",
        resultsRange: (t, f, l) => `Hiển thị ${fmt(f)}–${fmt(l)} / ${fmt(t)} bài viết`,
        loadError: "Không thể tải danh mục bài viết. Vui lòng tải lại trang.",
        tagLoadError: "Không thể tải danh sách thẻ. Vui lòng tải lại trang.",
      },
      "zh-hans": {
        chars: c => `${fmt(c)} 字`, noTags: "未找到匹配的标签。",
        tagsPartial: (t, v) => `共 ${fmt(t)} 个标签，当前显示 ${fmt(v)} 个`, tagsAll: t => `共显示 ${fmt(t)} 个标签`,
        showMoreTags: "显示更多", showAllTags: "查看全部标签",
        openApp: "在 SCP Docs 中打开", openOfficial: "在官方维基阅读 ↗", prev: "上一页", next: "下一页",
        noResults: "未找到符合条件的条目。请尝试放宽搜索词或筛选条件。",
        resultsRange: (t, f, l) => `共 ${fmt(t)} 篇，显示第 ${fmt(f)}–${fmt(l)} 篇`,
        loadError: "无法加载条目目录，请刷新重试。",
        tagLoadError: "无法加载标签列表，请刷新重试。",
      },
      "zh-hant": {
        chars: c => `${fmt(c)} 字`, noTags: "找不到相符的標籤。",
        tagsPartial: (t, v) => `共 ${fmt(t)} 個標籤，目前顯示 ${fmt(v)} 個`, tagsAll: t => `共顯示 ${fmt(t)} 個標籤`,
        showMoreTags: "顯示更多", showAllTags: "檢視全部標籤",
        openApp: "在 SCP Docs 中開啟", openOfficial: "在官方維基閱讀 ↗", prev: "上一頁", next: "下一頁",
        noResults: "找不到符合條件的文章。請嘗試放寬關鍵字或篩選條件。",
        resultsRange: (t, f, l) => `共 ${fmt(t)} 篇，顯示第 ${fmt(f)}–${fmt(l)} 篇`,
        loadError: "無法載入文章目錄，請重新整理後再試。",
        tagLoadError: "無法載入標籤目錄，請重新整理後再試。",
      },
      tr: {
        chars: c => `${fmt(c)} karakter`, noTags: "Eşleşen etiket bulunamadı.",
        tagsPartial: (t, v) => `${fmt(t)} etiketten ${fmt(v)} tanesi gösteriliyor`, tagsAll: t => `${fmt(t)} etiket gösteriliyor`,
        showMoreTags: "Daha fazla", showAllTags: "Tüm etiketler",
        openApp: "SCP Docs'ta aç", openOfficial: "Resmi Wiki'de oku ↗", prev: "Önceki", next: "Sonraki",
        noResults: "Eşleşen makale bulunamadı. Aramayı genişletmeyi veya bir filtreyi temizlemeyi deneyin.",
        resultsRange: (t, f, l) => `${fmt(t)} makaleden ${fmt(f)}–${fmt(l)} arası`,
        loadError: "Makale kataloğu yüklenemedi. Lütfen sayfayı yenileyin.",
        tagLoadError: "Etiket dizini yüklenemedi. Lütfen sayfayı yenileyin.",
      },
      id: {
        chars: c => `${fmt(c)} karakter`, noTags: "Tag yang cocok tidak ditemukan.",
        tagsPartial: (t, v) => `Menampilkan ${fmt(v)} dari ${fmt(t)} tag`, tagsAll: t => `Menampilkan ${fmt(t)} tag`,
        showMoreTags: "Tampilkan lagi", showAllTags: "Lihat semua tag",
        openApp: "Buka di SCP Docs", openOfficial: "Baca di Wiki Resmi ↗", prev: "Sebelumnya", next: "Berikutnya",
        noResults: "Tidak ada artikel yang cocok. Coba perluas pencarian atau hapus filter.",
        resultsRange: (t, f, l) => `Menampilkan ${fmt(f)}–${fmt(l)} dari ${fmt(t)} artikel`,
        loadError: "Gagal memuat katalog artikel. Silakan muat ulang halaman.",
        tagLoadError: "Gagal memuat daftar tag. Silakan muat ulang halaman.",
      },
    };
    const UI = UI_PACKS[locale] || UI_PACKS.en;

    const query = document.querySelector("#catalog-query");
    const kind = document.querySelector("#filter-kind");
    const objectClass = document.querySelector("#filter-object-class");
    const branchSelect = document.querySelector("#filter-branch");
    const quickSortButtons = [...document.querySelectorAll("[data-quick-sort]")];
    const filterDrawerBtn = document.querySelector("#filter-drawer-btn");
    const filterPanel = document.querySelector("#catalog-filter-panel");
    const filterActiveBadge = document.querySelector("#filter-active-badge");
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
    const tagToggleBtn = document.querySelector("#tag-toggle-btn");
    const tagPanel = document.querySelector("#tag-directory-panel");
    const modesBar = document.querySelector("#discovery-modes");
    const activeTag = document.querySelector("#active-tag");
    const activeTagName = document.querySelector("#active-tag-name");
    const clearTag = document.querySelector("#clear-tag");
    const presetButtons = [...document.querySelectorAll("[data-search-preset]")];
    let catalog = [];
    let descMap = {};
    let tags = [];
    let tagLimit = 48;
    let showAllTags = false;
    let state = SCPDocsSearch.parseState(new URLSearchParams(window.location.search));

    const BRANCH_NAMES_JA = {
      jp: "日本 (JP)", en: "英語本家 (EN)", cn: "中国 (CN)", ko: "韓国 (KO)",
      fr: "フランス (FR)", ru: "ロシア (RU)", de: "ドイツ (DE)", pl: "ポーランド (PL)",
      es: "スペイン (ES)", it: "イタリア (IT)", pt: "ポルトガル (PT)", th: "タイ (TH)",
      vn: "ベトナム (VN)", cs: "チェコ (CS)", tr: "トルコ (TR)", id: "インドネシア (ID)",
      "zh-tr": "繁体中文 (ZH-TR)", ua: "ウクライナ (UA)", int: "国際 (INT)",
    };
    const BRANCH_NAMES_EN = {
      en: "EN (Main)", jp: "JP (Japan)", cn: "CN (China)", ko: "KO (Korea)",
      fr: "FR (France)", ru: "RU (Russia)", de: "DE (Germany)", pl: "PL (Poland)",
      es: "ES (Spain)", it: "IT (Italy)", pt: "PT (Portugal)", th: "TH (Thailand)",
      vn: "VN (Vietnam)", cs: "CS (Czech)", tr: "TR (Turkey)", id: "ID (Indonesia)",
      "zh-tr": "ZH-TR (Trad. Chinese)", ua: "UA (Ukraine)", int: "INT (International)",
    };
    function branchLabel(code) {
      const c = String(code || "").toLowerCase();
      if (locale === "ja") return BRANCH_NAMES_JA[c] || c.toUpperCase();
      return BRANCH_NAMES_EN[c] || c.toUpperCase();
    }

    function populateBranches(branchCounts) {
      if (!branchSelect || !branchCounts) return;
      const firstOpt = branchSelect.options[0];
      branchSelect.replaceChildren();
      if (firstOpt) branchSelect.append(firstOpt);
      const entries = Object.entries(branchCounts)
        .filter(([code, cnt]) => code && code !== "other" && Number(cnt) > 0)
        .sort((a, b) => Number(b[1]) - Number(a[1]));
      for (const [code, cnt] of entries) {
        const opt = document.createElement("option");
        opt.value = code.toLowerCase();
        opt.textContent = `${branchLabel(code)} (${Number(cnt).toLocaleString(numberLocale)})`;
        branchSelect.append(opt);
      }
      if (state.branch) branchSelect.value = state.branch;
    }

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
      if (tagPanel && tagToggleBtn) {
        tagPanel.hidden = true;
        tagToggleBtn.setAttribute("aria-expanded", "false");
      }
      render(true);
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

    const SCP_ID_RE = /^scp-(?:[a-z]{2,3}-)?\d+(?:-(?:jp|ko|fr|ru|cn|es|pl|cs|de|it|pt|pt-br|th|vn|zh|zh-tr|tr|id|ua|int|j|ex|arc|d|cu|v)){0,2}$/i;
    const NON_SCP_KINDS = new Set(["Tale", "Canon", "GoI", "共同制作", "Collaboration"]);
    const CJK_LOCALES = new Set(["ja", "ko", "zh-hans", "zh-hant"]);

    function isCanonicalScp(article) {
      const id = String(article.id || "").trim();
      return SCP_ID_RE.test(id) && !NON_SCP_KINDS.has(String(article.kind || ""));
    }

    function displayCode(article) {
      if (isCanonicalScp(article)) return String(article.id).trim().toUpperCase();
      return String(article.kind || "Tale");
    }

    function readingTime(chars) {
      const n = Number(chars || 0);
      if (!Number.isFinite(n) || n <= 0) return "";
      const cpm = CJK_LOCALES.has(locale) ? 550 : 1100;
      if (n < cpm) return locale === "ja" ? "1分未満" : "< 1 min";
      const mins = Math.max(1, Math.round(n / cpm));
      return locale === "ja" ? `約${mins}分` : `~${mins} min`;
    }

    function readingLengthLabel(chars) {
      const n = Number(chars || 0);
      if (!Number.isFinite(n) || n <= 0) return "";
      if (locale === "ja") {
        if (n < 5000) return "短編";
        if (n < 15000) return "中編";
        return "長編";
      }
      const cpm = CJK_LOCALES.has(locale) ? 550 : 1100;
      if (n < cpm) return "< 1m";
      return `${Math.max(1, Math.round(n / cpm))}m`;
    }

    function appBtnLabel() {
      if (locale === "ja") return "アプリで開く";
      if (locale === "ko") return "앱에서 열기";
      if (locale === "zh-hans" || locale === "zh-hant") return "App";
      return "App";
    }

    const NO_IMG_SVG = '<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="3" y="5" width="18" height="14" rx="2"/><circle cx="8.5" cy="10" r="1.5"/><path d="M21 16l-5-5-4 4-2-2-5 5"/></svg><span>NO IMAGE</span>';

    function buildThumbEl(article) {
      const wrap = document.createElement("a");
      wrap.className = "art-row-thumb-wrap";
      wrap.href = article.url;
      wrap.target = "_blank";
      wrap.rel = "noopener noreferrer";
      wrap.setAttribute("aria-hidden", "true");
      wrap.tabIndex = -1;
      const showEmpty = () => {
        wrap.classList.add("is-empty");
        wrap.innerHTML = NO_IMG_SVG;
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
        wrap.append(img);
      } else {
        showEmpty();
      }
      return wrap;
    }

    function articleCard(article) {
      const row = document.createElement("div");
      row.className = "art-row";
      row.dataset.articleId = article.id;

      const head = document.createElement("div");
      head.className = "art-row-head";

      const link = document.createElement("a");
      link.className = "art-row-link";
      link.href = article.url;
      link.target = "_blank";
      link.rel = "noopener noreferrer";

      // Line 1: Code + Length chip + Score chip (App Trifold style)
      const metaEl = document.createElement("div");
      metaEl.className = "art-row-top";
      const codeEl = document.createElement("span");
      codeEl.className = "art-row-code";
      codeEl.textContent = displayCode(article);
      metaEl.append(codeEl);

      const lenLbl = readingLengthLabel(article.characters);
      if (lenLbl) {
        const lenChip = document.createElement("span");
        lenChip.className = "art-chip";
        lenChip.textContent = lenLbl;
        metaEl.append(lenChip);
      }
      const sc = Number(article.score || 0);
      const scoreChip = document.createElement("span");
      scoreChip.className = "art-chip art-chip-score";
      scoreChip.textContent = `${sc > 0 ? "+" : ""}${sc.toLocaleString(numberLocale)}`;
      metaEl.append(scoreChip);

      // Line 2: Crisp sans-serif bold title
      const titleEl = document.createElement("b");
      titleEl.className = "art-row-title";
      titleEl.textContent = article.title;

      link.append(metaEl, titleEl);

      // Line 3: Color-coded Object Class badge + up to 3 tag chips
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

      head.append(link, buildThumbEl(article));
      row.append(head);

      // Full-width 2-line desc right below header
      const descText = article.desc || descMap[article.id] || "";
      if (descText) {
        const descEl = document.createElement("p");
        descEl.className = "art-row-desc";
        descEl.textContent = descText;
        row.append(descEl);
      }

      if (isAppleMobile()) {
        const foot = document.createElement("div");
        foot.className = "art-row-foot";
        const app = document.createElement("a");
        app.className = "art-row-app";
        app.href = appURL(article);
        app.textContent = appBtnLabel();
        app.addEventListener("click", event => openInstalledApp(event, article));
        foot.append(app);
        row.append(foot);
      }

      if (typeof SCPDocsExplainerLinks !== "undefined") {
        SCPDocsExplainerLinks.attachExplainers(row, article, locale);
      }

      return row;
    }

    function hydrateVisibleDescs() {
      if (!results) return;
      for (const row of results.querySelectorAll(".art-row[data-article-id]")) {
        const aid = row.dataset.articleId;
        const text = aid && descMap[aid];
        if (!text || row.querySelector(":scope > .art-row-desc")) continue;
        const descEl = document.createElement("p");
        descEl.className = "art-row-desc";
        descEl.textContent = text;
        const foot = row.querySelector(":scope > .art-row-foot");
        if (foot) row.insertBefore(descEl, foot);
        else row.append(descEl);
      }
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

    function hasActiveConditions() {
      return Boolean(
        state.query.trim()
        || state.branch
        || state.tag
        || state.kind
        || state.objectClass
        || state.length
        || state.minimumScore
        || state.mode
      );
    }

    function syncControls() {
      query.value = state.query;
      if (branchSelect) branchSelect.value = state.branch;
      kind.value = state.kind;
      objectClass.value = state.objectClass;
      length.value = state.length;
      minimumScore.value = String(state.minimumScore || "");
      sort.value = state.sort;
      for (const btn of quickSortButtons) {
        btn.setAttribute("aria-pressed", String(btn.dataset.quickSort === state.sort));
      }
      const detailFilterCount = [
        state.kind, state.objectClass, state.length,
        state.minimumScore ? "1" : "", state.tag,
        (state.sort === "shortest" || state.sort === "longest") ? state.sort : "",
      ].filter(Boolean).length;
      if (filterActiveBadge) {
        filterActiveBadge.hidden = detailFilterCount === 0;
        filterActiveBadge.textContent = detailFilterCount ? String(detailFilterCount) : "";
      }
      if (filterDrawerBtn) {
        filterDrawerBtn.classList.toggle("is-active", detailFilterCount > 0);
      }
      const active = hasActiveConditions();
      if (reset) reset.hidden = !(active || state.sort !== "relevance");
      if (modesBar) modesBar.hidden = active;
      if (tagToggleBtn) {
        tagToggleBtn.classList.toggle("is-active", Boolean(state.tag));
      }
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
        branch: branchSelect ? branchSelect.value : state.branch,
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

    async function loadDescs() {
      const descPath = catalogPath.replace(/discovery-([^/]+)\.json$/, "discovery-desc-$1.json");
      if (descPath === catalogPath) return;
      try {
        const res = await fetch(descPath, { cache: "default" });
        if (!res.ok) return;
        const data = await res.json();
        if (data && typeof data === "object") {
          descMap = data;
          hydrateVisibleDescs();
        }
      } catch (_) {
        // optional enhancement
      }
    }

    async function start() {
      try {
        const descPromise = loadDescs();
        const response = await fetch(catalogPath, { cache: "no-cache" });
        if (!response.ok) throw new Error(`HTTP ${response.status}`);
        const payload = await response.json();
        catalog = (Array.isArray(payload.articles) ? payload.articles : []).map(article => ({
          ...article,
          searchableText: SCPDocsSearch.searchableText(article),
        }));
        if (catalog.length === 0) throw new Error("empty catalog");
        populateBranches(payload.branchCounts);
        tags = SCPDocsSearch.tagDirectory(catalog);
        form.querySelectorAll("input, select, button").forEach(control => { control.disabled = false; });
        document.querySelectorAll(".tag-directory input, .tag-directory button").forEach(control => { control.disabled = false; });
        presetButtons.forEach(button => { button.disabled = false; });
        render();
        await descPromise;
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
    if (branchSelect) {
      branchSelect.addEventListener("change", () => {
        readControls();
        if (state.branch && !state.query.trim() && state.sort === "relevance") {
          state.sort = "number";
        }
        render(true);
      });
    }
    for (const btn of quickSortButtons) {
      btn.addEventListener("click", () => {
        const nextSort = btn.dataset.quickSort || "relevance";
        state.sort = state.sort === nextSort ? "relevance" : nextSort;
        state.page = 1;
        render(true);
      });
    }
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
    if (filterDrawerBtn && filterPanel) {
      filterDrawerBtn.addEventListener("click", () => {
        const nextOpen = filterPanel.hidden;
        filterPanel.hidden = !nextOpen;
        filterDrawerBtn.setAttribute("aria-expanded", String(nextOpen));
      });
    }
    if (tagToggleBtn && tagPanel) {
      tagToggleBtn.addEventListener("click", () => {
        const nextOpen = tagPanel.hidden;
        tagPanel.hidden = !nextOpen;
        tagToggleBtn.setAttribute("aria-expanded", String(nextOpen));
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
