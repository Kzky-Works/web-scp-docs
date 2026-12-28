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
    """Return mapping: scp_id -> {branch_dir -> {title, url, score, cc, tags, oc}}."""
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
) -> dict[str, list[tuple[str, str]]]:
    """Compute up to 6 semantically related SCPs (id, display_title) within the same locale."""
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
    related: dict[str, list[tuple[str, str]]] = {}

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
        related[sid] = [(cand, meta_cache[cand][1]) for cand in picks]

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
    related: list[tuple[str, str]] = (),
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

    exp_cards: list[str] = []
    for key, label, lang_tag in ordered_exp:
        href = record.get(key)
        if href:
            exp_cards.append(
                f'          <a class="scp-detail-card" href="{f(href)}" target="_blank" rel="noopener noreferrer">'
                f'<span>{f(lang_tag)}</span><strong>{f(label)} ↗</strong></a>'
            )
    for item in record.get("curated") or []:
        if item.get("url") and item.get("label"):
            exp_cards.append(
                f'          <a class="scp-detail-card" href="{f(item["url"])}" target="_blank" rel="noopener noreferrer">'
                f'<span>{f(str(item.get("lang", "")).upper())}</span><strong>{f(item["label"])} ↗</strong></a>'
            )

    wiki_cards: list[str] = []
    for branch_dir, badge, branch_name, _ in BRANCH_META:
        b = branches.get(branch_dir)
        if not b:
            continue
        wiki_cards.append(
            f'          <a class="scp-detail-card" href="{f(b["url"])}" target="_blank" rel="noopener noreferrer">'
            f'<span>{f(badge)} · {f(branch_name)}</span><strong>{f(b["title"])} ↗</strong></a>'
        )

    badges = [f'<span class="scp-detail-badge">{f(code)}</span>']
    if oc:
        if oc_guide_href:
            badges.append(f'<a class="scp-detail-badge scp-detail-badge-link" href="{f(oc_guide_href)}">{f(oc.upper())}</a>')
        else:
            badges.append(f'<span class="scp-detail-badge">{f(oc.upper())}</span>')
    if read_time:
        badges.append(f'<span class="scp-detail-badge">{f(read_time)}</span>')
    for t in tags[:6]:
        badges.append(f'<span class="scp-detail-badge">#{f(t)}</span>')

    reason_block = ""
    if curator_reason:
        reason_block = f"""
      <section class="scp-summary-callout" aria-label="{f(reason_kicker)}">
        <p class="section-label">{f(reason_kicker)}</p>
        <p class="scp-summary-text">{f(curator_reason)}</p>
      </section>"""

    shelves_block = ""
    if shelves and locale in {"ja", "en"}:
        shelf_cards = "\n".join(
            f'          <a class="scp-detail-card" href="{depth}reading/{locale}/{f(tid)}.html">'
            f'<span>{"選書リスト" if locale == "ja" else "Collection"}</span><strong>{f(tlabel)} →</strong></a>'
            for tid, tlabel in shelves[:6]
        )
        shelves_block = f"""
      <section class="links-section" aria-labelledby="shelves-heading">
        <h2 id="shelves-heading" class="section-title-lg">{f(sec_shelves)}</h2>
        <div class="scp-detail-grid">
{shelf_cards}
        </div>
      </section>"""

    related_block = ""
    if related:
        rel_cards = "\n".join(
            f'          <a class="scp-detail-card" href="{f(rid)}.html">'
            f'<span>{f(rid.upper())}</span><strong>{f(rtitle)} →</strong></a>'
            for rid, rtitle in related
        )
        related_block = f"""
      <section class="links-section" aria-labelledby="related-heading">
        <h2 id="related-heading" class="section-title-lg">{f(sec_related)}</h2>
        <div class="scp-detail-grid">
{rel_cards}
        </div>
      </section>"""

    exp_section = f"""
      <section class="links-section" aria-labelledby="exp-heading">
        <h2 id="exp-heading" class="section-title-lg">{f(sec_exp)}</h2>
        <div class="scp-detail-grid">
{chr(10).join(exp_cards)}
        </div>
      </section>""" if exp_cards else ""

    wiki_section = f"""
      <section class="links-section" aria-labelledby="wiki-heading">
        <h2 id="wiki-heading" class="section-title-lg">{f(sec_off)}</h2>
        <div class="scp-detail-grid">
{chr(10).join(wiki_cards)}
        </div>
      </section>""" if wiki_cards else ""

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
                {"@type": "ListItem", "position": 1, "name": home_lbl, "url": f"{BASE_URL}/" if locale == "en" else f"{BASE_URL}/index-{locale}.html"},
                {"@type": "ListItem", "position": 2, "name": links_lbl, "url": f"{BASE_URL}/links.html" if locale == "en" else f"{BASE_URL}/links-{locale}.html"},
                {"@type": "ListItem", "position": 3, "name": code, "url": canonical},
            ],
        },
    }
    ld_json = json.dumps(ld_obj, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    primary_btn = (
        f'<a class="btn-primary" href="{f(open_href)}"><span class="btn-main">{f(open_app_lbl)}</span></a>'
        + (f'<a class="btn-ghost" href="{f(primary_url)}" target="_blank" rel="noopener noreferrer"><span class="btn-main">{f(read_off_lbl)}</span></a>' if primary_url else "")
    )
    img_lang = locale if locale in {"en", "ja", "ko"} else "en"
    og_img = f"{BASE_URL}/assets/images/home-{img_lang}.png"

    return f"""<!DOCTYPE html>
<html lang="{html_lang}">

<head>
  <meta charset="utf-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover" />
  <meta name="apple-itunes-app" content="app-id=6765882660" />
  <meta name="description" content="{f(meta_desc, quote=True)}" />
  <meta name="theme-color" content="#f4f0e6" />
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
  <script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=ca-pub-6247409434954317" crossorigin="anonymous"></script>
  <script src="{depth}assets/ads.js" defer></script>
  <script type="application/ld+json">{ld_json}</script>
</head>

<body>
  <div class="site-shell">
    <header class="terminal-header">
      <div class="terminal-header-inner">
        <div class="brand-lockup">
          <a class="brand" href="{home_href}">
            <img src="{depth}assets/images/app-icon-6.0.0.png" alt="SCP Docs" width="38" height="38" />
            <span><span class="accent">SCP</span>docs</span>
          </a>
        </div>
        <div class="terminal-header-actions">
          <nav class="nav" aria-label="Primary navigation">
            <a href="{home_href}">{f(home_lbl)}</a>
            <a href="{discover_href}">{f(discover_lbl)}</a>
            <a href="{reading_href}">{f(reading_lbl)}</a>
            <a href="{links_href}">{f(links_lbl)}</a>
            <a class="nav-store" href="{APP_STORE_URL}" target="_blank" rel="noopener noreferrer">App Store</a>
          </nav>
        </div>
      </div>
    </header>

    <main class="main-pad">
      <nav class="breadcrumb-nav" aria-label="Breadcrumb">
        <a href="{home_href}">{f(home_lbl)}</a> / <a href="{links_href}">{f(links_lbl)}</a> / <span>{f(code)}</span>
      </nav>
      <section class="hero search-catalog-hero" aria-labelledby="scp-title">
        <p class="section-label">SCP ARCHIVE / EXPLAINER GUIDE</p>
        <h1 id="scp-title" class="hero-title">{f(display_heading)}</h1>
        <div class="scp-detail-meta">{"".join(badges)}</div>
        <div class="scp-detail-actions">
          {primary_btn}
          <a class="btn-ghost" href="{APP_STORE_URL}" target="_blank" rel="noopener noreferrer"><span class="btn-main">App Store ↗</span></a>
        </div>
      </section>
{reason_block}{exp_section}{wiki_section}{shelves_block}{related_block}
{guides_html}
      <p class="scope-note">{f(scope_note)}</p>
      <p style="margin-top:16px;"><a href="{discover_href}?q={f(code)}">{f(search_lbl)}</a></p>
    </main>

    <footer class="site-footer">
      <div class="site-footer-inner">
        <div><strong>SCP Docs</strong> — {f(code)}</div>
        <div><a href="{home_href}">{f(home_lbl)}</a> · <a href="{reading_href}">{f(reading_lbl)}</a> · <a href="{links_href}">{f(links_lbl)}</a> · &copy; 2026 NutsWorks</div>
      </div>
    </footer>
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
