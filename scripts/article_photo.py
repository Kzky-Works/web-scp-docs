"""記事の写真として使える画像 URL だけを通す（飾り・空白・差し止め表示の画像は写真として出さない）。"""
from __future__ import annotations

import re
from typing import Any
from urllib.parse import unquote

NOT_A_PHOTO_RE = re.compile(
    r"/local--files/(?:component|theme|nav|image-use-policy)[:/]"
    r"|/(?:[^/]*-)?(?:transparent|blank)\.(?:png|gif|svg)$"
    r"|/(?:classified-(?:lv\d|bar)|usaidan)[^/]*$",
    re.IGNORECASE,
)


def clean_img_url(raw: Any) -> str | None:
    if not isinstance(raw, str):
        return None
    url = raw.strip()
    if url.startswith("http://"):
        url = "https://" + url.removeprefix("http://")
    if not url.startswith("https://"):
        return None
    path = unquote(url.split("?", 1)[0].split("#", 1)[0])
    return None if NOT_A_PHOTO_RE.search(path) else url
