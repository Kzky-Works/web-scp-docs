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
    from fresh_feed_ui import _explainer_links_html, _length_chip_label, _tags_row_html, _thumb_html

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

    import re
    scp_re = re.compile(r"^scp-(?:[a-z]{2,3}-)?\d+(?:-[a-z0-9]+)*$", re.I)
    f = escape
    cards: list[str] = []
    for item in picks:
        art_id = str(item.get("id") or "")
        title = str(item.get("title") or art_id)
        url = str(item.get("url") or "")
        kind = str(item.get("kind") or "SCP")
        score = int(item.get("score") or 0)
        is_scp = bool(scp_re.match(art_id))
        code_label = art_id.upper() if is_scp else kind
        top_chips = [f'<span class="art-row-code">{f(code_label)}</span>']
        len_lbl = _length_chip_label(int(item.get("characters") or 0), lang)
        if len_lbl:
            top_chips.append(f'<span class="art-chip">{f(len_lbl)}</span>')
        top_chips.append(f'<span class="art-chip art-chip-score">{"+" if score > 0 else ""}{score}</span>')
        tags_html = _tags_row_html(item)
        thumb = _thumb_html(url, item.get("img"))
        desc_html = f'\n            <p class="art-row-desc">{f(str(item["desc"]))}</p>' if item.get("desc") else ""
        exp_bar = _explainer_links_html(item, lang)
        foot_html = f'\n            <div class="art-row-foot">{exp_bar}</div>' if exp_bar else ""
        cards.append(
            f"""          <div class="art-row">
            <div class="art-row-head">
              <a class="art-row-link" href="{f(url)}" target="_blank" rel="noopener noreferrer">
                <div class="art-row-top">{"".join(top_chips)}</div>
                <b class="art-row-title">{f(title)}</b>{tags_html}
              </a>
              {thumb}
            </div>{desc_html}{foot_html}
          </div>"""
        )
    return "\n".join(cards)
