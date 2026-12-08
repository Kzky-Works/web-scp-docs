#!/usr/bin/env python3
"""Build a verified direct-URL explainer index (assets/explainer-index.json).

Collects ONLY real, existing direct explainer URLs (never search pages!)
across multiple languages and trusted formats:
  - JP: AniWota Wiki, Pixiv Encyclopedia, Niconico Pedia, 404studio (YouTube),
        Sally's Room (YouTube), plus optional assets/curated-explainers.json (note / blogs)
  - EN: r/SCPDeclassified, The Exploring Series (YouTube), The Volgun (YouTube), Site-42 (YouTube)
  - KO: Namuwiki (나무위키, excluding not-exist redlinks)
  - ZH: Moegirlpedia (萌娘百科, excluding redlinks)
  - DE: SCP Foundation DE (Official YouTube)
  - IT: L'Archivio SCP del Dr. D. Ferdinand (YouTube)
  - FR: Archives Fondation SCP (YouTube)
  - RU: Протоколы SCP / SCP Protocols (YouTube)
  - PL: piofli (YouTube)
  - CS: Nadační Archivy (YouTube)
  - TR: SCP Türkiye (YouTube)
  - VI: SCP Foundation Vietnam (YouTube)
"""
from __future__ import annotations

import argparse
import json
import re
import time
import urllib.parse
import urllib.request
from datetime import datetime, timedelta, timezone
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_OUTPUT = ROOT / "assets" / "explainer-index.json"
CURATED_PATH = ROOT / "assets" / "curated-explainers.json"
JST = timezone(timedelta(hours=9))
USER_AGENT = "SCPDocsLinkVerifier/1.0 (+https://scpdocs.link)"
YT_HEADERS = {
    "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36",
    "Accept-Language": "en-US,en;q=0.9,ja;q=0.8",
}

SCP_CODE_FINDALL_RE = re.compile(
    r"\bSCP-(?:[A-Z]{2,3}-)?\d{3,4}(?:-[A-Z0-9]{1,4})*\b",
    re.IGNORECASE,
)
SCP_CODE_EXACT_RE = re.compile(
    r"^SCP-(?:[A-Z]{2,3}-)?\d{3,4}(?:-[A-Z0-9]{1,4})*$",
    re.IGNORECASE,
)

ANIWOTA_TAG_URLS = [
    "https://w.atwiki.jp/aniwotawiki/tag/SCP%E8%B2%A1%E5%9B%A3",
    "https://w.atwiki.jp/aniwotawiki/tag/SCP",
    "https://w.atwiki.jp/aniwotawiki/tag/SCP-JP",
    "https://w.atwiki.jp/aniwotawiki/tag/SCP%20Foundation",
]

PIXIV_INDEX_PAGES = [
    "SCPオブジェクト",
    "SCPオブジェクト(日本支部)",
    "SCPオブジェクト(韓国支部)",
    "SCP財団中国支部",
    "SCP財団",
]

NAMUWIKI_CATEGORIES = [
    "분류:SCP",
    "분류:SCP-001~999",
    "분류:SCP-1000~1999",
    "분류:SCP-2000~2999",
    "분류:SCP-3000~3999",
    "분류:SCP-4000~4999",
    "분류:SCP-5000~5999",
    "분류:SCP-6000~6999",
    "분류:SCP-7000~7999",
    "분류:SCP-8000~8999",
    "분류:SCP-KO",
    "분류:SCP-JP",
    "SCP 재단",
]

YT_SOURCES: list[tuple[str, list[str]]] = [
    (
        "yt_exploring",
        [
            "https://www.youtube.com/playlist?list=PL-aprpylMuCdmFGRXxvwAgu3gc491RzIL",
            "https://www.youtube.com/playlist?list=PL-aprpylMuCduBKq0NJGoQtq7toyEvePb",
            "https://www.youtube.com/playlist?list=PL-aprpylMuCfGXPSueyKveDR9IkYelWiD",
            "https://www.youtube.com/playlist?list=PL-aprpylMuCfkKuq1Sew11jtgwk4_5ADi",
            "https://www.youtube.com/playlist?list=PL-aprpylMuCfjzn0lWlxU3i8ht4YIZn04",
            "https://www.youtube.com/@TheExploringSeries/videos",
        ],
    ),
    (
        "yt_volgun",
        [
            "https://www.youtube.com/playlist?list=PLn1zQHoepHMLmhrHSKsRDQg8my2-GsW3x",
            "https://www.youtube.com/playlist?list=PLn1zQHoepHMKwVg5RyvweElUsE_Af1dce",
            "https://www.youtube.com/playlist?list=PLn1zQHoepHMJZxjGwcPedjRFlwJB0rvXZ",
            "https://www.youtube.com/@TheVolgun/videos",
        ],
    ),
    (
        "yt_404studio",
        [
            "https://www.youtube.com/@404studio_scp/videos",
            "https://www.youtube.com/@404studio_scp/playlists",
        ],
    ),
    (
        "yt_sally",
        [
            "https://www.youtube.com/playlist?list=PLUCyZaflqyRKdbcqtophwvYjaysWw-28q",
            "https://www.youtube.com/@SallySCP/videos",
        ],
    ),
    (
        "yt_de_official",
        [
            "https://www.youtube.com/playlist?list=PL1njPWtjyXyQ6xlaDI5GhFofMzPr4eQts",
            "https://www.youtube.com/playlist?list=PL1njPWtjyXyQJw6Jp6dp7boASyrZbBGs_",
            "https://www.youtube.com/playlist?list=PL1njPWtjyXyRgsHs9w7bB4RyCT8unpQjd",
            "https://www.youtube.com/playlist?list=PL1njPWtjyXyQwhOTf1lwjsur76zguSnbX",
            "https://www.youtube.com/playlist?list=PL1njPWtjyXyQ5ktGdWJclvlHFjA6AGuMU",
            "https://www.youtube.com/playlist?list=PL1njPWtjyXyQ8cVIRIvjKX60QXbulSMtF",
            "https://www.youtube.com/playlist?list=PL1njPWtjyXyQ0MvpiMO2OJ91jSp55rcSr",
            "https://www.youtube.com/playlist?list=PL1njPWtjyXyRiZ9Yj-sToa1PqWW8X4Q3Q",
            "https://www.youtube.com/playlist?list=PL1njPWtjyXyQ33lYnKWsJ3-0zxBJUes5d",
            "https://www.youtube.com/playlist?list=PL1njPWtjyXyRXFhjdbUCrp7spg598OuyH",
            "https://www.youtube.com/@SCPFoundationDE/videos",
        ],
    ),
    (
        "yt_it_ferdinand",
        [
            "https://www.youtube.com/playlist?list=PLm-wV1TLncDeGeM8mS6uFruIqFzaRYvNs",
            "https://www.youtube.com/playlist?list=PLm-wV1TLncDeZ9YGFOcV1wpliYOf4aKy5",
            "https://www.youtube.com/playlist?list=PLm-wV1TLncDd_uu9UiM0NEarDIPQGWs95",
            "https://www.youtube.com/playlist?list=PLm-wV1TLncDcZfAqugEWDfJnOJ63JlEC8",
            "https://www.youtube.com/playlist?list=PLm-wV1TLncDe1RIB2jGYtFQkSzYD5-Cfq",
            "https://www.youtube.com/@ArchivioDDF/videos",
        ],
    ),
    (
        "yt_fr_archives",
        [
            "https://www.youtube.com/playlist?list=PLgxz6GBtFUJOEJktPnoDK-yr7kcXv8pBR",
            "https://www.youtube.com/playlist?list=PLgxz6GBtFUJMLRA3QnPwVlTP3XM0PzmvE",
            "https://www.youtube.com/@ArchivesFondationSCP/videos",
        ],
    ),
    (
        "yt_ru_protocols",
        [
            "https://www.youtube.com/playlist?list=PL4tSt0DzzuTwMJb3K0lDFQiW4ct7B2HYe",
            "https://www.youtube.com/playlist?list=PL4tSt0DzzuTyfWvJ191DAnaiyS0gCj19x",
            "https://www.youtube.com/playlist?list=PL4tSt0DzzuTwtqYyJRJPiuD4EpOLfPc1a",
            "https://www.youtube.com/@SCPprotocols/videos",
        ],
    ),
    (
        "yt_pl_piofli",
        [
            "https://www.youtube.com/playlist?list=PLw7mGWsRc0umSuVr_qHIEFSt_RqHGK5du",
            "https://www.youtube.com/playlist?list=PLw7mGWsRc0ukFL6UJhJ4_t4-NvIx-WJIo",
            "https://www.youtube.com/playlist?list=PLw7mGWsRc0ungFh1ZzfO4koLqcvAzbKaM",
            "https://www.youtube.com/@piofli/videos",
        ],
    ),
    (
        "yt_site42",
        [
            "https://www.youtube.com/@Site_42/videos",
            "https://www.youtube.com/@Site_42/playlists",
        ],
    ),
    (
        "yt_cs_archivy",
        [
            "https://www.youtube.com/@SCPARCHIVY/videos",
            "https://www.youtube.com/@SCPARCHIVY/playlists",
        ],
    ),
    (
        "yt_tr_scptr",
        [
            "https://www.youtube.com/@SCPT%C3%BCrkiye/videos",
            "https://www.youtube.com/@SCPT%C3%BCrkiye/playlists",
        ],
    ),
    (
        "yt_vn_official",
        [
            "https://www.youtube.com/@SCPFoundationVietnam/videos",
            "https://www.youtube.com/@SCPFoundationVietnam/playlists",
        ],
    ),
]


def _fetch(url: str, *, headers: dict[str, str] | None = None) -> str:
    req = urllib.request.Request(url, headers=headers or {"User-Agent": USER_AGENT})
    with urllib.request.urlopen(req, timeout=15) as resp:
        return resp.read().decode("utf-8", errors="ignore")


def _normalize_id(code: str) -> str:
    return re.sub(r"\s+", "-", code.strip()).lower()


def _add_entry(entries: dict[str, dict[str, Any]], article_id: str, source: str, url: str) -> bool:
    aid = _normalize_id(article_id)
    if not aid or not url.startswith("https://"):
        return False
    bucket = entries.setdefault(aid, {})
    if source in bucket:
        return False
    bucket[source] = url
    return True


def collect_aniwota(entries: dict[str, dict[str, Any]]) -> int:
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

                for code in SCP_CODE_FINDALL_RE.findall(text):
                    if _add_entry(entries, code, "aniwota", full_url):
                        added += 1

            to_visit.sort()
            if to_visit:
                time.sleep(0.1)
    return added


def collect_pixiv(entries: dict[str, dict[str, Any]]) -> int:
    added = 0
    for title in PIXIV_INDEX_PAGES:
        url = "https://dic.pixiv.net/a/" + urllib.parse.quote(title)
        try:
            html = _fetch(url)
        except Exception:
            continue
        for m in re.finditer(r'<a\b([^>]*href="/a/([^"\'#?<>]+)"[^>]*)>', html):
            if "text-dlink-none" in m.group(1):
                continue
            slug = urllib.parse.unquote(m.group(2)).strip()
            if not SCP_CODE_EXACT_RE.match(slug):
                continue
            direct_url = "https://dic.pixiv.net/a/" + urllib.parse.quote(slug)
            if _add_entry(entries, slug, "pixiv", direct_url):
                added += 1
        time.sleep(0.15)
    return added


def collect_nicopedia(entries: dict[str, dict[str, Any]]) -> int:
    added = 0
    for title in ("SCP+Foundation",):
        url = f"https://dic.nicovideo.jp/a/{title}"
        try:
            html = _fetch(url)
        except Exception:
            continue
        for m in re.finditer(r'<a\b([^>]*href="/a/([^"\'#?<>]+)"[^>]*)>', html):
            if "auto-hdn" in m.group(1):
                continue
            slug = urllib.parse.unquote(m.group(2)).strip()
            if not SCP_CODE_EXACT_RE.match(slug):
                continue
            direct_url = "https://dic.nicovideo.jp/a/" + urllib.parse.quote(slug.upper())
            if _add_entry(entries, slug, "nicopedia", direct_url):
                added += 1
    return added


def collect_scpdeclassified(entries: dict[str, dict[str, Any]]) -> int:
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
        if _add_entry(entries, aid, "scpdeclassified", url):
            added += 1
    return added


def collect_namuwiki(entries: dict[str, dict[str, Any]]) -> int:
    added = 0
    for title in NAMUWIKI_CATEGORIES:
        url = "https://namu.wiki/w/" + urllib.parse.quote(title)
        try:
            html = _fetch(url)
        except Exception:
            continue
        for m in re.finditer(r"<a\b([^>]*href=['\"]/w/([^'\"#?<>]+)['\"][^>]*)>", html):
            if "not-exist" in m.group(1):
                continue
            slug = urllib.parse.unquote(m.group(2)).strip()
            if not SCP_CODE_EXACT_RE.match(slug):
                continue
            direct_url = "https://namu.wiki/w/" + urllib.parse.quote(slug.upper())
            if _add_entry(entries, slug, "namuwiki", direct_url):
                added += 1
        time.sleep(0.15)
    return added


def collect_moegirl(entries: dict[str, dict[str, Any]]) -> int:
    added = 0
    for title in ("SCP基金会",):
        url = "https://zh.moegirl.org.cn/" + urllib.parse.quote(title)
        try:
            html = _fetch(url)
        except Exception:
            continue
        for m in re.finditer(r'<a\b([^>]*href="/(SCP-[A-Za-z0-9-]+)"[^>]*)>', html, re.IGNORECASE):
            if 'class="new"' in m.group(1) or "redlink=1" in m.group(1):
                continue
            slug = urllib.parse.unquote(m.group(2)).strip()
            if not SCP_CODE_EXACT_RE.match(slug):
                continue
            direct_url = "https://zh.moegirl.org.cn/" + urllib.parse.quote(slug.upper())
            if _add_entry(entries, slug, "moegirl", direct_url):
                added += 1
    return added


def _extract_yt_lockups(obj: Any, videos: list[tuple[str, str]], playlists: list[str]) -> None:
    if isinstance(obj, dict):
        if "lockupViewModel" in obj:
            l = obj["lockupViewModel"]
            cid = str(l.get("contentId", ""))
            title = str(l.get("metadata", {}).get("lockupMetadataViewModel", {}).get("title", {}).get("content", ""))
            if len(cid) == 11 and title:
                videos.append((cid, title))
            elif cid.startswith("PL") and "scp" in title.lower():
                playlists.append(cid)
        if "playlistVideoRenderer" in obj:
            r = obj["playlistVideoRenderer"]
            vid = str(r.get("videoId", ""))
            title = "".join(str(x.get("text", "")) for x in r.get("title", {}).get("runs", []))
            if len(vid) == 11 and title:
                videos.append((vid, title))
        if "videoRenderer" in obj:
            r = obj["videoRenderer"]
            vid = str(r.get("videoId", ""))
            title = "".join(str(x.get("text", "")) for x in r.get("title", {}).get("runs", []))
            if len(vid) == 11 and title:
                videos.append((vid, title))
        for v in obj.values():
            _extract_yt_lockups(v, videos, playlists)
    elif isinstance(obj, list):
        for v in obj:
            _extract_yt_lockups(v, videos, playlists)


def collect_youtube_source(entries: dict[str, dict[str, Any]], source_key: str, urls: list[str]) -> int:
    videos: list[tuple[str, str]] = []
    extra_playlists: list[str] = []
    seen_urls: set[str] = set()

    def scan(url: str) -> None:
        if url in seen_urls:
            return
        seen_urls.add(url)
        try:
            html = _fetch(url, headers=YT_HEADERS)
        except Exception:
            return
        m = re.search(r"var ytInitialData\s*=\s*(\{.*?\});\s*</script>", html, re.DOTALL)
        if not m:
            return
        try:
            data = json.loads(m.group(1))
        except json.JSONDecodeError:
            return
        _extract_yt_lockups(data, videos, extra_playlists)
        time.sleep(0.15)

    for url in urls:
        scan(url)
    # Also scan up to 6 discovered SCP playlists (e.g., from @404studio_scp/playlists)
    for pid in dict.fromkeys(extra_playlists):
        if len(seen_urls) >= len(urls) + 6:
            break
        scan(f"https://www.youtube.com/playlist?list={pid}")

    # Prefer dedicated single-SCP videos over multi-SCP compilations or reactions.
    dedicated: dict[str, str] = {}
    for vid, title in dict.fromkeys(videos):
        low = title.lower()
        if any(marker in title for marker in ("総集編", "選】", "まとめ")) or any(
            marker in low for marker in ("tier list", "compilation", "reacción")
        ):
            continue
        codes = list(dict.fromkeys(_normalize_id(c) for c in SCP_CODE_FINDALL_RE.findall(title)))
        if len(codes) == 1:
            dedicated.setdefault(codes[0], f"https://www.youtube.com/watch?v={vid}")

    added = 0
    for aid, video_url in dedicated.items():
        if _add_entry(entries, aid, source_key, video_url):
            added += 1
    return added


def merge_curated(entries: dict[str, dict[str, Any]]) -> int:
    if not CURATED_PATH.exists():
        return 0
    curated = json.loads(CURATED_PATH.read_text(encoding="utf-8"))
    added = 0
    for aid, links in curated.get("entries", {}).items():
        norm_id = _normalize_id(aid)
        if not norm_id or not isinstance(links, list):
            continue
        valid = [
            {"lang": str(item.get("lang", "ja")), "label": str(item["label"]), "url": str(item["url"])}
            for item in links
            if isinstance(item, dict) and str(item.get("url", "")).startswith("https://") and item.get("label")
        ]
        if valid:
            entries.setdefault(norm_id, {})["curated"] = valid
            added += len(valid)
    return added


def build_index(output_path: Path) -> dict[str, Any]:
    entries: dict[str, dict[str, Any]] = {}
    counts: dict[str, int] = {}
    counts["aniwota"] = collect_aniwota(entries)
    counts["pixiv"] = collect_pixiv(entries)
    counts["nicopedia"] = collect_nicopedia(entries)
    counts["scpdeclassified"] = collect_scpdeclassified(entries)
    counts["namuwiki"] = collect_namuwiki(entries)
    counts["moegirl"] = collect_moegirl(entries)
    for source_key, urls in YT_SOURCES:
        counts[source_key] = collect_youtube_source(entries, source_key, urls)
    counts["curated"] = merge_curated(entries)

    sorted_entries = {k: entries[k] for k in sorted(entries)}
    counts["total"] = len(sorted_entries)
    payload = {
        "schemaVersion": 2,
        "generatedAt": datetime.now(JST).strftime("%Y-%m-%d"),
        "counts": counts,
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
