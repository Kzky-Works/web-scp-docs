#!/usr/bin/env python3
"""Build a verified direct-URL explainer index (assets/explainer-index.json).

Collects ONLY real, existing direct explainer article URLs (never search pages!)
from public index pages:
  - AniWota Wiki (JP): https://w.atwiki.jp/aniwotawiki/tag/SCP%E8%B2%A1%E5%9B%A3 (all tag pages)
  - Pixiv Encyclopedia (JP): SCPオブジェクト / 日本支部 / 韓国支部 / 中国支部 (excluding text-dlink-none redlinks)
  - Niconico Pedia (JP): SCP Foundation index (excluding non-existent links)
  - r/SCPDeclassified (EN): https://scp-wiki.wikidot.com/scpdeclassified
"""
from __future__ import annotations

import argparse
import json
import re
import time
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime, timedelta, timezone
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_OUTPUT = ROOT / "assets" / "explainer-index.json"
JST = timezone(timedelta(hours=9))
USER_AGENT = "SCPDocsLinkVerifier/1.0 (+https://scpdocs.link)"

SCP_CODE_FINDALL_RE = re.compile(
    r"\bSCP-(?:[A-Z]{2,3}-)?\d{3,4}(?:-[A-Z0-9]{1,4})*\b",
    re.IGNORECASE,
)
SCP_CODE_EXACT_RE = re.compile(
    r"^SCP-(?:[A-Z]{2,3}-)?\d{3,4}(?:-[A-Z0-9]{1,4})*$",
    re.IGNORECASE,
)

PIXIV_INDEX_PAGES = [
    "SCPオブジェクト",
    "SCPオブジェクト(日本支部)",
    "SCPオブジェクト(韓国支部)",
    "SCP財団中国支部",
    "SCP財団",
]


def _fetch(url: str) -> str:
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    with urllib.request.urlopen(req, timeout=15) as resp:
        return resp.read().decode("utf-8", errors="ignore")


def _normalize_id(code: str) -> str:
    return re.sub(r"\s+", "-", code.strip()).lower()


def _add_entry(entries: dict[str, dict[str, str]], article_id: str, source: str, url: str) -> None:
    aid = _normalize_id(article_id)
    if not aid or not url.startswith("https://"):
        return
    bucket = entries.setdefault(aid, {})
    bucket.setdefault(source, url)


ANIWOTA_TAG_URLS = [
    "https://w.atwiki.jp/aniwotawiki/tag/SCP%E8%B2%A1%E5%9B%A3",
    "https://w.atwiki.jp/aniwotawiki/tag/SCP",
    "https://w.atwiki.jp/aniwotawiki/tag/SCP-JP",
    "https://w.atwiki.jp/aniwotawiki/tag/SCP%20Foundation",
]


def collect_aniwota(entries: dict[str, dict[str, str]]) -> int:
    added = 0
    for base_tag_url in ANIWOTA_TAG_URLS:
        seen_pages: set[int] = set()
        to_visit = [1]
        while to_visit:
            page_num = to_visit.pop(0)
            if page_num in seen_pages or page_num > 40:
                continue
            seen_pages.add(page_num)
            url = base_tag_url if page_num == 1 else f"{base_tag_url}?p={page_num}"
            try:
                html = _fetch(url)
            except Exception:
                continue

            for p_str in re.findall(r"[?&]p=(\d+)", html):
                p_int = int(p_str)
                if p_int not in seen_pages and p_int not in to_visit and 1 <= p_int <= 40:
                    to_visit.append(p_int)

            for href, text in re.findall(
                r'href="((?:https?:)?//w\.atwiki\.jp/aniwotawiki/pages/\d+\.html|/aniwotawiki/pages/\d+\.html)"[^>]*>([^<]+)</a>',
                html,
            ):
                if href.startswith("//"):
                    full_url = "https:" + href
                elif href.startswith("/"):
                    full_url = "https://w.atwiki.jp" + href
                else:
                    full_url = href.replace("http://", "https://", 1)

                codes = SCP_CODE_FINDALL_RE.findall(text)
                for code in codes:
                    aid = _normalize_id(code)
                    if "aniwota" not in entries.get(aid, {}):
                        added += 1
                    _add_entry(entries, aid, "aniwota", full_url)

            to_visit.sort()
            if to_visit:
                time.sleep(0.1)
    return added


def collect_pixiv(entries: dict[str, dict[str, str]]) -> int:
    added = 0
    for title in PIXIV_INDEX_PAGES:
        url = "https://dic.pixiv.net/a/" + urllib.parse.quote(title)
        try:
            html = _fetch(url)
        except Exception:
            continue
        # Inspect full <a ...> tags to strictly exclude redlinks (text-dlink-none).
        for m in re.finditer(r'<a\b([^>]*href="/a/([^"\'#?<>]+)"[^>]*)>', html):
            attrs = m.group(1)
            if "text-dlink-none" in attrs:
                continue
            slug = urllib.parse.unquote(m.group(2)).strip()
            if not SCP_CODE_EXACT_RE.match(slug):
                continue
            aid = _normalize_id(slug)
            direct_url = "https://dic.pixiv.net/a/" + urllib.parse.quote(slug)
            if "pixiv" not in entries.get(aid, {}):
                added += 1
            _add_entry(entries, aid, "pixiv", direct_url)
        time.sleep(0.15)
    return added


def collect_nicopedia(entries: dict[str, dict[str, str]]) -> int:
    added = 0
    for title in ("SCP+Foundation",):
        url = f"https://dic.nicovideo.jp/a/{title}"
        try:
            html = _fetch(url)
        except Exception:
            continue
        for m in re.finditer(r'<a\b([^>]*href="/a/([^"\'#?<>]+)"[^>]*)>', html):
            attrs = m.group(1)
            if "auto-hdn" in attrs:
                continue
            slug = urllib.parse.unquote(m.group(2)).strip()
            if not SCP_CODE_EXACT_RE.match(slug):
                continue
            aid = _normalize_id(slug)
            direct_url = "https://dic.nicovideo.jp/a/" + urllib.parse.quote(slug.upper())
            if "nicopedia" not in entries.get(aid, {}):
                added += 1
            _add_entry(entries, aid, "nicopedia", direct_url)
    return added


def collect_scpdeclassified(entries: dict[str, dict[str, str]]) -> int:
    try:
        html = _fetch("https://scp-wiki.wikidot.com/scpdeclassified")
    except Exception:
        return 0
    start_idx = html.find('id="page-content"')
    content = html[start_idx:] if start_idx != -1 else html

    dedicated: dict[str, str] = {}
    multi: dict[str, str] = {}
    pattern = re.compile(
        r'href="(https?://(?:www\.|old\.)?(?:reddit\.com/r/SCPDeclassified/comments/[^"]+|redd\.it/[a-z0-9]+)|https?://scp-wiki\.wikidot\.com/[^"]*declass[^"]*)"[^>]*>(.*?)</a>',
        re.IGNORECASE | re.DOTALL,
    )
    for href, inner in pattern.findall(content):
        plain = re.sub(r"<[^>]+>", " ", inner)
        clean_url = href.replace("http://", "https://", 1).replace("old.reddit.com", "www.reddit.com", 1)
        codes = SCP_CODE_FINDALL_RE.findall(plain)
        if not codes:
            m = re.search(r"scp(\d{3,4})declass", clean_url, re.IGNORECASE)
            if m:
                codes = [f"SCP-{m.group(1)}"]
        unique_ids = list(dict.fromkeys(_normalize_id(c) for c in codes))
        if len(unique_ids) == 1:
            dedicated.setdefault(unique_ids[0], clean_url)
        elif 1 < len(unique_ids) <= 4:
            for aid in unique_ids:
                multi.setdefault(aid, clean_url)

    added = 0
    for aid, url in {**multi, **dedicated}.items():
        if "scpdeclassified" not in entries.get(aid, {}):
            added += 1
        _add_entry(entries, aid, "scpdeclassified", url)
    return added


def build_index(output_path: Path) -> dict[str, Any]:
    entries: dict[str, dict[str, str]] = {}
    aniwota_count = collect_aniwota(entries)
    pixiv_count = collect_pixiv(entries)
    nico_count = collect_nicopedia(entries)
    declass_count = collect_scpdeclassified(entries)

    sorted_entries = {k: entries[k] for k in sorted(entries)}
    payload = {
        "schemaVersion": 1,
        "generatedAt": datetime.now(JST).strftime("%Y-%m-%d"),
        "counts": {
            "total": len(sorted_entries),
            "aniwota": aniwota_count,
            "pixiv": pixiv_count,
            "nicopedia": nico_count,
            "scpdeclassified": declass_count,
        },
        "entries": sorted_entries,
    }
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(
        json.dumps(payload, ensure_ascii=False, separators=(",", ":")) + "\n",
        encoding="utf-8",
    )
    return payload


def main() -> None:
    parser = argparse.ArgumentParser(description="Build verified direct explainer URL index.")
    parser.add_argument("--output", type=Path, default=DEFAULT_OUTPUT)
    args = parser.parse_args()
    payload = build_index(args.output)
    print(f"wrote {payload['counts']} to {args.output}")


if __name__ == "__main__":
    main()
