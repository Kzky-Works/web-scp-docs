"""Single source of truth for which /scp/ static pages exist per locale.

Used by build_scp_pages.py, build_reading_pages.py, reading_ssr.py,
guides_pages.py, and links_page.py so internal links to /scp/*.html never 404.
"""
from __future__ import annotations

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
EXPLAINER_PATH = ROOT / "assets" / "explainer-index.json"
RECOMMENDATIONS_JA_PATH = ROOT / "assets" / "recommendations-ja.json"

SCP_ID_RE = re.compile(r"^scp-(?:[a-z]{2,3}-)?\d{3,4}(?:-[a-z0-9]{1,6})?$", re.IGNORECASE)
JA_KEYS = {"aniwota", "pixiv", "nicopedia", "yt_404studio", "yt_sally"}
KO_KEYS = {"namuwiki"}

_CACHE: dict[str, set[str]] | None = None


def scp_page_ids_by_locale(
    explainer_path: Path = EXPLAINER_PATH,
    recommendations_ja_path: Path | None = RECOMMENDATIONS_JA_PATH,
) -> dict[str, set[str]]:
    global _CACHE
    if _CACHE is not None and explainer_path == EXPLAINER_PATH and recommendations_ja_path == RECOMMENDATIONS_JA_PATH:
        return _CACHE

    entries = json.loads(explainer_path.read_text(encoding="utf-8")).get("entries", {})
    en_ids: set[str] = set()
    ja_ids: set[str] = set()
    ko_ids: set[str] = set()

    for raw_id, record in entries.items():
        scp_id = raw_id.lower()
        if not SCP_ID_RE.match(scp_id):
            continue
        en_ids.add(scp_id)
        if JA_KEYS & set(record):
            ja_ids.add(scp_id)
        if KO_KEYS & set(record):
            ko_ids.add(scp_id)

    # Also guarantee JA static pages for all SCP-ID entries curated in recommendations-ja.json
    if recommendations_ja_path is not None and recommendations_ja_path.exists():
        rec = json.loads(recommendations_ja_path.read_text(encoding="utf-8"))
        for theme in rec.get("themes", []):
            for raw_id in theme.get("articleIds", []):
                scp_id = str(raw_id).lower()
                if SCP_ID_RE.match(scp_id):
                    ja_ids.add(scp_id)
                    en_ids.add(scp_id)

    result = {"en": en_ids, "ja": ja_ids, "ko": ko_ids}
    if explainer_path == EXPLAINER_PATH and recommendations_ja_path == RECOMMENDATIONS_JA_PATH:
        _CACHE = result
    return result


def scp_page_href(scp_id: str, locale: str, *, depth: str = "") -> str | None:
    """Return relative href to the static /scp/ page if it is guaranteed to exist."""
    sid = str(scp_id).lower()
    ids_map = scp_page_ids_by_locale()
    if locale == "ja" and sid in ids_map["ja"]:
        return f"{depth}scp/ja/{sid}.html"
    if locale == "ko" and sid in ids_map["ko"]:
        return f"{depth}scp/ko/{sid}.html"
    if locale == "en" and sid in ids_map["en"]:
        return f"{depth}scp/{sid}.html"
    return None
