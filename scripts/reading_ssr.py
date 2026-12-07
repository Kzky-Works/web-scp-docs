"""Static HTML (SSR) pre-renderer for all 17 localized reading*.html pages.

Pre-renders the theme list, initial theme's curated articles (including direct
explainer links), and source references directly into static HTML so search
engines and no-JS readers see the full curated content immediately while
assets/reading-lists.js seamlessly hydrates interactive tab switching.
"""
from __future__ import annotations

import json
from html import escape
from pathlib import Path
from typing import Any

from fresh_feed_ui import _explainer_links_html

ROOT = Path(__file__).resolve().parents[1]
_JA_CATALOG_CACHE: dict[str, dict[str, Any]] | None = None


def _ja_catalog_by_id() -> dict[str, dict[str, Any]]:
    global _JA_CATALOG_CACHE
    if _JA_CATALOG_CACHE is None:
        path = ROOT / "assets" / "discovery-ja.json"
        if path.exists():
            data = json.loads(path.read_text(encoding="utf-8"))
            _JA_CATALOG_CACHE = {a["id"]: a for a in data.get("articles", []) if a.get("id")}
        else:
            _JA_CATALOG_CACHE = {}
    return _JA_CATALOG_CACHE


def _format_detail(article: dict[str, Any], ui: dict[str, Any]) -> str:
    kind_labels = ui.get("kind_labels") or {}
    kind = kind_labels.get(article.get("kindKey")) or article.get("kind") or article.get("kindKey") or ""
    parts = [str(kind)] if kind else []
    if article.get("objectClass"):
        parts.append(str(article["objectClass"]))
    chars = article.get("characters")
    if chars:
        parts.append(f"{int(chars):,} {ui['character_word']}")
    score = int(article.get("score") or 0)
    parts.append(f"Wiki {'+' if score > 0 else ''}{score}")
    return " · ".join(parts)


def render_reading_ssr(lang: str, asset_locale: str, *, fallback_loading: str) -> dict[str, Any]:
    path = ROOT / "assets" / f"recommendations-{asset_locale}.json"
    if not path.exists():
        return {
            "themes": [],
            "total": "—",
            "buttons_html": "",
            "panel_html": f'<p id="reading-list-status" class="reading-list-status" role="status">{escape(fallback_loading)}</p>',
            "references_html": "",
        }

    payload = json.loads(path.read_text(encoding="utf-8"))
    themes: list[dict[str, Any]] = payload.get("themes") or []
    if not themes:
        return {
            "themes": [],
            "total": "—",
            "buttons_html": "",
            "panel_html": f'<p id="reading-list-status" class="reading-list-status" role="status">{escape(fallback_loading)}</p>',
            "references_html": "",
        }

    raw_ui = payload.get("ui") or {}
    ui = {
        "article_word": raw_ui.get("article_word") or ("記事" if lang == "ja" else "articles"),
        "character_word": raw_ui.get("character_word") or ("文字" if lang == "ja" else "chars"),
        "kind_labels": raw_ui.get("kind_labels") or {},
    }

    if isinstance(payload.get("articles"), list) and payload["articles"]:
        by_id = {a["id"]: a for a in payload["articles"] if a.get("id")}
    else:
        by_id = _ja_catalog_by_id()

    f = escape
    buttons: list[str] = []
    for idx, theme in enumerate(themes):
        pressed = "true" if idx == 0 else "false"
        count = len(theme.get("articleIds") or [])
        buttons.append(
            f'          <button type="button" data-reading-theme="{f(str(theme["id"]))}" aria-pressed="{pressed}">'
            f'<strong>{f(str(theme["label"]))}</strong>'
            f'<span>{count:,} {f(ui["article_word"])}</span></button>'
        )

    first = themes[0]
    notes_map = first.get("articleNotes") or {}
    resolved = [by_id[aid] for aid in (first.get("articleIds") or []) if aid in by_id]

    rows: list[str] = []
    for idx, article in enumerate(resolved, start=1):
        aid = str(article["id"])
        note = notes_map.get(aid)
        note_html = ""
        if isinstance(note, dict) and note.get("reason"):
            note_html = (
                f'\n                <p>{f(str(note["reason"]))}</p>'
                f'\n                <p class="reading-list-meta">'
                f'<a href="{f(str(note.get("originalUrl", "")))}" target="_blank" rel="noopener noreferrer">原作: {f(str(note.get("author", "")))}</a>'
                f' · <a href="{f(str(note.get("licenseUrl", "")))}">{f(str(note.get("license", "")))}</a></p>'
            )
        explainer_html = _explainer_links_html(article, lang)
        explainer_line = f"\n                {explainer_html}" if explainer_html else ""
        rows.append(
            f"""            <li class="reading-list-article">
              <span class="reading-list-number">{idx:02d}</span>
              <div>
                <p class="reading-list-file">{f(aid)}</p>
                <h4><a href="{f(str(article['url']))}" target="_blank" rel="noopener noreferrer">{f(str(article['title']))}</a></h4>
                <p class="reading-list-meta">{f(_format_detail(article, ui))}</p>{note_html}{explainer_line}
              </div>
            </li>"""
        )

    panel_html = f"""          <div class="reading-list-header">
            <div>
              <p class="section-label">{f(str(first['label']))}</p>
              <h3>{f(str(first['title']))}</h3>
              <p>{f(str(first['description']))}</p>
            </div>
            <p class="reading-list-count">{len(resolved):,} {f(ui['article_word'])}</p>
          </div>
          <ol class="reading-list-articles">
{chr(10).join(rows)}
          </ol>"""

    refs_html = "\n".join(
        f'            <a href="{f(str(ref["url"]))}" target="_blank" rel="noopener noreferrer">{f(str(ref["label"]))} ↗</a>'
        for ref in (payload.get("references") or [])
        if ref.get("url") and ref.get("label")
    )

    return {
        "themes": themes,
        "total": f"{len(themes):,}",
        "buttons_html": "\n".join(buttons),
        "panel_html": panel_html,
        "references_html": refs_html,
    }
