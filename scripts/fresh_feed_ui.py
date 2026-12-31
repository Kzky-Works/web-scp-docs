"""Localized 3-tab Fresh SCP Feed section renderer for all 17 home pages."""
from __future__ import annotations

import json
import re
from html import escape
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
FEED_PATH = ROOT / "assets" / "fresh-feed.json"
EXPLAINER_INDEX_PATH = ROOT / "assets" / "explainer-index.json"

BRANCH_LABELS: dict[str, tuple[str, str, str]] = {
    "en": ("EN Main", "JP Branch (SCP-JP)", "Other Overseas"),
    "ja": ("日本支部 (SCP-JP)", "英語本家 (EN)", "その他海外"),
    "fr": ("Branche FR", "Branche EN", "Autres branches"),
    "ru": ("Филиал RU", "Английский (EN)", "Другие филиалы"),
    "ko": ("한국 지부 (KO)", "영어 본부 (EN)", "기타 해외"),
    "es": ("Rama ES", "Rama EN", "Otras ramas"),
    "pl": ("Filia PL", "Filia EN", "Inne filie"),
    "cs": ("Větev CS", "Anglická (EN)", "Ostatní větve"),
    "de": ("DE-Zweig", "EN-Hauptzweig", "Weitere Zweige"),
    "it": ("Branca IT", "Branca EN", "Altre branche"),
    "pt-BR": ("Filial PT", "Filial EN", "Outras filiais"),
    "th": ("สาขา TH", "สาขาหลัก EN", "สาขาต่างประเทศอื่น"),
    "vi": ("Nhánh VN", "Nhánh chính EN", "Các nhánh khác"),
    "zh-Hans": ("中文分部 (CN)", "英文主站 (EN)", "其他海外分部"),
    "zh-Hant": ("繁中分部 (ZH)", "英文主站 (EN)", "其他海外分部"),
    "tr": ("TR Şubesi", "EN Ana Şube", "Diğer Şubeler"),
    "id": ("Cabang ID", "Cabang Utama EN", "Cabang Lainnya"),
}

_EXPLAINER_CACHE: dict[str, dict[str, Any]] | None = None


def _load_explainer_entries() -> dict[str, dict[str, Any]]:
    global _EXPLAINER_CACHE
    if _EXPLAINER_CACHE is not None:
        return _EXPLAINER_CACHE
    if not EXPLAINER_INDEX_PATH.exists():
        _EXPLAINER_CACHE = {}
        return _EXPLAINER_CACHE
    data = json.loads(EXPLAINER_INDEX_PATH.read_text(encoding="utf-8"))
    _EXPLAINER_CACHE = data.get("entries", {})
    return _EXPLAINER_CACHE

UI_STRINGS: dict[str, dict[str, str]] = {
    "en": {
        "kicker": "DAILY ARCHIVE FEED",
        "title": "New & Trending SCPs",
        "lede": "Updated automatically every day from the public SCP catalog — discover newly posted articles, rising favorites, and today's rotated picks.",
        "tab_new": "New Arrivals",
        "tab_trending": "Trending",
        "tab_daily": "Today's Pick",
        "open_app": "Open in SCP Docs",
        "read_wiki": "Official Wiki",
        "more_link": "Browse all newest →",
        "more_href": "discover.html?sort=newest",
        "rss_href": "feed.xml",
        "rss_label": "RSS",
        "daily_note": "Rotates daily from highly rated catalog picks",
    },
    "ja": {
        "kicker": "DAILY ARCHIVE FEED · 毎朝自動更新",
        "title": "新着・話題のSCP",
        "lede": "SCP-JP・翻訳SCP・SCP-INTの公開カタログから毎日自動更新。新着記事、最近評価が伸びている話題作、日替わりピックアップをすぐチェックできます。",
        "tab_new": "新着",
        "tab_trending": "話題",
        "tab_daily": "ピックアップ",
        "open_app": "SCP Docsで開く",
        "read_wiki": "公式Wikiで読む",
        "more_link": "新着をすべて見る →",
        "more_href": "discover-ja.html?sort=newest",
        "rss_href": "feed-ja.xml",
        "rss_label": "RSS",
        "daily_note": "高評価カタログから毎日自動で入れ替わります",
    },
    "fr": {
        "kicker": "FLUX QUOTIDIEN",
        "title": "SCP récents et tendances",
        "lede": "Mis à jour automatiquement chaque jour : nouvelles publications, articles populaires récents et sélections du jour.",
        "tab_new": "Nouveautés",
        "tab_trending": "Tendances",
        "tab_daily": "Sélection du jour",
        "open_app": "Ouvrir dans SCP Docs",
        "read_wiki": "Wiki officiel",
        "more_link": "Voir les collections →",
        "more_href": "discover-fr.html?sort=newest",
        "daily_note": "Renouvelé chaque jour automatiquement",
    },
    "ru": {
        "kicker": "ЕЖЕДНЕВНАЯ ЛЕНТА",
        "title": "Новые и популярные SCP",
        "lede": "Обновляется автоматически каждый день: свежие статьи, набирающие рейтинг работы и ежедневная подборка.",
        "tab_new": "Новинки",
        "tab_trending": "В тренде",
        "tab_daily": "Выбор дня",
        "open_app": "Открыть в SCP Docs",
        "read_wiki": "Официальная вики",
        "more_link": "Подборки по темам →",
        "more_href": "discover-ru.html?sort=newest",
        "daily_note": "Обновляется каждый день автоматически",
    },
    "ko": {
        "kicker": "DAILY ARCHIVE FEED · 매일 자동 업데이트",
        "title": "신작 · 화제의 SCP",
        "lede": "공개 SCP 카탈로그에서 매일 자동 업데이트됩니다. 새로 올라온 문서, 최근 주목받는 작품, 오늘의 추천을 바로 확인하세요.",
        "tab_new": "신작 SCP",
        "tab_trending": "최근 화제",
        "tab_daily": "오늘의 픽",
        "open_app": "SCP Docs에서 열기",
        "read_wiki": "공식 위키",
        "more_link": "테마별 추천 보기 →",
        "more_href": "discover-ko.html?sort=newest",
        "daily_note": "매일 자동으로 새로운 추천이 바뀝니다",
    },
    "es": {
        "kicker": "BOLETÍN DIARIO",
        "title": "SCP recientes y destacados",
        "lede": "Actualizado automáticamente cada día: nuevas publicaciones, artículos en tendencia y selecciones del día.",
        "tab_new": "Recientes",
        "tab_trending": "Tendencias",
        "tab_daily": "Selección de hoy",
        "open_app": "Abrir en SCP Docs",
        "read_wiki": "Wiki oficial",
        "more_link": "Explorar colecciones →",
        "more_href": "discover-es.html?sort=newest",
        "daily_note": "Se renueva automáticamente cada día",
    },
    "pl": {
        "kicker": "CODZIENNY PRZEGLĄD",
        "title": "Nowe i popularne SCP",
        "lede": "Aktualizowane automatycznie każdego dnia: nowe artykuły, zyskujące oceny teksty i codzienny wybór redakcyjny.",
        "tab_new": "Nowości",
        "tab_trending": "Na czasie",
        "tab_daily": "Wybór dnia",
        "open_app": "Otwórz w SCP Docs",
        "read_wiki": "Oficjalna wiki",
        "more_link": "Zobacz kolekcje →",
        "more_href": "discover-pl.html?sort=newest",
        "daily_note": "Zmienia się automatycznie każdego dnia",
    },
    "cs": {
        "kicker": "DENNÍ PŘEHLED",
        "title": "Nové a oblíbené SCP",
        "lede": "Automaticky aktualizováno každý den: nové články, rostoucí tipy a dnešní výběr.",
        "tab_new": "Novinky",
        "tab_trending": "Trendy",
        "tab_daily": "Výběr dne",
        "open_app": "Otevřít v SCP Docs",
        "read_wiki": "Oficiální wiki",
        "more_link": "Tematické výběry →",
        "more_href": "discover-cs.html?sort=newest",
        "daily_note": "Každý den se automaticky obměňuje",
    },
    "de": {
        "kicker": "TÄGLICHER ARCHIV-FEED",
        "title": "Neue & angesagte SCPs",
        "lede": "Täglich automatisch aktualisiert: neue Einträge, beliebte aktuelle Artikel und die Auswahl des Tages.",
        "tab_new": "Neuheiten",
        "tab_trending": "Angesagt",
        "tab_daily": "Tagesauswahl",
        "open_app": "In SCP Docs öffnen",
        "read_wiki": "Offizielles Wiki",
        "more_link": "Sammlungen ansehen →",
        "more_href": "discover-de.html?sort=newest",
        "daily_note": "Wechselt täglich automatisch",
    },
    "it": {
        "kicker": "FEED GIORNALIERO",
        "title": "SCP recenti e di tendenza",
        "lede": "Aggiornato automaticamente ogni giorno: nuovi articoli, storie in crescita e selezioni del giorno.",
        "tab_new": "Novità",
        "tab_trending": "Di tendenza",
        "tab_daily": "Scelta del giorno",
        "open_app": "Apri in SCP Docs",
        "read_wiki": "Wiki ufficiale",
        "more_link": "Esplora raccolte →",
        "more_href": "discover-it.html?sort=newest",
        "daily_note": "Si aggiorna automaticamente ogni giorno",
    },
    "pt-BR": {
        "kicker": "FEED DIÁRIO DO ARQUIVO",
        "title": "SCPs novos e em alta",
        "lede": "Atualizado automaticamente todos os dias: novidades, artigos em destaque recente e escolhas do dia.",
        "tab_new": "Novidades",
        "tab_trending": "Em alta",
        "tab_daily": "Destaque do dia",
        "open_app": "Abrir no SCP Docs",
        "read_wiki": "Wiki oficial",
        "more_link": "Ver coleções →",
        "more_href": "discover-pt-br.html?sort=newest",
        "daily_note": "Muda automaticamente todos os dias",
    },
    "th": {
        "kicker": "อัปเดตรายวัน",
        "title": "SCP มาใหม่และกำลังมาแรง",
        "lede": "อัปเดตอัตโนมัติทุกวันจากแค็ตตาล็อก SCP: บทความใหม่ ผลงานยอดนิยมล่าสุด และบทความแนะนำประจำวัน",
        "tab_new": "มาใหม่",
        "tab_trending": "กำลังมาแรง",
        "tab_daily": "แนะนำวันนี้",
        "open_app": "เปิดใน SCP Docs",
        "read_wiki": "วิกิทางการ",
        "more_link": "ดูคอลเลกชันทั้งหมด →",
        "more_href": "discover-th.html?sort=newest",
        "daily_note": "เปลี่ยนรายการแนะนำอัตโนมัติทุกวัน",
    },
    "vi": {
        "kicker": "CẬP NHẬT HẰNG NGÀY",
        "title": "SCP mới & nổi bật",
        "lede": "Tự động cập nhật mỗi ngày từ danh mục SCP: bài viết mới, tác phẩm được đánh giá cao gần đây và gợi ý hôm nay.",
        "tab_new": "Mới nhất",
        "tab_trending": "Nổi bật",
        "tab_daily": "Gợi ý hôm nay",
        "open_app": "Mở trong SCP Docs",
        "read_wiki": "Wiki chính thức",
        "more_link": "Xem tuyển tập →",
        "more_href": "discover-vi.html?sort=newest",
        "daily_note": "Tự động xoay vòng mỗi ngày",
    },
    "zh-Hans": {
        "kicker": "每日档案动态",
        "title": "最新与热门 SCP",
        "lede": "每日从公开目录自动更新：最新发布的条目、近期高分佳作与每日精选推荐。",
        "tab_new": "最新发布",
        "tab_trending": "近期热门",
        "tab_daily": "今日精选",
        "open_app": "在 SCP Docs 中打开",
        "read_wiki": "官方维基",
        "more_link": "浏览主题选集 →",
        "more_href": "discover-zh-hans.html?sort=newest",
        "daily_note": "每日自动轮换高分推荐",
    },
    "zh-Hant": {
        "kicker": "每日檔案動態",
        "title": "最新與熱門 SCP",
        "lede": "每日從公開目錄自動更新：最新發布條目、近期高分作品與今日精選推薦。",
        "tab_new": "最新發布",
        "tab_trending": "近期熱門",
        "tab_daily": "今日精選",
        "open_app": "在 SCP Docs 開啟",
        "read_wiki": "官方維基",
        "more_link": "瀏覽主題選集 →",
        "more_href": "discover-zh-hant.html?sort=newest",
        "daily_note": "每日自動輪替高分推薦",
    },
    "tr": {
        "kicker": "GÜNLÜK ARŞİV AKIŞI",
        "title": "Yeni ve Öne Çıkan SCP'ler",
        "lede": "Her gün otomatik olarak güncellenir: yeni eklenenler, son dönemde yükselenler ve günün seçkisi.",
        "tab_new": "Yeni Eklenenler",
        "tab_trending": "Öne Çıkanlar",
        "tab_daily": "Günün Seçkisi",
        "open_app": "SCP Docs'ta aç",
        "read_wiki": "Resmi Wiki",
        "more_link": "Koleksiyonlara göz at →",
        "more_href": "discover-tr.html?sort=newest",
        "daily_note": "Her gün otomatik olarak yenilenir",
    },
    "id": {
        "kicker": "PEMBARUAN ARSIP HARIAN",
        "title": "SCP Baru & Populer",
        "lede": "Diperbarui otomatis setiap hari dari katalog publik: artikel terbaru, pilihan populer terkini, dan rekomendasi hari ini.",
        "tab_new": "Terbaru",
        "tab_trending": "Populer",
        "tab_daily": "Pilihan Hari Ini",
        "open_app": "Buka di SCP Docs",
        "read_wiki": "Wiki Resmi",
        "more_link": "Lihat koleksi →",
        "more_href": "discover-id.html?sort=newest",
        "daily_note": "Berganti otomatis setiap hari",
    },
}


def _load_feed() -> dict[str, Any]:
    if not FEED_PATH.exists():
        return {"updatedDate": "", "locales": {}}
    return json.loads(FEED_PATH.read_text(encoding="utf-8"))


def _append_curated(links: list[tuple[str, str]], record: dict[str, Any], allowed_langs: set[str]) -> None:
    curated = record.get("curated")
    if not isinstance(curated, list):
        return
    for item in curated:
        if not isinstance(item, dict):
            continue
        url = str(item.get("url", ""))
        label = str(item.get("label", ""))
        item_lang = str(item.get("lang", "")).lower()
        if url.startswith("https://") and label and item_lang in allowed_langs:
            links.append((label, url))


def _explainer_links_html(item: dict[str, Any], lang: str) -> str:
    if lang not in {"ja", "en", "ko", "zh-Hans", "zh-Hant", "de", "it", "fr", "ru", "pl", "cs", "tr", "vi"}:
        return ""
    raw_id = str(item.get("id", "")).strip().lower()
    record = _load_explainer_entries().get(raw_id)
    if not record:
        return ""
    f = escape
    links: list[tuple[str, str]] = []
    if lang == "ja":
        if record.get("aniwota"):
            links.append(("アニヲタWiki", record["aniwota"]))
        if record.get("pixiv"):
            links.append(("ピクシブ百科事典", record["pixiv"]))
        if record.get("nicopedia"):
            links.append(("ニコニコ大百科", record["nicopedia"]))
        if record.get("yt_404studio"):
            links.append(("404studio (YouTube)", record["yt_404studio"]))
        if record.get("yt_sally"):
            links.append(("サリーの部屋 (YouTube)", record["yt_sally"]))
        _append_curated(links, record, {"ja"})
        label = "解説:"
    elif lang == "en":
        if record.get("scpdeclassified"):
            links.append(("r/SCPDeclassified", record["scpdeclassified"]))
        if record.get("yt_exploring"):
            links.append(("The Exploring Series (YouTube)", record["yt_exploring"]))
        if record.get("yt_volgun"):
            links.append(("The Volgun (YouTube)", record["yt_volgun"]))
        if record.get("yt_site42"):
            links.append(("Site-42 (YouTube)", record["yt_site42"]))
        _append_curated(links, record, {"en"})
        label = "Explainer:"
    elif lang == "ko":
        if record.get("namuwiki"):
            links.append(("나무위키", record["namuwiki"]))
        _append_curated(links, record, {"ko"})
        label = "해설:"
    elif lang in {"zh-Hans", "zh-Hant"}:
        if record.get("moegirl"):
            links.append(("萌娘百科", record["moegirl"]))
        _append_curated(links, record, {"zh", lang.lower()})
        label = "解說:" if lang == "zh-Hant" else "解说:"
    elif lang == "de":
        if record.get("yt_de_official"):
            links.append(("SCP Foundation DE (YouTube)", record["yt_de_official"]))
        _append_curated(links, record, {"de"})
        label = "Erklärung / Audio:"
    elif lang == "it":
        if record.get("yt_it_ferdinand"):
            links.append(("Dr. D. Ferdinand (YouTube)", record["yt_it_ferdinand"]))
        _append_curated(links, record, {"it"})
        label = "Spiegazione:"
    elif lang == "fr":
        if record.get("yt_fr_archives"):
            links.append(("Archives Fondation SCP (YouTube)", record["yt_fr_archives"]))
        _append_curated(links, record, {"fr"})
        label = "Audio / Explication:"
    elif lang == "ru":
        if record.get("yt_ru_protocols"):
            links.append(("Протоколы SCP (YouTube)", record["yt_ru_protocols"]))
        _append_curated(links, record, {"ru"})
        label = "Разбор:"
    elif lang == "pl":
        if record.get("yt_pl_piofli"):
            links.append(("piofli (YouTube)", record["yt_pl_piofli"]))
        _append_curated(links, record, {"pl"})
        label = "Omówienie:"
    elif lang == "cs":
        if record.get("yt_cs_archivy"):
            links.append(("Nadační Archivy (YouTube)", record["yt_cs_archivy"]))
        _append_curated(links, record, {"cs"})
        label = "Záznam / Audio:"
    elif lang == "tr":
        if record.get("yt_tr_scptr"):
            links.append(("SCP Türkiye (YouTube)", record["yt_tr_scptr"]))
        _append_curated(links, record, {"tr"})
        label = "Açıklama:"
    else:
        if record.get("yt_vn_official"):
            links.append(("SCP Foundation Vietnam (YouTube)", record["yt_vn_official"]))
        _append_curated(links, record, {"vi"})
        label = "Giải thích:"
    if not links:
        return ""
    link_tags = "".join(
        f'<a href="{f(url)}" target="_blank" rel="noopener noreferrer">{f(name)} ↗</a>'
        for name, url in links
    )
    short_map = {
        "ja": "解説", "ko": "해설", "zh-Hans": "解说", "zh-Hant": "解說",
        "de": "Erklärung", "it": "Spiegazione", "fr": "Explication", "ru": "Разбор",
        "pl": "Omówienie", "cs": "Rozbor", "tr": "Açıklama", "vi": "Giải thích",
    }
    short_lbl = short_map.get(lang, "Explainers")
    return f'<div class="explainer-links art-row-exp-bar"><span class="art-row-exp-label">{short_lbl}</span>{link_tags}</div>'


def _explainer_parts_html(item: dict[str, Any], lang: str) -> tuple[str, str]:
    bar = _explainer_links_html(item, lang)
    return "", bar


def _format_short_date(raw_date: str, lang: str, *, current_year: int) -> str:
    m = re.match(r"^(\d{4})-(\d{2})-(\d{2})$", raw_date.strip())
    if not m:
        return raw_date
    year, month, day = int(m.group(1)), int(m.group(2)), int(m.group(3))
    same_year = year == current_year
    if lang in {"ja", "zh-Hans", "zh-Hant", "ko"}:
        return f"{month}/{day}" if same_year else f"{year}/{month}/{day}"
    if lang == "en":
        return f"{month}/{day}" if same_year else f"{month}/{day}/{year}"
    if lang in {"de", "ru", "pl", "cs", "tr"}:
        return f"{day}.{month}." if same_year else f"{day}.{month}.{year}"
    return f"{day}/{month}" if same_year else f"{day}/{month}/{year}"


NO_IMG_SVG = (
    '<svg viewBox="0 0 24 24" aria-hidden="true">'
    '<rect x="3" y="5" width="18" height="14" rx="2"/>'
    '<circle cx="8.5" cy="10" r="1.5"/>'
    '<path d="M21 16l-5-5-4 4-2-2-5 5"/></svg><span>NO IMAGE</span>'
)


def _length_chip_label(chars: int, lang: str) -> str:
    if chars <= 0:
        return ""
    if lang == "ja":
        if chars < 5000:
            return "短編"
        if chars < 15000:
            return "中編"
        return "長編"
    cpm = 550 if lang.lower() in {"ja", "ko", "zh-hans", "zh-hant"} else 1100
    if chars < cpm:
        return "< 1m"
    return f"{max(1, round(chars / cpm))}m"


def _thumb_html(url: str, img_url: str | None) -> str:
    f = escape
    if img_url:
        return (
            f'<a class="art-row-thumb-wrap" href="{f(url)}" target="_blank" rel="noopener noreferrer" aria-hidden="true" tabindex="-1">'
            f'<img class="art-row-thumb" src="{f(img_url)}" alt="" loading="lazy" decoding="async" referrerpolicy="no-referrer" /></a>'
        )
    return (
        f'<a class="art-row-thumb-wrap is-empty" href="{f(url)}" target="_blank" rel="noopener noreferrer" aria-hidden="true" tabindex="-1">'
        f'{NO_IMG_SVG}</a>'
    )


def _tags_row_html(item: dict[str, Any]) -> str:
    f = escape
    oc_raw = str(item.get("objectClass") or "").strip().lower()
    aid_low = str(item.get("id") or "").strip().lower()
    raw_tags = [str(t).strip() for t in (item.get("tags") or []) if isinstance(t, str) and str(t).strip()]
    visible_tags = [t for t in raw_tags if t.lower() != oc_raw and t.lower() != aid_low][:3]
    if not oc_raw and not visible_tags:
        return ""
    chips: list[str] = []
    if oc_raw:
        oc_cls = re.sub(r"[^a-z-]", "", oc_raw)
        oc_disp = "Esoteric" if oc_raw == "esoteric-class" else oc_raw.capitalize()
        chips.append(f'<span class="art-oc-badge oc-{oc_cls}">{f(oc_disp)}</span>')
    for t in visible_tags:
        chips.append(f'<span class="art-chip art-chip-tag">{f(t)}</span>')
    return f'\n                  <div class="art-row-tags">{"".join(chips)}</div>'


def _render_card(item: dict[str, Any], ui: dict[str, str], lang: str, *, is_daily: bool = False, current_year: int = 2026) -> str:
    f = escape
    raw_id = str(item.get("id") or "")
    code = str(item.get("code") or raw_id).upper()
    title = str(item.get("title") or code)
    is_scp = bool(re.match(r"^scp-(?:[a-z]{2,3}-)?\d+(?:-[a-z0-9]+)*$", raw_id, re.I))
    code_label = code if is_scp else str(item.get("kind") or "Tale")

    top_chips = [f'<span class="art-row-code">{f(code_label)}</span>']
    len_lbl = _length_chip_label(int(item.get("characters") or 0), lang)
    if len_lbl:
        top_chips.append(f'<span class="art-chip">{f(len_lbl)}</span>')
    if item.get("score") is not None:
        sc = int(item["score"])
        top_chips.append(f'<span class="art-chip art-chip-score">{"+" if sc > 0 else ""}{sc}</span>')
    if item.get("date") and not is_daily:
        d_str = _format_short_date(str(item["date"]), lang, current_year=current_year)
        top_chips.append(f'<span class="art-chip">{f(d_str)}</span>')

    tags_html = _tags_row_html(item)
    thumb = _thumb_html(str(item["url"]), item.get("img"))
    desc_html = (
        f'\n              <p class="art-row-desc">{f(str(item["desc"]))}</p>'
        if item.get("desc") else ""
    )
    exp_bar = _explainer_links_html(item, lang)
    app_short = "アプリで開く" if lang == "ja" else ("앱에서 열기" if lang == "ko" else "App")

    return f"""            <div class="art-row fresh-row{' fresh-row-daily' if is_daily else ''}">
              <div class="art-row-head">
                <a class="art-row-link" href="{f(item['url'])}" target="_blank" rel="noopener noreferrer">
                  <div class="art-row-top">{"".join(top_chips)}</div>
                  <b class="art-row-title">{f(title)}</b>{tags_html}
                </a>
                {thumb}
              </div>{desc_html}
              <div class="art-row-foot">{exp_bar}<a class="art-row-app" href="{f(item['openUrl'])}">{app_short}</a></div>
            </div>"""


def render_fresh_feed_section(lang: str) -> str:
    feed_doc = _load_feed()
    locale_data = feed_doc.get("locales", {}).get(lang)
    if not locale_data:
        return ""
    ui = UI_STRINGS.get(lang, UI_STRINGS["en"])
    f = escape
    updated = str(feed_doc.get("updatedDate") or "")
    current_year = int(updated[:4]) if len(updated) >= 4 and updated[:4].isdigit() else 2026

    by_branch = locale_data.get("newByBranch") or {}
    local_cards = "\n".join(_render_card(item, ui, lang, current_year=current_year) for item in (by_branch.get("local") or locale_data.get("new", []))[:5])
    en_cards = "\n".join(_render_card(item, ui, lang, current_year=current_year) for item in (by_branch.get("en_main") or [])[:5])
    other_cards = "\n".join(_render_card(item, ui, lang, current_year=current_year) for item in (by_branch.get("other") or [])[:5])
    b_local, b_en, b_other = BRANCH_LABELS.get(lang, BRANCH_LABELS["en"])

    trend_cards = "\n".join(_render_card(item, ui, lang, current_year=current_year) for item in (locale_data.get("trending") or [])[:5])
    daily_cards = "\n".join(_render_card(item, ui, lang, is_daily=True, current_year=current_year) for item in (locale_data.get("daily") or [])[:3])

    branch_aria = "支部" if lang == "ja" else "Branch"

    return f"""      <section class="fresh-feed-section" aria-labelledby="fresh-feed-title">
        <div class="hh">
          <h2 id="fresh-feed-title">{f(ui['title'])}</h2>
          <select id="fresh-branch-select" class="fresh-branch-select" aria-label="{branch_aria}">
            <option value="local">{f(b_local)}</option>
            <option value="en_main">{f(b_en)}</option>
            <option value="other">{f(b_other)}</option>
          </select>
        </div>
        <div class="seg" role="tablist" aria-label="{f(ui['title'])}">
          <button type="button" role="tab" id="fresh-tab-new" aria-selected="true" aria-controls="fresh-panel-new" data-fresh-tab="new">{f(ui['tab_new'])}</button>
          <button type="button" role="tab" id="fresh-tab-trending" aria-selected="false" aria-controls="fresh-panel-trending" data-fresh-tab="trending" tabindex="-1">{f(ui['tab_trending'])}</button>
          <button type="button" role="tab" id="fresh-tab-daily" aria-selected="false" aria-controls="fresh-panel-daily" data-fresh-tab="daily" tabindex="-1">{f(ui['tab_daily'])}</button>
        </div>
        <div id="fresh-panel-new" class="fresh-panel" role="tabpanel" aria-labelledby="fresh-tab-new" data-fresh-panel="new">
          <div id="fresh-branch-panel-local" class="art-rows fresh-branch-panel" data-fresh-branch-panel="local">
{local_cards}
          </div>
          <div id="fresh-branch-panel-en" class="art-rows fresh-branch-panel" data-fresh-branch-panel="en_main" hidden>
{en_cards}
          </div>
          <div id="fresh-branch-panel-other" class="art-rows fresh-branch-panel" data-fresh-branch-panel="other" hidden>
{other_cards}
          </div>
        </div>
        <div id="fresh-panel-trending" class="fresh-panel" role="tabpanel" aria-labelledby="fresh-tab-trending" data-fresh-panel="trending" hidden>
          <div class="art-rows">
{trend_cards}
          </div>
        </div>
        <div id="fresh-panel-daily" class="fresh-panel" role="tabpanel" aria-labelledby="fresh-tab-daily" data-fresh-panel="daily" hidden>
          <div class="art-rows">
{daily_cards}
          </div>
        </div>
        <a class="more" href="{f(ui['more_href'])}">{f(ui['more_link'])}</a>
      </section>"""
