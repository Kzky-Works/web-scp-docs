"""Static HTML (SSR) pre-renderer for all 17 localized reading*.html pages.

Pre-renders the category filter bar, theme shelf buttons, initial theme's
curated articles (with reading time, editorial notes, and direct explainer
links), share link button, and source references directly into static HTML so
search engines and no-JS readers see full curated content immediately while
assets/reading-lists.js seamlessly hydrates interactive filtering & switching.
"""
from __future__ import annotations

import json
import math
from html import escape
from pathlib import Path
from typing import Any

from fresh_feed_ui import _explainer_links_html
from guides_pages import guide_promo_strip
from scp_link_index import scp_page_href

ROOT = Path(__file__).resolve().parents[1]
_JA_CATALOG_CACHE: dict[str, dict[str, Any]] | None = None
_CJK_LOCALES = {"ja", "ko", "zh-hans", "zh-hant"}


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


def _format_reading_time(chars: int, lang: str, ui: dict[str, Any]) -> str:
    if chars <= 0:
        return ""
    cpm = 550 if lang.lower() in _CJK_LOCALES else 1100
    if chars < cpm:
        return str(ui.get("under_minute") or ("1分未満" if lang == "ja" else "< 1 min"))
    minutes = max(1, round(chars / cpm))
    prefix = str(ui.get("approx_prefix", "約" if lang == "ja" else "~"))
    unit = str(ui.get("minute_word") or ("分" if lang == "ja" else "min"))
    if lang.lower() in {"ja", "zh-hans", "zh-hant"}:
        return f"{prefix}{minutes}{unit}"
    return f"{prefix}{minutes} {unit}"


def _format_detail(article: dict[str, Any], lang: str, ui: dict[str, Any]) -> str:
    kind_labels = ui.get("kind_labels") or {}
    kind = kind_labels.get(article.get("kindKey")) or article.get("kind") or article.get("kindKey") or ""
    parts = [str(kind)] if kind else []
    if article.get("objectClass"):
        parts.append(str(article["objectClass"]))
    chars = int(article.get("characters") or 0)
    if chars:
        est = _format_reading_time(chars, lang, ui)
        if est:
            parts.append(est)
        parts.append(f"{chars:,} {ui['character_word']}")
    score = int(article.get("score") or 0)
    if score != 0 or article.get("kind") != "Canon":
        parts.append(f"Wiki {'+' if score > 0 else ''}{score}")
    return " · ".join(parts)


def render_reading_ssr(lang: str, asset_locale: str, *, fallback_loading: str) -> dict[str, Any]:
    path = ROOT / "assets" / f"recommendations-{asset_locale}.json"
    if not path.exists():
        return {
            "themes": [],
            "total": "—",
            "categories_html": "",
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
            "categories_html": "",
            "buttons_html": "",
            "panel_html": f'<p id="reading-list-status" class="reading-list-status" role="status">{escape(fallback_loading)}</p>',
            "references_html": "",
        }

    raw_ui = payload.get("ui") or {}
    ui = {
        "article_word": raw_ui.get("article_word") or ("記事" if lang == "ja" else "articles"),
        "character_word": raw_ui.get("character_word") or ("文字" if lang == "ja" else "chars"),
        "minute_word": raw_ui.get("minute_word") or ("分" if lang == "ja" else "min"),
        "approx_prefix": raw_ui.get("approx_prefix", "約" if lang == "ja" else "~"),
        "under_minute": raw_ui.get("under_minute") or ("1分未満" if lang == "ja" else "< 1 min"),
        "share_button": raw_ui.get("share_button") or ("この選書を共有" if lang == "ja" else "Copy shelf link"),
        "kind_labels": raw_ui.get("kind_labels") or {},
    }

    if isinstance(payload.get("articles"), list) and payload["articles"]:
        by_id = {a["id"]: a for a in payload["articles"] if a.get("id")}
    else:
        by_id = _ja_catalog_by_id()

    f = escape

    # Category filter bar
    categories = payload.get("categories") or []
    cat_counts: dict[str, int] = {"all": len(themes)}
    for theme in themes:
        cid = str(theme.get("category") or "")
        if cid:
            cat_counts[cid] = cat_counts.get(cid, 0) + 1
    cat_buttons: list[str] = []
    for cat in categories:
        cid = str(cat.get("id") or "")
        clabel = str(cat.get("label") or "")
        cnt = cat_counts.get(cid, 0)
        if not cid or not clabel or (cid != "all" and cnt == 0):
            continue
        pressed = "true" if cid == "all" else "false"
        cat_buttons.append(
            f'          <button type="button" class="reading-cat-btn" data-reading-category="{f(cid)}" aria-pressed="{pressed}">'
            f'{f(clabel)} <span class="reading-cat-count">{cnt}</span></button>'
        )

    # Theme selector buttons
    buttons: list[str] = []
    for idx, theme in enumerate(themes):
        pressed = "true" if idx == 0 else "false"
        count = len(theme.get("articleIds") or [])
        cat_attr = f' data-reading-category="{f(str(theme["category"]))}"' if theme.get("category") else ""
        buttons.append(
            f'          <button type="button" data-reading-theme="{f(str(theme["id"]))}"{cat_attr} aria-pressed="{pressed}">'
            f'<strong>{f(str(theme["label"]))}</strong>'
            f'<span>{count:,} {f(ui["article_word"])}</span></button>'
        )

    first = themes[0]
    notes_map = first.get("articleNotes") or {}
    global_reasons = payload.get("articleReasons") or {}
    resolved = [by_id[aid] for aid in (first.get("articleIds") or []) if aid in by_id]

    import re
    scp_re = re.compile(r"^scp-(?:[a-z]{2,3}-)?\d+(?:-[a-z0-9]+)*$", re.I)
    rows: list[str] = []
    for idx, article in enumerate(resolved, start=1):
        aid = str(article["id"])
        note = notes_map.get(aid)
        reason_text = ""
        credit_html = ""
        if isinstance(note, dict) and note.get("reason"):
            reason_text = str(note["reason"])
            if note.get("originalUrl") and note.get("author"):
                credit_html = (
                    f'\n                <p class="reading-list-meta">'
                    f'<a href="{f(str(note["originalUrl"]))}" target="_blank" rel="noopener noreferrer">原作: {f(str(note["author"]))}</a>'
                    f' · <a href="{f(str(note.get("licenseUrl", "")))}">{f(str(note.get("license", "")))}</a></p>'
                )
        elif aid in global_reasons and global_reasons[aid]:
            reason_text = str(global_reasons[aid])

        is_scp = bool(scp_re.match(aid))
        kind_labels = ui.get("kind_labels") or {}
        code_label = aid.upper() if is_scp else str(kind_labels.get(article.get("kindKey")) or article.get("kind") or "Tale")
        meta_parts: list[str] = []
        if article.get("objectClass"):
            meta_parts.append(str(article["objectClass"]).capitalize())
        chars = int(article.get("characters") or 0)
        if chars:
            est = _format_reading_time(chars, lang, ui)
            if est:
                meta_parts.append(est)
        score = int(article.get("score") or 0)
        if score != 0 or article.get("kind") != "Canon":
            meta_parts.append(f"{'+' if score > 0 else ''}{score}")
        meta_tail = f" ・ {f(' ・ '.join(meta_parts))}" if meta_parts else ""

        note_html = f'\n                <p class="reading-list-reason">{f(reason_text)}</p>{credit_html}' if reason_text else ""
        scp_href = scp_page_href(aid, lang)
        detail_lbl = "解説・詳細ページ →" if lang == "ja" else ("해설·상세 페이지 →" if lang == "ko" else "Explainer & Guide Page →")
        scp_link_html = (
            f'\n                <p class="reading-list-detail-link"><a href="{f(scp_href)}">{f(detail_lbl)}</a></p>'
            if scp_href else ""
        )
        thumb_html = (
            f'\n                <a class="art-row-thumb-link" href="{f(str(article["url"]))}" target="_blank" rel="noopener noreferrer" aria-hidden="true" tabindex="-1">'
            f'<img class="art-row-thumb" src="{f(str(article["img"]))}" alt="" loading="lazy" decoding="async" referrerpolicy="no-referrer" onerror="this.parentElement.remove()" /></a>'
            if article.get("img") else ""
        )
        exp_bar = _explainer_links_html(article, lang)
        foot_html = f'\n              <div class="art-row-foot">{exp_bar}</div>' if exp_bar else ""
        rows.append(
            f"""            <li class="reading-list-article art-row">
              <div class="art-row-head">
                <a class="art-row-link" href="{f(str(article['url']))}" target="_blank" rel="noopener noreferrer">
                  <b class="art-row-title">{f(str(article['title']))}</b>
                  <small class="art-row-meta"><i>{f(code_label)}</i>{meta_tail}</small>
                </a>{thumb_html}
              </div>{note_html}{scp_link_html}{foot_html}
            </li>"""
        )

    dedicated_link = ""
    if lang in {"ja", "en"}:
        ded_lbl = "専用ページ →" if lang == "ja" else "Dedicated page →"
        dedicated_link = f'\n              <a class="reading-share-btn" href="reading/{lang}/{f(str(first["id"]))}.html">{f(ded_lbl)}</a>'

    panel_html = f"""          <div class="reading-list-header">
            <div>
              <h2>{f(str(first['title']))}</h2>
              <p>{f(str(first['description']))}</p>
            </div>
            <div class="reading-list-header-actions">
              <p class="reading-list-count">{len(resolved):,} {f(ui['article_word'])}</p>
              <button type="button" class="reading-share-btn" data-reading-share="{f(str(first['id']))}">{f(ui['share_button'])}</button>{dedicated_link}
            </div>
          </div>
          <ol class="reading-list-articles art-rows">
{chr(10).join(rows)}
          </ol>"""

    directory_html = ""
    if lang in {"ja", "en"}:
        dir_heading = "各テーマの専用ページ（全24選書）" if lang == "ja" else "Direct Collection Pages (All 16 Shelves)"
        dir_links = "\n".join(
            f'            <a class="reading-dir-link" href="reading/{lang}/{f(str(t["id"]))}.html">'
            f'<strong>{f(str(t["label"]))}</strong>'
            f'<span>{len(t.get("articleIds") or [])} {f(ui["article_word"])}</span></a>'
            for t in themes
        )
        directory_html = f"""        <section class="reading-directory" aria-labelledby="reading-directory-title">
          <h2 id="reading-directory-title" class="guide-strip-heading">{f(dir_heading)}</h2>
          <div class="reading-directory-grid">
{dir_links}
          </div>
        </section>
{guide_promo_strip(lang)}"""

    refs_html = "\n".join(
        f'            <a href="{f(str(ref["url"]))}" target="_blank" rel="noopener noreferrer">{f(str(ref["label"]))} ↗</a>'
        for ref in (payload.get("references") or [])
        if ref.get("url") and ref.get("label")
    )

    return {
        "themes": themes,
        "total": f"{len(themes):,}",
        "categories_html": "\n".join(cat_buttons),
        "buttons_html": "\n".join(buttons),
        "panel_html": panel_html,
        "directory_html": directory_html,
        "references_html": refs_html,
    }
