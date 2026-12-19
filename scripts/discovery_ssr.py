"""Static SSR pre-renderer for initial discover*.html article cards (all 17 locales).

Renders 12 real, high-value SCP articles from assets/fresh-feed.json directly inside
#search-results so Googlebot and no-JS visitors immediately see substantive localized
content before discovery.js hydrates with the full catalog JSON.
"""
from __future__ import annotations

import json
from html import escape
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
FEED_PATH = ROOT / "assets" / "fresh-feed.json"

_FEED_CACHE: dict[str, Any] | None = None

OFFICIAL_LABELS: dict[str, str] = {
    "ja": "公式Wikiで読む ↗",
    "en": "Read on Official Wiki ↗",
    "fr": "Lire sur le Wiki officiel ↗",
    "ru": "Читать на официальном сайте ↗",
    "ko": "공식 위키에서 읽기 ↗",
    "es": "Leer en la Wiki oficial ↗",
    "pl": "Czytaj na oficjalnej Wiki ↗",
    "cs": "Číst na oficiální Wiki ↗",
    "de": "Im offiziellen Wiki lesen ↗",
    "it": "Leggi sulla Wiki ufficiale ↗",
    "pt-BR": "Ler na Wiki oficial ↗",
    "th": "อ่านบนวิกิทางการ ↗",
    "vi": "Đọc trên Wiki chính thức ↗",
    "zh-Hans": "在官方维基阅读 ↗",
    "zh-Hant": "在官方維基閱讀 ↗",
    "tr": "Resmi Wiki'de oku ↗",
    "id": "Baca di Wiki Resmi ↗",
}


def _load_feed() -> dict[str, Any]:
    global _FEED_CACHE
    if _FEED_CACHE is None:
        if FEED_PATH.exists():
            _FEED_CACHE = json.loads(FEED_PATH.read_text(encoding="utf-8"))
        else:
            _FEED_CACHE = {}
    return _FEED_CACHE


def render_discover_ssr_cards(lang: str, *, limit: int = 12) -> str:
    from fresh_feed_ui import _explainer_links_html

    feed = _load_feed()
    locale_data = feed.get("locales", {}).get(lang) or {}
    buckets = [
        locale_data.get("trending") or [],
        locale_data.get("daily") or [],
        (locale_data.get("newByBranch") or {}).get("local") or [],
        locale_data.get("new") or [],
    ]
    seen: set[str] = set()
    picks: list[dict[str, Any]] = []
    for bucket in buckets:
        for item in bucket:
            url = str(item.get("url") or "")
            if not url or url in seen:
                continue
            seen.add(url)
            picks.append(item)
            if len(picks) >= limit:
                break
        if len(picks) >= limit:
            break

    if not picks:
        return ""

    f = escape
    read_label = OFFICIAL_LABELS.get(lang, OFFICIAL_LABELS["en"])
    cards: list[str] = []
    for item in picks:
        art_id = str(item.get("id") or "")
        title = str(item.get("title") or art_id)
        url = str(item.get("url") or "")
        kind = str(item.get("kind") or "SCP")
        obj_class = str(item.get("objectClass") or "")
        score = int(item.get("score") or 0)
        meta_parts = [kind]
        if obj_class:
            meta_parts.append(obj_class)
        meta_parts.append(f"Wiki {'+' if score > 0 else ''}{score}")
        tags = [str(t) for t in (item.get("tags") or [])[:5]]
        tags_html = "".join(f"<span>{f(t)}</span>" for t in tags)
        explainer_html = _explainer_links_html(item, lang)
        cards.append(
            f"""          <article class="search-result-card">
            <div class="search-result-heading">
              <p class="discovery-file">{f(art_id)}</p>
              <p class="discovery-meta">{f(" · ".join(meta_parts))}</p>
            </div>
            <h3><a href="{f(url)}" target="_blank" rel="noopener noreferrer">{f(title)}</a></h3>
            <div class="discovery-tags">{tags_html}</div>
            <div class="discovery-actions">
              <a class="pill" href="{f(url)}" target="_blank" rel="noopener noreferrer">{f(read_label)}</a>
            </div>
            {explainer_html}
          </article>"""
        )
    return "\n".join(cards)
