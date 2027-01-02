#!/usr/bin/env python3
"""Build rich static SCP detail pages (/scp/*.html, /scp/ja/*.html, /scp/ko/*.html),
dedicated reading shelf pages (/reading/ja/*.html, /reading/en/*.html),
and sitemap-scp.xml from verified explainer-index.json + curated shelves + public catalog metadata.

Never bundles article bodies: displays metadata (code, title, Object Class, reading time, tags),
original spoiler-free curator notes, curated shelf links, semantically related SCP internal links,
direct links to official SCP Wikis, verified explainer links, and SCP Docs app deep links.
"""
from __future__ import annotations

import argparse
import base64
import hashlib
import json
from collections import defaultdict
from datetime import datetime, timedelta, timezone
from html import escape
from pathlib import Path
from typing import Any
from xml.sax.saxutils import escape as xml_escape

from article_photo import clean_img_url
from build_reading_pages import build_reading_pages
from guides_pages import guide_promo_strip
from scp_link_index import (
    EXPLAINER_PATH,
    JA_KEYS,
    KO_KEYS,
    RECOMMENDATIONS_JA_PATH,
    SCP_ID_RE,
    scp_page_ids_by_locale,
)

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_DATA_ROOT = ROOT.parent / "data-scp-docs" / "list"
RECOMMENDATIONS_EN_PATH = ROOT / "assets" / "recommendations-en.json"
BASE_URL = "https://scpdocs.link"
APP_STORE_URL = "https://apps.apple.com/app/scp-docs/id6765882660"
JST = timezone(timedelta(hours=9))

EXCLUDED_TAGS = {"adult", "_adult", "成人内容", "成人內容", "r-18", "nsfw", "削除通知", "deletion-notice", "in-deletion"}
OBJECT_CLASSES = ("safe", "euclid", "keter", "thaumiel", "neutralized", "explained", "apollyon", "archon", "ticonderoga", "esoteric-class")
GENERIC_TAGS = {"scp", "en", "jp", "ko", "safe", "euclid", "keter", "thaumiel", "neutralized", "explained", "alive", "sapient", "humanoid", "人間型", "知性", "生命", "안전", "유클리드", "케테르"}

BRANCH_META: list[tuple[str, str, str, tuple[str, ...]]] = [
    ("en", "EN", "SCP Wiki (English)", ("manifest_scp-foundation.json", "manifest_scp-international.json", "manifest_jokes.json", "manifest_scp-ex.json", "manifest_scp001-proposals.json")),
    ("jp", "JA", "SCP財団 日本支部 (SCP-JP)", ("manifest_scp-jp.json", "manifest_scp-main.json", "manifest_scp-int.json", "manifest_jokes.json", "manifest_scp-ex.json")),
    ("ko", "KO", "SCP 재단 한국어 위키 (SCP-KO)", ("manifest_scp-ko.json", "manifest_scp-main.json", "manifest_scp-int.json")),
    ("cn", "ZH-CN", "SCP 基金会中文分部 (SCP-CN)", ("manifest_scp-cn.json", "manifest_scp-main.json")),
    ("zh-tr", "ZH-TW", "SCP 基金會繁體中文分部", ("manifest_scp-zh-tr.json", "manifest_scp-main.json")),
    ("fr", "FR", "Fondation SCP (FR)", ("manifest_scp-fr.json", "manifest_scp-main.json")),
    ("ru", "RU", "SCP Foundation (RU)", ("manifest_scp-ru.json", "manifest_scp-main.json")),
    ("de", "DE", "SCP Foundation (DE)", ("manifest_scp-de.json", "manifest_scp-main.json")),
    ("it", "IT", "Fondazione SCP (IT)", ("manifest_scp-it.json", "manifest_scp-main.json")),
    ("es", "ES", "La Fundación SCP (ES)", ("manifest_scp-es.json", "manifest_scp-main.json")),
    ("pl", "PL", "Fundacja SCP (PL)", ("manifest_scp-pl.json", "manifest_scp-main.json")),
    ("pt", "PT-BR", "Fundação SCP (PT-BR)", ("manifest_scp-pt.json", "manifest_scp-main.json")),
    ("cs", "CS", "SCP Nadace (CS)", ("manifest_scp-cs.json", "manifest_scp-main.json")),
    ("tr", "TR", "SCP Vakfı (TR)", ("manifest_scp-tr.json", "manifest_scp-main.json")),
    ("vn", "VI", "Tổ Chức SCP (VN)", ("manifest_scp-vn.json", "manifest_scp-main.json")),
    ("th", "TH", "สถาบัน SCP (TH)", ("manifest_scp-th.json", "manifest_scp-main.json")),
    ("id", "ID", "Yayasan SCP (ID)", ("manifest_scp-id.json", "manifest_scp-main.json")),
]

EXPLAINER_LABELS: list[tuple[str, str, str]] = [
    ("aniwota", "アニヲタWiki(仮)", "JA"),
    ("pixiv", "ピクシブ百科事典", "JA"),
    ("nicopedia", "ニコニコ大百科", "JA"),
    ("yt_404studio", "404studio_ゆっくりSCP解説 (YouTube)", "JA"),
    ("yt_sally", "サリーの部屋 (YouTube)", "JA"),
    ("scpdeclassified", "r/SCPDeclassified", "EN"),
    ("yt_exploring", "The Exploring Series (YouTube)", "EN"),
    ("yt_volgun", "The Volgun (YouTube)", "EN"),
    ("yt_site42", "Site-42 (YouTube)", "EN"),
    ("namuwiki", "나무위키 (Namuwiki)", "KO"),
    ("moegirl", "萌娘百科 (Moegirlpedia)", "ZH"),
    ("yt_de_official", "SCP Foundation DE (YouTube)", "DE"),
    ("yt_it_ferdinand", "Dr. D. Ferdinand (YouTube)", "IT"),
    ("yt_fr_archives", "Archives Fondation SCP (YouTube)", "FR"),
    ("yt_ru_protocols", "Протоколы SCP (YouTube)", "RU"),
    ("yt_pl_piofli", "piofli (YouTube)", "PL"),
    ("yt_cs_archivy", "Nadační Archivy (YouTube)", "CS"),
    ("yt_tr_scptr", "SCP Türkiye (YouTube)", "TR"),
    ("yt_vn_official", "SCP Foundation Vietnam (YouTube)", "VI"),
]


def _open_url(official_url: str, depth: str) -> str:
    route_id = hashlib.sha256(official_url.encode("utf-8")).hexdigest()[:24]
    source = base64.urlsafe_b64encode(official_url.encode("utf-8")).decode("ascii").rstrip("=")
    return f"{depth}open/?id={route_id}&source={source}"


def _small_photo(url: str | None) -> str:
    if not url:
        return '<span class="art-row-thumb-wrap is-empty"></span>'
    return (
        f'<span class="art-row-thumb-wrap"><img class="art-row-thumb" src="{escape(url)}" alt="" '
        'loading="lazy" decoding="async" referrerpolicy="no-referrer" /></span>'
    )


def _reading_time_badge(cc: int, locale: str) -> str:
    if cc <= 0:
        return ""
    cpm = 550 if locale in {"ja", "ko"} else 1100
    if cc < cpm:
        return "1分未満" if locale == "ja" else ("1분 미만" if locale == "ko" else "< 1 min")
    mins = max(1, round(cc / cpm))
    if locale == "ja":
        return f"約{mins}分"
    if locale == "ko":
        return f"약 {mins}분"
    return f"~{mins} min"


def load_branch_index(data_root: Path, target_ids: set[str]) -> dict[str, dict[str, dict[str, Any]]]:
    """Return mapping: scp_id -> {branch_dir -> {title, url, score, cc, tags, oc, img}}."""
    found: dict[str, dict[str, dict[str, Any]]] = {}
    for branch_dir, _, _, manifests in BRANCH_META:
        bpath = data_root / branch_dir
        if not bpath.is_dir():
            continue
        for mname in manifests:
            fpath = bpath / mname
            if not fpath.is_file():
                continue
            payload = json.loads(fpath.read_text(encoding="utf-8"))
            meta_map = payload.get("metadata", {})
            for entry in payload.get("entries", []):
                art_id = str(entry.get("i", "")).lower().strip()
                if art_id not in target_ids:
                    continue
                url = str(entry.get("u", "")).strip()
                if url.startswith("http://"):
                    url = "https://" + url.removeprefix("http://")
                if not url.startswith("https://"):
                    continue
                meta = meta_map.get(art_id, {})
                raw_tags = [str(t) for t in meta.get("g", []) if isinstance(t, str)]
                if any(t.lower() in EXCLUDED_TAGS for t in raw_tags):
                    continue
                oc = next((t for t in OBJECT_CLASSES if t in raw_tags), "")
                clean_tags = [t for t in raw_tags if not t.startswith("_") and len(t) <= 24][:8]
                rec = {
                    "title": str(entry.get("t", "")).strip() or art_id.upper(),
                    "url": url,
                    "score": int(meta.get("os") or 0),
                    "cc": int(meta.get("cc") or 0),
                    "tags": clean_tags,
                    "oc": oc,
                    "img": clean_img_url(meta.get("img")),
                }
                slot = found.setdefault(art_id, {})
                if branch_dir not in slot or rec["score"] > slot[branch_dir]["score"]:
                    slot[branch_dir] = rec
    return found


def _load_curation_context() -> tuple[dict[str, str], dict[str, dict[str, list[tuple[str, str]]]]]:
    """Return (ja_reasons_by_id, shelves_by_locale[locale][scp_id] -> [(theme_id, theme_label)])."""
    ja_reasons: dict[str, str] = {}
    shelves_by_locale: dict[str, dict[str, list[tuple[str, str]]]] = {"ja": defaultdict(list), "en": defaultdict(list)}

    if RECOMMENDATIONS_JA_PATH.is_file():
        ja_rec = json.loads(RECOMMENDATIONS_JA_PATH.read_text(encoding="utf-8"))
        for aid, reason in (ja_rec.get("articleReasons") or {}).items():
            if reason:
                ja_reasons[aid.lower()] = str(reason)
        for theme in ja_rec.get("themes") or []:
            tid, label = str(theme["id"]), str(theme["label"])
            for aid, note in (theme.get("articleNotes") or {}).items():
                if isinstance(note, dict) and note.get("reason"):
                    ja_reasons[aid.lower()] = str(note["reason"])
            for aid in theme.get("articleIds") or []:
                shelves_by_locale["ja"][str(aid).lower()].append((tid, label))

    if RECOMMENDATIONS_EN_PATH.is_file():
        en_rec = json.loads(RECOMMENDATIONS_EN_PATH.read_text(encoding="utf-8"))
        for theme in en_rec.get("themes") or []:
            tid, label = str(theme["id"]), str(theme["label"])
            for aid in theme.get("articleIds") or []:
                shelves_by_locale["en"][str(aid).lower()].append((tid, label))

    return ja_reasons, shelves_by_locale


def _primary_branch(locale: str, branches: dict[str, dict[str, Any]]) -> dict[str, Any] | None:
    pref_order = ("jp", "en") if locale == "ja" else (("ko", "en") if locale == "ko" else ("en", "jp"))
    for bkey in pref_order:
        if bkey in branches:
            return branches[bkey]
    return next(iter(branches.values())) if branches else None


def _build_related_index(
    locale: str,
    locale_ids: set[str],
    branch_index: dict[str, dict[str, dict[str, Any]]],
    shelves_for_locale: dict[str, list[tuple[str, str]]],
) -> dict[str, list[tuple[str, str, str | None]]]:
    """Compute up to 6 semantically related SCPs (id, display_title, photo_url) within the same locale."""
    by_shelf: dict[str, list[str]] = defaultdict(list)
    by_tag: dict[str, list[str]] = defaultdict(list)
    by_oc: dict[str, list[str]] = defaultdict(list)
    meta_cache: dict[str, tuple[int, str, str, list[str]]] = {}

    for sid in locale_ids:
        primary = _primary_branch(locale, branch_index.get(sid, {}))
        score = primary["score"] if primary else 0
        title = primary["title"] if primary else sid.upper()
        oc = primary["oc"] if primary else ""
        tags = [t for t in (primary["tags"] if primary else []) if t.lower() not in GENERIC_TAGS]
        meta_cache[sid] = (score, title, oc, tags)

    # Sort buckets by popularity so related picks surface recognizable works
    sorted_ids = sorted(locale_ids, key=lambda s: (meta_cache[s][0], s), reverse=True)
    for sid in sorted_ids:
        score, title, oc, tags = meta_cache[sid]
        for shelf_id, _ in shelves_for_locale.get(sid, []):
            by_shelf[shelf_id].append(sid)
        for tag in tags[:5]:
            by_tag[tag].append(sid)
        if oc:
            by_oc[oc].append(sid)

    fallback_top = sorted_ids[:16]
    related: dict[str, list[tuple[str, str, str | None]]] = {}

    for sid in locale_ids:
        _, _, oc, tags = meta_cache[sid]
        scores: dict[str, int] = defaultdict(int)
        for shelf_id, _ in shelves_for_locale.get(sid, []):
            for cand in by_shelf[shelf_id][:20]:
                if cand != sid:
                    scores[cand] += 6
        for tag in tags[:5]:
            for cand in by_tag[tag][:20]:
                if cand != sid:
                    scores[cand] += 3
        if oc and len(scores) < 6:
            for cand in by_oc[oc][:16]:
                if cand != sid:
                    scores[cand] += 1

        ranked = sorted(scores.items(), key=lambda kv: (kv[1], meta_cache[kv[0]][0], kv[0]), reverse=True)
        picks = [cand for cand, _ in ranked[:6]]
        if len(picks) < 6:
            for cand in fallback_top:
                if cand != sid and cand not in picks:
                    picks.append(cand)
                if len(picks) >= 6:
                    break
        related[sid] = [
            (cand, meta_cache[cand][1], (_primary_branch(locale, branch_index.get(cand, {})) or {}).get("img"))
            for cand in picks
        ]

    return related


def _render_scp_html(
    *,
    scp_id: str,
    locale: str,
    record: dict[str, Any],
    branches: dict[str, dict[str, Any]],
    alternates: list[tuple[str, str]],
    curator_reason: str = "",
    shelves: list[tuple[str, str]] = (),
    related: list[tuple[str, str, str | None]] = (),
) -> str:
    f = escape
    code = scp_id.upper()
    depth = "../" if locale == "en" else "../../"
    page_rel = f"scp/{scp_id}.html" if locale == "en" else f"scp/{locale}/{scp_id}.html"
    canonical = f"{BASE_URL}/{page_rel}"

    primary = _primary_branch(locale, branches)
    art_title = primary["title"] if primary else code
    if art_title.lower() == scp_id:
        display_heading = code
    elif code.lower() in art_title.lower():
        display_heading = art_title
    else:
        display_heading = f"{code} — {art_title}"

    oc = primary["oc"] if primary else ""
    cc = primary["cc"] if primary else 0
    tags = primary["tags"] if primary else []
    primary_url = primary["url"] if primary else ""
    open_href = _open_url(primary_url, depth) if primary_url else f"{depth}{'discover-ja.html' if locale == 'ja' else 'discover.html'}?q={code}"
    read_time = _reading_time_badge(cc, locale)

    if locale == "ja":
        html_lang = "ja"
        home_href, reading_href, links_href, discover_href = (
            f"{depth}index-ja.html", f"{depth}reading-ja.html", f"{depth}links-ja.html", f"{depth}discover-ja.html",
        )
        home_lbl, reading_lbl, discover_lbl, links_lbl = "ホーム", "テーマで読む", "記事を探す", "解説リンク集"
        page_title = f"{code} 解説・考察リンクと概要 — SCP Docs" if display_heading == code else f"{display_heading} 解説・考察リンクと概要 — SCP Docs"
        meta_desc = (
            f"{display_heading}（{curator_reason}）公式Wiki・確認済み解説リンク・関連SCPをまとめました。"
            if curator_reason else
            f"{display_heading} の公式Wikiリンク、確認済み解説ページ・解説動画、関連SCP・タグ情報をまとめました。SCP Docs（iOS）または公式サイトで読めます。"
        )[:158]
        sec_exp, sec_off = "確認済みの解説リンク", "公式Wikiで読む"
        sec_shelves, sec_related = "このSCPが入っている選書リスト", "関連するSCP（タグ・選書が近い作品）"
        reason_kicker = "ひとこと概要（ネタバレなし）"
        open_app_lbl, read_off_lbl, search_lbl = "SCP Docsで開く", "公式Wikiで本文を読む ↗", "カタログで関連SCPを探す →"
        scope_note = "※ 記事本文は転載していません。本文・著者表示・CC BY-SA 3.0 ライセンスの正本は各公式Wikiをご参照ください。"
        oc_guide_href = f"{depth}guide-classes-ja.html#{oc}" if oc else ""
        ordered_exp = [e for e in EXPLAINER_LABELS if e[2] == "JA"] + [e for e in EXPLAINER_LABELS if e[2] != "JA"]
    elif locale == "ko":
        html_lang = "ko"
        home_href, reading_href, links_href, discover_href = (
            f"{depth}index-ko.html", f"{depth}reading-ko.html", f"{depth}links-ko.html", f"{depth}discover-ko.html",
        )
        home_lbl, reading_lbl, discover_lbl, links_lbl = "홈", "주제별 추천", "문서 검색", "해설 링크"
        page_title = f"{code} 나무위키 해설·공식 위키 — SCP Docs" if display_heading == code else f"{display_heading} 해설·공식 위키 — SCP Docs"
        meta_desc = f"{display_heading}의 공식 위키, 나무위키 및 검증된 해설 링크, 관련 SCP와 태그 정보를 한눈에 확인하세요."
        sec_exp, sec_off = "검증된 해설 링크", "공식 위키에서 읽기"
        sec_shelves, sec_related = "추천 목록", "관련 SCP 문서"
        reason_kicker = ""
        open_app_lbl, read_off_lbl, search_lbl = "SCP Docs에서 열기", "공식 위키에서 원문 읽기 ↗", "카탈로그에서 더 찾기 →"
        scope_note = "※ 원문은 전재하지 않습니다. 본문·저작자·CC BY-SA 3.0 라이선스는 각 공식 위키가 정본입니다."
        oc_guide_href = ""
        ordered_exp = [e for e in EXPLAINER_LABELS if e[2] == "KO"] + [e for e in EXPLAINER_LABELS if e[2] != "KO"]
    else:
        html_lang = "en"
        home_href, reading_href, links_href, discover_href = (
            f"{depth}index.html", f"{depth}reading.html", f"{depth}links.html", f"{depth}discover.html",
        )
        home_lbl, reading_lbl, discover_lbl, links_lbl = "Home", "Collections", "Search", "Links & Explainers"
        page_title = f"{code} Official Wiki, Explainers & Guide — SCP Docs" if display_heading == code else f"{display_heading} — Wiki, Explainers & Guide | SCP Docs"
        meta_desc = f"Official SCP Wiki links, verified community explainers, Object Class, reading time, and related files for {display_heading}."
        sec_exp, sec_off = "Verified Explainers & Breakdowns", "Read on Official SCP Wikis"
        sec_shelves, sec_related = "Featured in Reading Collections", "Related SCP Files"
        reason_kicker = ""
        open_app_lbl, read_off_lbl, search_lbl = "Open in SCP Docs", "Read on Official Wiki ↗", "Search more in catalog →"
        scope_note = "Article bodies are not mirrored here. Full text, authorship, and CC BY-SA 3.0 licenses remain authoritative on the official SCP Wikis."
        oc_guide_href = f"{depth}guide-classes.html#{oc}" if oc else ""
        ordered_exp = [e for e in EXPLAINER_LABELS if e[2] == "EN"] + [e for e in EXPLAINER_LABELS if e[2] != "EN"]

    primary_lang_tag = "JA" if locale == "ja" else ("KO" if locale == "ko" else "EN")
    same_lang_exp: list[str] = []
    other_lang_exp: list[str] = []
    lang_display = {
        "JA": "日本語", "EN": "English", "KO": "한국어", "ZH": "中文", "DE": "Deutsch",
        "IT": "Italiano", "FR": "Français", "RU": "Русский", "PL": "Polski",
        "CS": "Čeština", "TR": "Türkçe", "VI": "Tiếng Việt",
    }

    def _exp_row(label_txt: str, lang_tag: str, href: str) -> str:
        l_txt = lang_display.get(lang_tag, lang_tag)
        return (
            f'          <div class="art-row"><div class="art-row-main">'
            f'<a class="art-row-link" href="{f(href)}" target="_blank" rel="noopener noreferrer">'
            f'<b class="art-row-title">{f(label_txt)} ↗</b>'
            f'<small class="art-row-meta">{f(l_txt)}</small></a></div></div>'
        )

    for key, label, lang_tag in ordered_exp:
        href = record.get(key)
        if not href:
            continue
        row_html = _exp_row(label, lang_tag, href)
        if lang_tag == primary_lang_tag:
            same_lang_exp.append(row_html)
        else:
            other_lang_exp.append(row_html)
    for item in record.get("curated") or []:
        if item.get("url") and item.get("label"):
            ltag = str(item.get("lang", "")).upper()
            row_html = _exp_row(item["label"], ltag, item["url"])
            if ltag == primary_lang_tag:
                same_lang_exp.append(row_html)
            else:
                other_lang_exp.append(row_html)

    wiki_rows: list[str] = []
    for branch_dir, badge, branch_name, _ in BRANCH_META:
        b = branches.get(branch_dir)
        if not b:
            continue
        wiki_rows.append(
            f'          <div class="art-row"><div class="art-row-main">'
            f'<a class="art-row-link" href="{f(b["url"])}" target="_blank" rel="noopener noreferrer">'
            f'<b class="art-row-title">{f(b["title"])} ↗</b>'
            f'<small class="art-row-meta"><i>{f(badge)}</i> ・ {f(branch_name)}</small></a></div></div>'
        )

    score_val = primary["score"] if primary else 0
    meta_parts: list[str] = []

    def _chip(text: str) -> str:
        return f'<span class="art-chip">{f(text)}</span>'

    if oc:
        oc_disp = oc.capitalize()
        if oc_guide_href:
            meta_parts.append(f'<a class="art-oc-badge oc-{f(oc)}" href="{f(oc_guide_href)}">{f(oc_disp)}</a>')
        else:
            meta_parts.append(f'<span class="art-oc-badge oc-{f(oc)}">{f(oc_disp)}</span>')
    if read_time:
        meta_parts.append(_chip(read_time))
    if score_val:
        sc_prefix = "評価 " if locale == "ja" else ("평점 " if locale == "ko" else "Score ")
        meta_parts.append(_chip(f'{sc_prefix}{"+" if score_val > 0 else ""}{score_val}'))
    for t in [t for t in tags if t.lower() not in GENERIC_TAGS and t.lower() != scp_id][:4]:
        meta_parts.append(_chip(t))
    meta_line_html = "".join(meta_parts)

    reason_block = f'\n            <p class="scp-summary-callout art-sum">{f(curator_reason)}</p>' if curator_reason else ""

    other_exp_lbl = (
        f"ほかの言語の解説 {len(other_lang_exp)}件 →"
        if locale == "ja" else
        (f"다른 언어 해설 {len(other_lang_exp)}건 →" if locale == "ko" else f"Explainers in other languages ({len(other_lang_exp)}) →")
    )
    other_exp_block = (
        f"""        <details class="art-more-details">
          <summary>{f(other_exp_lbl)}</summary>
          <div class="art-rows">
{chr(10).join(other_lang_exp)}
          </div>
        </details>"""
        if other_lang_exp else ""
    )

    exp_heading_short = "解説を読む" if locale == "ja" else ("해설 보기" if locale == "ko" else "Explainers")
    rel_heading_short = "近い作品" if locale == "ja" else ("관련 SCP" if locale == "ko" else "Related SCPs")

    exp_section = f"""        <section class="art-col-sec" aria-labelledby="exp-heading">
          <h2 id="exp-heading">{f(exp_heading_short)}</h2>
          {('<div class="art-rows">\n' + chr(10).join(same_lang_exp) + '\n          </div>') if same_lang_exp else ''}
{other_exp_block}
        </section>""" if (same_lang_exp or other_lang_exp) else ""

    related_block = ""
    if related:
        rel_rows = "\n".join(
            f'          <div class="art-row has-pic"><div class="art-row-main">'
            f'<a class="art-row-link" href="{f(rid)}.html">{_small_photo(rimg)}'
            f'<b class="art-row-title">{f(rtitle)}</b>'
            f'<small class="art-row-meta"><i>{f(rid.upper())}</i></small></a></div></div>'
            for rid, rtitle, rimg in related
        )
        related_block = f"""        <section class="art-col-sec" aria-labelledby="related-heading">
          <h2 id="related-heading">{f(rel_heading_short)}</h2>
          <div class="art-rows">
{rel_rows}
          </div>
        </section>"""

    cols_block = f"""
      <div class="art-cols">
{exp_section}
{related_block}
      </div>""" if (exp_section or related_block) else ""

    shelves_block = ""
    if shelves and locale in {"ja", "en"}:
        shelf_rows = "\n".join(
            f'          <div class="art-row"><div class="art-row-main">'
            f'<a class="art-row-link" href="{depth}reading/{locale}/{f(tid)}.html">'
            f'<b class="art-row-title">{f(tlabel)}</b></a></div></div>'
            for tid, tlabel in shelves[:6]
        )
        shelves_block = f"""
      <section class="art-sec" aria-labelledby="shelves-heading">
        <h2 id="shelves-heading">{f(sec_shelves)}</h2>
        <div class="art-rows">
{shelf_rows}
        </div>
      </section>"""

    wiki_lbl = (
        f"各言語の公式サイト {len(wiki_rows)}件 →"
        if locale == "ja" else
        (f"공식 위키 언어판 {len(wiki_rows)}건 →" if locale == "ko" else f"Official Wiki editions ({len(wiki_rows)}) →")
    )
    wiki_section = f"""
      <details class="art-more-details art-wiki-details">
        <summary>{f(wiki_lbl)}</summary>
        <div class="art-rows">
{chr(10).join(wiki_rows)}
        </div>
      </details>""" if wiki_rows else ""

    guides_html = guide_promo_strip(locale, depth=depth) if locale in {"ja", "en"} else ""

    hreflang_tags = "\n".join(
        f'  <link rel="alternate" hreflang="{f(hl)}" href="{f(hurl)}" />'
        for hl, hurl in alternates
    )
    ld_obj = {
        "@context": "https://schema.org",
        "@type": "WebPage",
        "name": page_title,
        "description": meta_desc,
        "url": canonical,
        "inLanguage": html_lang,
        "breadcrumb": {
            "@type": "BreadcrumbList",
            "itemListElement": [
                {"@type": "ListItem", "position": 1, "name": home_lbl, "item": f"{BASE_URL}/" if locale == "en" else f"{BASE_URL}/index-{locale}.html"},
                {"@type": "ListItem", "position": 2, "name": links_lbl, "item": f"{BASE_URL}/links.html" if locale == "en" else f"{BASE_URL}/links-{locale}.html"},
                {"@type": "ListItem", "position": 3, "name": code, "item": canonical},
            ],
        },
    }
    ld_json = json.dumps(ld_obj, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    official_btn_lbl = "公式サイトで読む ↗" if locale == "ja" else ("공식 위키에서 읽기 ↗" if locale == "ko" else "Read on Official Wiki ↗")
    app_btn_lbl = "アプリで読む" if locale == "ja" else ("앱에서 읽기" if locale == "ko" else "Read in App")
    primary_btn = (
        (f'<a class="btn-solid" href="{f(primary_url)}" target="_blank" rel="noopener noreferrer">{f(official_btn_lbl)}</a>' if primary_url else "")
        + f'<a class="btn-outline" href="{f(open_href)}">{f(app_btn_lbl)}</a>'
    )
    if display_heading.startswith(f"{code} — "):
        heading_html = f'<span class="art-hero-code">{f(code)}</span> {f(art_title)}'
    else:
        heading_html = f(display_heading)
    app_why = (
        "アプリなら、続きから読めて、保存もできます。"
        if locale == "ja" else
        ("앱에서는 이어서 읽고 저장할 수 있습니다." if locale == "ko" else "In the app you can pick up where you left off and save articles.")
    )
    photo = primary["img"] if primary else None
    photo_html = (
        f'''
          <figure class="art-hero-photo"><img src="{f(photo)}" alt="" decoding="async" referrerpolicy="no-referrer" /></figure>'''
        if photo else ""
    )
    from generate_pages import footer as shared_footer, header as shared_header

    img_lang = locale if locale in {"en", "ja", "ko"} else "en"
    og_img = f"{BASE_URL}/assets/images/home-{img_lang}.png"
    hdr_html = shared_header("scp", locale, "SCP Docs", code, depth=depth)
    ftr_html = shared_footer(locale, code, depth=depth)

    return f"""<!DOCTYPE html>
<html lang="{html_lang}">

<head>
  <meta charset="utf-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover" />
  <meta name="apple-itunes-app" content="app-id=6765882660" />
  <meta name="description" content="{f(meta_desc, quote=True)}" />
  <meta name="theme-color" content="#ffffff" />
  <link rel="icon" href="{depth}assets/images/app-icon-6.0.0.png" />
  <title>{f(page_title)}</title>
  <link rel="canonical" href="{f(canonical)}" />
{hreflang_tags}
  <meta property="og:title" content="{f(page_title, quote=True)}" />
  <meta property="og:description" content="{f(meta_desc, quote=True)}" />
  <meta property="og:type" content="website" />
  <meta property="og:url" content="{f(canonical)}" />
  <meta property="og:image" content="{f(og_img)}" />
  <meta property="og:site_name" content="SCP Docs" />
  <meta name="twitter:card" content="summary_large_image" />
  <meta name="twitter:site" content="@SCPdocs" />
  <link rel="stylesheet" href="{depth}assets/styles.css" />
  <script src="{depth}assets/header-compact.js" defer></script>
  <script src="{depth}assets/analytics.js?v=20260831-1" defer></script>
  <script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=ca-pub-6247409434954317" crossorigin="anonymous"></script>
  <script src="{depth}assets/ads.js" defer></script>
  <script type="application/ld+json">{ld_json}</script>
</head>

<body>
  <div class="layout-wide">
{hdr_html}

    <main class="main-pad scp-article-page">
      <section class="hero-band art-hero{"" if photo else " no-photo"}" aria-labelledby="scp-title">
        <div class="art-hero-in">
          <div>
            <h1 id="scp-title" class="page-h1">{heading_html}</h1>
            <p class="art-meta">{meta_line_html}</p>{reason_block}
            <div class="art-acts">
              {primary_btn}
            </div>
            <p class="art-hero-app">{f(app_why)}</p>
          </div>{photo_html}
        </div>
      </section>{cols_block}{shelves_block}{wiki_section}
{guides_html}
      <p class="scope-note">{f(scope_note)}</p>
      <p class="art-back-search"><a class="more" href="{discover_href}?q={f(code)}">{f(search_lbl)}</a></p>
    </main>

{ftr_html}
  </div>
</body>

</html>
"""


def build_scp_pages(
    data_root: Path,
    site_root: Path,
    explainer_path: Path = EXPLAINER_PATH,
    *,
    include_reading_pages: bool | None = None,
) -> tuple[int, int]:
    is_default = explainer_path == EXPLAINER_PATH
    if include_reading_pages is None:
        include_reading_pages = is_default
    entries = json.loads(explainer_path.read_text(encoding="utf-8")).get("entries", {})
    ids_by_locale = scp_page_ids_by_locale(
        explainer_path=explainer_path,
        recommendations_ja_path=RECOMMENDATIONS_JA_PATH if is_default else None,
    )
    all_valid_ids = ids_by_locale["en"] | ids_by_locale["ja"] | ids_by_locale["ko"]
    branch_index = load_branch_index(data_root, all_valid_ids)
    ja_reasons, shelves_by_locale = _load_curation_context()

    related_by_locale = {
        loc: _build_related_index(loc, ids_by_locale[loc], branch_index, shelves_by_locale.get(loc, {}))
        for loc in ("en", "ja", "ko")
    }

    scp_dir = site_root / "scp"
    ja_dir = scp_dir / "ja"
    ko_dir = scp_dir / "ko"
    scp_dir.mkdir(parents=True, exist_ok=True)
    ja_dir.mkdir(parents=True, exist_ok=True)
    ko_dir.mkdir(parents=True, exist_ok=True)

    lastmod = datetime.now(JST).strftime("%Y-%m-%d")
    sm_lines = [
        '<?xml version="1.0" encoding="UTF-8"?>',
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"',
        '        xmlns:xhtml="http://www.w3.org/1999/xhtml">',
    ]
    page_count = 0

    # Also build the 40 dedicated static reading shelf pages (/reading/ja/*.html & /reading/en/*.html)
    if include_reading_pages:
        reading_urls = build_reading_pages(site_root)
        for rurl in reading_urls:
            sm_lines.append("  <url>")
            sm_lines.append(f"    <loc>{xml_escape(rurl)}</loc>")
            sm_lines.append(f"    <lastmod>{lastmod}</lastmod>")
            sm_lines.append("  </url>")
            page_count += 1

    for scp_id in sorted(all_valid_ids):
        record = entries.get(scp_id) or {}
        branches = branch_index.get(scp_id, {})
        has_ja = scp_id in ids_by_locale["ja"]
        has_ko = scp_id in ids_by_locale["ko"]

        locales = ["en"]
        if has_ja:
            locales.append("ja")
        if has_ko:
            locales.append("ko")

        alternates: list[tuple[str, str]] = [("en", f"{BASE_URL}/scp/{scp_id}.html")]
        if has_ja:
            alternates.append(("ja", f"{BASE_URL}/scp/ja/{scp_id}.html"))
        if has_ko:
            alternates.append(("ko", f"{BASE_URL}/scp/ko/{scp_id}.html"))
        alternates.append(("x-default", f"{BASE_URL}/scp/{scp_id}.html"))

        for loc in locales:
            html = _render_scp_html(
                scp_id=scp_id,
                locale=loc,
                record=record,
                branches=branches,
                alternates=alternates,
                curator_reason=ja_reasons.get(scp_id, "") if loc == "ja" else "",
                shelves=shelves_by_locale.get(loc, {}).get(scp_id, []),
                related=related_by_locale[loc].get(scp_id, []),
            )
            if loc == "en":
                out_path = scp_dir / f"{scp_id}.html"
                loc_url = f"{BASE_URL}/scp/{scp_id}.html"
            elif loc == "ja":
                out_path = ja_dir / f"{scp_id}.html"
                loc_url = f"{BASE_URL}/scp/ja/{scp_id}.html"
            else:
                out_path = ko_dir / f"{scp_id}.html"
                loc_url = f"{BASE_URL}/scp/ko/{scp_id}.html"
            out_path.write_text(html, encoding="utf-8")
            page_count += 1

            sm_lines.append("  <url>")
            sm_lines.append(f"    <loc>{xml_escape(loc_url)}</loc>")
            sm_lines.append(f"    <lastmod>{lastmod}</lastmod>")
            for hl, hurl in alternates:
                sm_lines.append(f'    <xhtml:link rel="alternate" hreflang="{xml_escape(hl)}" href="{xml_escape(hurl)}" />')
            sm_lines.append("  </url>")

    sm_lines.append("</urlset>")
    (site_root / "sitemap-scp.xml").write_text("\n".join(sm_lines) + "\n", encoding="utf-8")
    return len(all_valid_ids), page_count


def main() -> None:
    parser = argparse.ArgumentParser(description="Build static /scp/ detail pages, /reading/ shelf pages, and sitemap-scp.xml.")
    parser.add_argument("--data-root", type=Path, default=DEFAULT_DATA_ROOT)
    parser.add_argument("--site-root", type=Path, required=True)
    parser.add_argument("--explainer-index", type=Path, default=EXPLAINER_PATH)
    args = parser.parse_args()
    unique_scps, total_pages = build_scp_pages(args.data_root, args.site_root, args.explainer_index)
    print(f"Built {total_pages} static pages (40 reading shelves + /scp/ pages for {unique_scps} SCPs) and sitemap-scp.xml in {args.site_root}")


if __name__ == "__main__":
    main()
