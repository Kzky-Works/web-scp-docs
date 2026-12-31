#!/usr/bin/env python3
"""Build daily fresh SCP feeds (New Arrivals, Trending, Daily Pick) for all 17 locales + RSS.

Reads public metadata manifests from data-scp-docs/list/<branch>/ (no article bodies),
filters out deletion notices, drafts, fragments, and admin/hub pages, and outputs:
  - assets/fresh-feed.json (all 17 locales, compact)
  - feed.xml (English RSS 2.0)
  - feed-ja.xml (Japanese RSS 2.0)
"""
from __future__ import annotations

import argparse
import base64
import hashlib
import html
import json
import re
from datetime import datetime, timedelta, timezone
from email.utils import format_datetime
from pathlib import Path
from typing import Any
from xml.sax.saxutils import escape as xml_escape

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_DATA_ROOT = ROOT.parent / "data-scp-docs" / "list"
DEFAULT_OUTPUT = ROOT / "assets" / "fresh-feed.json"
BASE_URL = "https://scpdocs.link"
JST = timezone(timedelta(hours=9))

LOCALE_BRANCHES: dict[str, str] = {
    "en": "en",
    "ja": "jp",
    "fr": "fr",
    "ru": "ru",
    "ko": "ko",
    "es": "es",
    "pl": "pl",
    "cs": "cs",
    "de": "de",
    "it": "it",
    "pt-BR": "pt",
    "th": "th",
    "vi": "vn",
    "zh-Hans": "cn",
    "zh-Hant": "zh-tr",
    "tr": "tr",
    "id": "id",
}

KIND_LABELS_JA: dict[str, str] = {
    "manifest_scp-jp.json": "SCP-JP",
    "manifest_scp-main.json": "翻訳SCP",
    "manifest_scp-int.json": "SCP-INT",
    "manifest_tales.json": "Tale",
    "manifest_gois.json": "GoI",
    "manifest_scp-ex.json": "SCP-EX",
    "manifest_jokes.json": "Joke SCP",
}

EXCLUDED_TAGS = {
    "削除通知", "deletion-notice", "in-deletion", "in-rewrite", "_crom-hidden",
    "admin", "author", "著者ページ", "ページタイプ", "hub", "ハブ", "metadata",
    "メタデータ", "splash", "workbench", "sandbox", "theme", "component",
    "redirect", "essay", "guide", "template", "artwork", "アートワーク",
    "contest", "コンテスト", "news", "forum",
}

STRUCTURAL_TAGS = {
    "scp", "tale", "goi-format", "canon", "jp", "en", "fr", "ru", "ko", "es", "pl",
    "cs", "de", "it", "pt", "th", "vn", "cn", "zh", "tr", "id", "int",
    "international", "translated", "original", "supplement", "co-authored",
    "featured", "注目記事", "注目の翻訳記事", "合作", "合同編集",
}

OBJECT_CLASSES = (
    "safe", "euclid", "keter", "thaumiel", "neutralized", "explained",
    "apollyon", "archon", "ticonderoga", "esoteric-class",
)

BAD_ID_PREFIXES = (
    "fragment:", "component:", "theme:", "system:", "forum:", "nav:", "adult:",
    "deleted:", "draft:", "sandbox:", "art:", "artwork:", "author:",
)

BAD_TITLE_RE = re.compile(r"^(?:削除|deleted|untitled|test\b|\d+\s*$)", re.IGNORECASE)
SCP_CODE_RE = re.compile(r"^scp-[a-z0-9-]+$", re.IGNORECASE)


BLANK_THUMB_SUFFIX = "/local--files/nav:side/blank.png"


def _clean_img_url(raw: Any) -> str | None:
    if not isinstance(raw, str):
        return None
    url = raw.strip()
    if not url:
        return None
    if url.startswith("http://"):
        url = "https://" + url.removeprefix("http://")
    if not url.startswith("https://"):
        return None
    if url.split("?", 1)[0].split("#", 1)[0].lower().endswith(BLANK_THUMB_SUFFIX):
        return None
    return url


def _clean_desc(raw: Any, max_len: int = 120) -> str | None:
    if not isinstance(raw, str):
        return None
    text = re.sub(r"\s+", " ", html.unescape(raw)).strip()
    if not text:
        return None
    if len(text) > max_len:
        return text[: max_len - 1].rstrip() + "…"
    return text


def _has_descriptive_title(item: dict[str, Any]) -> bool:
    t = item["title"].strip().lower()
    i = item["id"].strip().lower()
    return bool(t and t != i and t.replace(" ", "-") != i)


def _route_url(url: str) -> str:
    route_id = hashlib.sha256(url.encode("utf-8")).hexdigest()[:24]
    source = base64.urlsafe_b64encode(url.encode("utf-8")).decode("ascii").rstrip("=")
    return f"open/?id={route_id}&source={source}"


def _parse_timestamp(value: Any) -> int | None:
    if value is None or value == "":
        return None
    if isinstance(value, (int, float)):
        ts = int(value)
        return ts if ts > 946684800 else None  # after 2000-01-01
    if isinstance(value, str):
        s = value.strip()
        if s.isdigit():
            ts = int(s)
            return ts if ts > 946684800 else None
        try:
            dt = datetime.fromisoformat(s.replace("Z", "+00:00"))
            return int(dt.timestamp())
        except ValueError:
            return None
    return None


def _clean_title(raw: str) -> str:
    text = re.sub(r"\s+", " ", str(raw or "")).strip()
    return text


def _is_valid_title(title: str) -> bool:
    if not title or len(title) < 2:
        return False
    if title.endswith((":", "：")):
        return False
    if BAD_TITLE_RE.match(title):
        return False
    return True


def _display_tags(tags: list[str]) -> list[str]:
    out: list[str] = []
    seen: set[str] = set()
    for tag in tags:
        t = str(tag or "").strip()
        low = t.lower()
        if not t or t.startswith("_") or len(t) > 24:
            continue
        if low in EXCLUDED_TAGS or low in STRUCTURAL_TAGS or low in OBJECT_CLASSES:
            continue
        if low in seen:
            continue
        seen.add(low)
        out.append(t)
        if len(out) >= 3:
            break
    return out


def _kind_for_manifest(filename: str, locale: str, branch: str) -> str:
    if locale == "ja" and filename in KIND_LABELS_JA:
        return KIND_LABELS_JA[filename]
    if "tales" in filename:
        return "Tale"
    if "gois" in filename:
        return "GoI"
    if "jokes" in filename:
        return "Joke SCP"
    if "scp-ex" in filename:
        return "SCP-EX"
    if "scp-int" in filename or "scp-international" in filename:
        return "SCP-INT"
    if f"scp-{branch}" in filename and branch != "en":
        return f"SCP-{branch.upper()}"
    return "SCP"


def _normalize_url(url: str) -> str:
    u = str(url or "").strip()
    if u.startswith("http://"):
        u = "https://" + u.removeprefix("http://")
    return u


def _format_id_display(article_id: str) -> str:
    if SCP_CODE_RE.match(article_id):
        return article_id.upper()
    return article_id


def _load_branch_pool(branch_dir: Path, locale: str, branch: str) -> tuple[dict[str, dict[str, Any]], list[dict[str, Any]], str | None]:
    manifest_files = sorted(
        p.name
        for p in branch_dir.glob("manifest_*.json")
        if any(
            token in p.name
            for token in (
                "manifest_scp-",
                "manifest_tales.json",
                "manifest_gois.json",
                "manifest_jokes.json",
            )
        )
        and "scp001" not in p.name
    )

    pool: dict[str, dict[str, Any]] = {}
    generated_dates: list[str] = []

    for filename in manifest_files:
        path = branch_dir / filename
        if not path.exists():
            continue
        payload = json.loads(path.read_text(encoding="utf-8"))
        if payload.get("generatedAt"):
            generated_dates.append(str(payload["generatedAt"]))
        metadata = payload.get("metadata", {})
        kind = _kind_for_manifest(filename, locale, branch)
        is_branch_original = f"scp-{branch}" in filename

        for entry in payload.get("entries", []):
            article_id = str(entry.get("i", "")).strip().lower()
            if not article_id or article_id.startswith(BAD_ID_PREFIXES) or ":" in article_id:
                continue
            url = _normalize_url(entry.get("u", ""))
            if not url.startswith("https://"):
                continue
            title = _clean_title(entry.get("t", ""))
            if not _is_valid_title(title):
                continue

            meta = metadata.get(article_id, {})
            raw_tags = [str(tag) for tag in meta.get("g", []) if isinstance(tag, str)]
            tag_set_lower = {t.lower() for t in raw_tags}
            if tag_set_lower & EXCLUDED_TAGS:
                continue

            score = int(meta.get("os") or 0)
            created_at = _parse_timestamp(meta.get("ct"))
            last_updated = _parse_timestamp(meta.get("lu"))
            characters = int(meta.get("cc") or 0)
            obj_class = next((c for c in OBJECT_CLASSES if c in tag_set_lower), None)
            if not obj_class and isinstance(meta.get("c"), str):
                c_low = meta["c"].strip().lower()
                if c_low in OBJECT_CLASSES:
                    obj_class = c_low

            item = {
                "id": article_id,
                "code": _format_id_display(article_id),
                "title": title,
                "url": url,
                "openUrl": _route_url(url),
                "kind": kind,
                "score": score,
                "characters": characters,
                "objectClass": obj_class,
                "tags": _display_tags(raw_tags),
                "createdAt": created_at,
                "lastUpdated": last_updated,
                "isOriginal": is_branch_original,
                "img": _clean_img_url(meta.get("img")),
                "desc": _clean_desc(meta.get("desc")),
            }
            existing = pool.get(article_id)
            if existing is None:
                pool[article_id] = item
            else:
                # Preserve descriptive title over bare ID, and take best score/createdAt.
                best_title = (
                    item["title"]
                    if _has_descriptive_title(item) and not _has_descriptive_title(existing)
                    else existing["title"]
                    if _has_descriptive_title(existing)
                    else item["title"]
                )
                winner = item if (item["score"] > existing["score"]) or (
                    item["createdAt"] and not existing["createdAt"]
                ) else existing
                merged = {**winner, "title": best_title}
                if not merged.get("createdAt") and existing.get("createdAt"):
                    merged["createdAt"] = existing["createdAt"]
                if not merged.get("createdAt") and item.get("createdAt"):
                    merged["createdAt"] = item["createdAt"]
                pool[article_id] = merged

    recent_entries: list[dict[str, Any]] = []
    recent_path = branch_dir / "manifest_recent.json"
    if recent_path.exists():
        rec_payload = json.loads(recent_path.read_text(encoding="utf-8"))
        if rec_payload.get("generatedAt"):
            generated_dates.append(str(rec_payload["generatedAt"]))
        for entry in rec_payload.get("entries", []):
            article_id = str(entry.get("i", "")).strip().lower()
            raw_kind = str(entry.get("k") or "").strip().lower()
            if (
                not article_id
                or ":" in article_id
                or article_id.startswith(BAD_ID_PREFIXES)
                or raw_kind in {"untagged", "author", "hub", "theme", "component", "artwork"}
            ):
                continue
            url = _normalize_url(entry.get("u", ""))
            if not url.startswith("https://"):
                continue
            created_at = _parse_timestamp(entry.get("createdAt"))
            base_item = pool.get(article_id)
            if base_item:
                if base_item["score"] < 0:
                    continue
                merged = {**base_item}
                if created_at and not merged.get("createdAt"):
                    merged["createdAt"] = created_at
                recent_entries.append(merged)
            else:
                title = _clean_title(entry.get("t", ""))
                if not _is_valid_title(title) or "\n" in str(entry.get("t", "")):
                    continue
                # Skip entries whose title looks like raw score or blank noise.
                if re.fullmatch(r"[\d\s+\-]+", title):
                    continue
                kind_label = (
                    "Tale" if raw_kind == "tale"
                    else "GoI" if raw_kind == "goi"
                    else "SCP"
                )
                recent_entries.append(
                    {
                        "id": article_id,
                        "code": _format_id_display(article_id),
                        "title": title,
                        "url": url,
                        "openUrl": _route_url(url),
                        "kind": kind_label,
                        "score": None,
                        "characters": 0,
                        "objectClass": None,
                        "tags": [],
                        "createdAt": created_at,
                        "lastUpdated": created_at,
                        "isOriginal": False,
                    }
                )

    latest_gen = max(generated_dates) if generated_dates else None
    return pool, recent_entries, latest_gen


def _compact_item(item: dict[str, Any]) -> dict[str, Any]:
    ts = item.get("createdAt") or item.get("lastUpdated")
    date_str = (
        datetime.fromtimestamp(ts, tz=JST).strftime("%Y-%m-%d")
        if isinstance(ts, int)
        else ""
    )
    out: dict[str, Any] = {
        "id": item["id"],
        "code": item["code"],
        "title": item["title"],
        "url": item["url"],
        "openUrl": item["openUrl"],
        "kind": item["kind"],
        "date": date_str,
    }
    if item.get("score") is not None:
        out["score"] = int(item["score"])
    if item.get("objectClass"):
        out["objectClass"] = item["objectClass"]
    if item.get("tags"):
        out["tags"] = item["tags"][:3]
    if item.get("characters"):
        out["characters"] = int(item["characters"])
    if item.get("img"):
        out["img"] = item["img"]
    if item.get("desc"):
        out["desc"] = item["desc"]
    return out


def _pick_branch_new_items(
    pool: dict[str, dict[str, Any]],
    recent_entries: list[dict[str, Any]],
    *,
    locale: str,
    branch: str,
    branch_only: bool = False,
) -> list[dict[str, Any]]:
    all_items = list(pool.values())
    branch_tag = f"-{branch}" if branch != "en" else ""
    branch_kind_prefix = f"SCP-{branch.upper()}"

    def is_local_original(item: dict[str, Any]) -> bool:
        if branch == "en":
            return item["kind"] in {"SCP", "Tale", "GoI", "SCP-EX", "Joke SCP"}
        if item.get("isOriginal"):
            return True
        if item["kind"] == branch_kind_prefix:
            return True
        if branch_tag and item["id"].endswith(branch_tag):
            return True
        return False

    new_items: list[dict[str, Any]] = []
    seen: set[str] = set()

    if locale == "ja":
        jp_dated = [
            a for a in all_items
            if a.get("createdAt")
            and (a.get("score") or 0) >= 10
            and (not branch_only or is_local_original(a))
        ]
        jp_dated.sort(key=lambda x: (x["createdAt"], x["score"]), reverse=True)
        for item in jp_dated:
            if item["id"] in seen:
                continue
            seen.add(item["id"])
            new_items.append(item)
            if len(new_items) >= 6:
                break
    else:
        filtered_recent = [
            e for e in recent_entries
            if (not branch_only or is_local_original(e))
        ]
        scored_recent = [e for e in filtered_recent if (e.get("score") or 0) >= 5]
        other_recent = [e for e in filtered_recent if e.get("score") is None or 0 <= e["score"] < 5]
        for bucket in (scored_recent, other_recent):
            for item in bucket:
                if item["id"] in seen:
                    continue
                seen.add(item["id"])
                new_items.append(item)
                if len(new_items) >= 6:
                    break
            if len(new_items) >= 6:
                break

    if len(new_items) < 6:
        dated_fallback = sorted(
            [
                a for a in all_items
                if (a.get("createdAt") or a.get("lastUpdated"))
                and (a.get("score") or 0) >= 5
                and (not branch_only or is_local_original(a))
            ],
            key=lambda x: (x.get("createdAt") or x.get("lastUpdated") or 0, x.get("score") or 0),
            reverse=True,
        )
        for item in dated_fallback:
            if item["id"] in seen:
                continue
            seen.add(item["id"])
            new_items.append(item)
            if len(new_items) >= 6:
                break

    if len(new_items) < 6 and branch_only:
        # Fill from top-scored local originals if dates are scarce (e.g. small branches)
        local_fallback = sorted(
            [a for a in all_items if is_local_original(a) and (a.get("score") or 0) >= 1],
            key=lambda x: (x.get("createdAt") or x.get("lastUpdated") or 0, x.get("score") or 0),
            reverse=True,
        )
        for item in local_fallback:
            if item["id"] in seen:
                continue
            seen.add(item["id"])
            new_items.append(item)
            if len(new_items) >= 6:
                break

    return new_items[:6]


def _select_locale_feed(
    branch_dir: Path,
    locale: str,
    branch: str,
    today_str: str,
    *,
    en_main_new: list[dict[str, Any]] | None = None,
    global_branch_new: dict[str, list[dict[str, Any]]] | None = None,
) -> dict[str, Any]:
    pool, recent_entries, generated_at = _load_branch_pool(branch_dir, locale, branch)
    all_items = list(pool.values())

    # 1. New Arrivals by 3 branch tabs: local (自支部), en_main (英語本家), other (その他海外)
    local_new = _pick_branch_new_items(pool, recent_entries, locale=locale, branch=branch, branch_only=True)
    if len(local_new) < 6:
        any_new = _pick_branch_new_items(pool, recent_entries, locale=locale, branch=branch, branch_only=False)
        seen_local = {a["id"] for a in local_new}
        for item in any_new:
            if item["id"] not in seen_local:
                seen_local.add(item["id"])
                local_new.append(item)
                if len(local_new) >= 6:
                    break

    # EN Main bucket (on EN itself, this second tab showcases fresh SCP-JP branch originals)
    if locale == "en":
        en_bucket = list((global_branch_new or {}).get("ja", []))[:6]
        if len(en_bucket) < 6:
            int_pool = [a for a in all_items if a["kind"] == "SCP-INT" and (a.get("score") or 0) >= 5 and _has_descriptive_title(a)]
            int_pool.sort(key=lambda x: (x.get("createdAt") or x.get("lastUpdated") or 0, x.get("score") or 0), reverse=True)
            en_bucket = (en_bucket + int_pool)[:6]
    else:
        # Prefer freshly translated EN SCPs in this locale, then fill with freshest EN main-branch SCPs.
        translated_en = [
            a for a in all_items
            if (a["kind"] in {"翻訳SCP", "SCP"} and not a.get("isOriginal") and not re.search(r"-[a-z]{2,3}$", a["id"]))
            and (a.get("score") or 0) >= 5
            and (a.get("createdAt") or a.get("lastUpdated"))
        ]
        translated_en.sort(key=lambda x: (x.get("createdAt") or x.get("lastUpdated") or 0, x.get("score") or 0), reverse=True)
        en_bucket: list[dict[str, Any]] = []
        seen_en: set[str] = set()
        # Mix newest EN main originals first so dates stay super fresh, plus recent local translations.
        for src in (en_main_new or [], translated_en):
            for item in src:
                if item["id"] in seen_en:
                    continue
                seen_en.add(item["id"])
                en_bucket.append({**item, "kind": "SCP-EN" if src is (en_main_new or []) else item["kind"]})
                if len(en_bucket) >= 6:
                    break
            if len(en_bucket) >= 6:
                break

    # Other Overseas bucket (SCP-INT in this locale + freshest originals from other non-local/non-EN branches)
    other_bucket: list[dict[str, Any]] = []
    seen_other: set[str] = set()
    local_int = [
        a for a in all_items
        if a["kind"] == "SCP-INT"
        and (a.get("score") or 0) >= 5
        and _has_descriptive_title(a)
        and (a.get("createdAt") or a.get("lastUpdated"))
    ]
    local_int.sort(key=lambda x: (x.get("createdAt") or x.get("lastUpdated") or 0, x.get("score") or 0), reverse=True)
    for item in local_int[:3]:
        if item["id"] not in seen_other:
            seen_other.add(item["id"])
            other_bucket.append(item)

    if global_branch_new:
        # Interleave freshest originals across other overseas branches (JP, KO, FR, CN, RU, DE, etc.)
        excluded_locs = {locale, "en", "ja"} if locale == "en" else {locale, "en"}
        foreign_candidates: list[dict[str, Any]] = []
        for other_loc, items in global_branch_new.items():
            if other_loc in excluded_locs:
                continue
            for item in items[:2]:
                if (item.get("createdAt") or item.get("lastUpdated")) and _has_descriptive_title(item):
                    foreign_candidates.append(item)
        foreign_candidates.sort(
            key=lambda x: (x.get("createdAt") or x.get("lastUpdated") or 0, x.get("score") or 0),
            reverse=True,
        )
        for item in foreign_candidates:
            if item["id"] in seen_other:
                continue
            seen_other.add(item["id"])
            other_bucket.append(item)
            if len(other_bucket) >= 6:
                break

    if len(other_bucket) < 6:
        for item in local_int[3:]:
            if item["id"] not in seen_other:
                seen_other.add(item["id"])
                other_bucket.append(item)
                if len(other_bucket) >= 6:
                    break

    new_items = local_new[:6]
    seen_new: set[str] = {a["id"] for a in new_items}

    # 2. Trending (6 items — high score among recent window, deduplicated from New when possible)
    trending_items: list[dict[str, Any]] = []
    seen_trend: set[str] = set()

    timestamps = [a.get("createdAt") or a.get("lastUpdated") for a in all_items if a.get("createdAt") or a.get("lastUpdated")]
    max_ts = max(timestamps) if timestamps else 0

    if locale == "ja" and max_ts:
        window_items = [
            a for a in all_items
            if a.get("createdAt") and a["createdAt"] >= max_ts - 120 * 86400 and (a.get("score") or 0) >= 15
        ]
        window_items.sort(key=lambda x: (x["score"], x["createdAt"]), reverse=True)
    else:
        # Combine scored recent_entries + recently updated high-score articles (last 180 days)
        recent_ids = {e["id"] for e in recent_entries}
        window_items = [
            a for a in all_items
            if (a["id"] in recent_ids or (max_ts and (a.get("createdAt") or a.get("lastUpdated") or 0) >= max_ts - 180 * 86400))
            and (a.get("score") or 0) >= 10
        ]
        # Prefer branch originals / SCPs / Tales with strong scores
        window_items.sort(
            key=lambda x: (
                1 if x["id"] in recent_ids else 0,
                x["score"],
                x.get("createdAt") or x.get("lastUpdated") or 0,
            ),
            reverse=True,
        )

    for item in window_items:
        if item["id"] in seen_trend or item["id"] in seen_new:
            continue
        seen_trend.add(item["id"])
        trending_items.append(item)
        if len(trending_items) >= 6:
            break

    # Fallback to top-scored branch items if small branch had < 6 in window
    if len(trending_items) < 6:
        top_fallback = sorted(all_items, key=lambda x: (x.get("score") or 0), reverse=True)
        for item in top_fallback:
            if item["id"] in seen_trend or item["id"] in seen_new:
                continue
            seen_trend.add(item["id"])
            trending_items.append(item)
            if len(trending_items) >= 6:
                break

    # 3. Daily Pick (3 items — deterministic daily rotation seeded by YYYY-MM-DD + locale)
    high_pool = sorted(
        [
            a for a in all_items
            if (a.get("score") or 0) >= 30 and a["id"] not in seen_new and _has_descriptive_title(a)
        ],
        key=lambda x: x["id"],
    )
    if len(high_pool) < 12:
        high_pool = sorted(
            [a for a in all_items if (a.get("score") or 0) >= 5],
            key=lambda x: x["id"],
        )

    def _daily_rank(item: dict[str, Any], salt: str) -> str:
        return hashlib.sha256(f"{today_str}:{locale}:{salt}:{item['id']}".encode("utf-8")).hexdigest()

    daily_items: list[dict[str, Any]] = []
    seen_daily: set[str] = set()
    # Pick 1 high-rated classic, 1 mid-tier gem or branch original, 1 Tale/other (or diverse SCP)
    buckets = [
        [a for a in high_pool if (a.get("score") or 0) >= 80 and a["kind"] != "Tale"],
        [a for a in high_pool if a.get("isOriginal") or (25 <= (a.get("score") or 0) < 120)],
        [a for a in high_pool if a["kind"] in {"Tale", "GoI", "SCP-INT"}] or high_pool,
    ]
    for idx, bucket in enumerate(buckets):
        candidates = [a for a in (bucket or high_pool) if a["id"] not in seen_daily]
        if not candidates:
            candidates = [a for a in high_pool if a["id"] not in seen_daily]
        if not candidates:
            continue
        chosen = min(candidates, key=lambda a: _daily_rank(a, f"slot-{idx}"))
        seen_daily.add(chosen["id"])
        daily_items.append(chosen)

    return {
        "updatedDate": today_str,
        "catalogGeneratedAt": generated_at,
        "new": [_compact_item(a) for a in new_items[:6]],
        "newByBranch": {
            "local": [_compact_item(a) for a in local_new[:6]],
            "en_main": [_compact_item(a) for a in en_bucket[:6]],
            "other": [_compact_item(a) for a in other_bucket[:6]],
        },
        "trending": [_compact_item(a) for a in trending_items[:6]],
        "daily": [_compact_item(a) for a in daily_items[:3]],
    }


def _write_rss(output_path: Path, *, title: str, link: str, description: str, lang: str, items: list[dict[str, Any]], now: datetime) -> None:
    pub_date = format_datetime(now)
    item_xml: list[str] = []
    for item in items:
        item_title = f"{item['code']} — {item['title']}" if item["code"].lower() not in item["title"].lower() else item["title"]
        meta_parts = [item["kind"]]
        if item.get("objectClass"):
            meta_parts.append(item["objectClass"].capitalize())
        if item.get("score") is not None:
            meta_parts.append(f"+{item['score']}")
        if item.get("tags"):
            meta_parts.append(", ".join(item["tags"]))
        desc = " · ".join(meta_parts)
        item_pub = pub_date
        if item.get("date"):
            try:
                dt = datetime.strptime(item["date"], "%Y-%m-%d").replace(tzinfo=JST)
                item_pub = format_datetime(dt)
            except ValueError:
                pass
        full_open_url = f"{BASE_URL}/{item['openUrl']}"
        item_xml.append(
            "    <item>\n"
            f"      <title>{xml_escape(item_title)}</title>\n"
            f"      <link>{xml_escape(full_open_url)}</link>\n"
            f"      <guid isPermaLink=\"false\">{xml_escape(lang + ':' + item['id'])}</guid>\n"
            f"      <pubDate>{item_pub}</pubDate>\n"
            f"      <description>{xml_escape(desc)} — {xml_escape(item['url'])}</description>\n"
            "    </item>"
        )

    rss = (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<rss version="2.0" xmlns:atom="http://www.w3.org/2005/Atom">\n'
        "  <channel>\n"
        f"    <title>{xml_escape(title)}</title>\n"
        f"    <link>{xml_escape(link)}</link>\n"
        f'    <atom:link href="{xml_escape(BASE_URL + "/" + output_path.name)}" rel="self" type="application/rss+xml" />\n'
        f"    <description>{xml_escape(description)}</description>\n"
        f"    <language>{xml_escape(lang)}</language>\n"
        f"    <lastBuildDate>{pub_date}</lastBuildDate>\n"
        + "\n".join(item_xml)
        + "\n  </channel>\n</rss>\n"
    )
    output_path.write_text(rss, encoding="utf-8")


def build_all_feeds(data_root: Path, output_path: Path, *, today: str | None = None) -> dict[str, Any]:
    now = datetime.now(JST)
    today_str = today or now.strftime("%Y-%m-%d")

    # Pass 1: Collect fresh local originals per branch so every locale can also browse EN Main & Other Overseas.
    global_branch_new: dict[str, list[dict[str, Any]]] = {}
    for locale, branch in LOCALE_BRANCHES.items():
        branch_dir = data_root / branch
        if not branch_dir.exists():
            continue
        pool, recent_entries, _ = _load_branch_pool(branch_dir, locale, branch)
        global_branch_new[locale] = _pick_branch_new_items(
            pool, recent_entries, locale=locale, branch=branch, branch_only=True
        )

    en_main_new = global_branch_new.get("en", [])

    # Pass 2: Build complete per-locale feeds with 3-branch New Arrivals + Trending + Daily Pick.
    locales_out: dict[str, Any] = {}
    for locale, branch in LOCALE_BRANCHES.items():
        branch_dir = data_root / branch
        if not branch_dir.exists():
            continue
        locales_out[locale] = _select_locale_feed(
            branch_dir,
            locale,
            branch,
            today_str,
            en_main_new=en_main_new,
            global_branch_new=global_branch_new,
        )

    payload = {
        "schemaVersion": 1,
        "updatedDate": today_str,
        "locales": locales_out,
    }
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(
        json.dumps(payload, ensure_ascii=False, separators=(",", ":")) + "\n",
        encoding="utf-8",
    )

    if "en" in locales_out:
        en_items = locales_out["en"]["new"] + locales_out["en"]["daily"]
        _write_rss(
            output_path.parents[1] / "feed.xml",
            title="SCP Docs — New & Daily SCP Picks",
            link=f"{BASE_URL}/",
            description="Daily updated new arrivals and featured SCP articles from SCP Docs.",
            lang="en",
            items=en_items,
            now=now,
        )
    if "ja" in locales_out:
        ja_items = locales_out["ja"]["new"] + locales_out["ja"]["daily"]
        _write_rss(
            output_path.parents[1] / "feed-ja.xml",
            title="SCP Docs — 新着・今日のピックアップSCP",
            link=f"{BASE_URL}/index-ja.html",
            description="SCP-JP・翻訳SCP・SCP-INTから毎日自動更新される新着記事と日替わりピックアップ。",
            lang="ja",
            items=ja_items,
            now=now,
        )
    return payload


def main() -> None:
    parser = argparse.ArgumentParser(description="Build daily fresh SCP feed JSON and RSS files.")
    parser.add_argument("--data-root", type=Path, default=DEFAULT_DATA_ROOT)
    parser.add_argument("--output", type=Path, default=DEFAULT_OUTPUT)
    parser.add_argument("--date", type=str, default=None, help="Override YYYY-MM-DD seed date")
    args = parser.parse_args()

    payload = build_all_feeds(args.data_root, args.output, today=args.date)
    print(f"wrote fresh feeds for {len(payload['locales'])} locales ({payload['updatedDate']}) to {args.output}")


if __name__ == "__main__":
    main()
