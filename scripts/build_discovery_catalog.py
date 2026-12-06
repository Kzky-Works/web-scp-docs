#!/usr/bin/env python3
from __future__ import annotations

import argparse
import base64
import hashlib
import json
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[1]
DATA_ROOT = ROOT.parent / "data-scp-docs" / "list"
DEFAULT_BRANCH_DIR = DATA_ROOT / "jp"
DEFAULT_OUTPUT = ROOT / "assets" / "discovery-ja.json"

MANIFESTS = {
    "manifest_scp-jp.json": "SCP-JP",
    "manifest_scp-main.json": "翻訳SCP",
    "manifest_scp-int.json": "SCP-INT",
    "manifest_tales.json": "Tale",
    "manifest_canons.json": "Canon",
    "manifest_gois.json": "GoI",
    "manifest_jokes.json": "Joke SCP",
    "manifest_scp-ex.json": "SCP-EX",
    "manifest_scp001-proposals.json": "SCP-001提言",
    "manifest_collaboration.json": "共同制作",
}

EN_MANIFESTS = {
    "manifest_scp-foundation.json": "SCP",
    "manifest_scp-international.json": "SCP-INT",
    "manifest_tales.json": "Tale",
    "manifest_canons.json": "Canon",
    "manifest_gois.json": "GoI",
    "manifest_jokes.json": "Joke SCP",
    "manifest_scp-ex.json": "SCP-EX",
    "manifest_scp001-proposals.json": "SCP-001 Proposal",
    "manifest_collaboration.json": "Collaboration",
}

STRUCTURAL_TAGS = {
    "jp", "en", "scp", "tale", "ハブ", "メタデータ", "合作", "合同編集",
    "注目記事", "注目の翻訳記事", "ページタイプ", "著者ページ",
}

EN_STRUCTURAL_TAGS = {
    "en", "scp", "tale", "hub", "metadata", "_cc", "_licensebox", "_image",
    "_adult", "_listpages", "co-authored", "featured", "author", "goi-format",
    "canon", "supplement", "collaboration", "international", "in-rewrite",
}

EERIE_TAGS = {
    "ホラー", "クリーピーパスタ", "認識災害", "精神影響", "記憶影響",
    "死体", "敵対的", "捕食", "幻覚", "情報災害",
}

EN_EERIE_TAGS = {
    "horror", "creepypasta", "cognitohazard", "mind-affecting", "memetic",
    "corpse", "hostile", "predatory", "hallucination", "infohazard", "body-horror",
    "psychological-horror",
}

STRANGE_TAGS = {
    "異次元", "現実改変", "時間", "空間", "概念", "反ミーム", "ミーム",
    "ポータル", "夢界", "超次元",
}

EN_STRANGE_TAGS = {
    "extradimensional", "reality-bending", "temporal", "spatial", "conceptual",
    "antimemetic", "memetic", "portal", "dream", "meta", "paradox", "pataphysics",
}

WORLD_TAGS = {
    "世界オカルト連合", "日本生類創研", "壊れた神の教会", "蒐集院", "サーキック",
    "東弊重工", "パラウォッチ", "オネイロイ", "are-we-cool-yet", "mc&d",
}

EN_WORLD_TAGS = {
    "global-occult-coalition", "broken-god", "sarkic", "are-we-cool-yet",
    "marshall-carter-and-dark", "chaos-insurgency", "serpents-hand",
    "dr-wondertainment", "anderson", "prometheus", "gamers-against-weed",
    "parawatch", "fifthist", "oneiroi", "three-moons-initiative", "factory",
    "manna-charitable-foundation", "black-queen", "herman-fuller",
}

LOCALE_CONFIGS: dict[str, dict[str, Any]] = {
    "ja": {
        "branch": "jp",
        "output": ROOT / "assets" / "discovery-ja.json",
        "source": "SCP Docs public JP catalog snapshot",
        "url_prefixes": ("https://scp-jp.wikidot.com/",),
        "manifests": MANIFESTS,
        "structural_tags": STRUCTURAL_TAGS,
        "eerie_tags": EERIE_TAGS,
        "strange_tags": STRANGE_TAGS,
        "world_tags": WORLD_TAGS,
        "featured_tags": {"注目記事", "注目の翻訳記事"},
    },
    "en": {
        "branch": "en",
        "output": ROOT / "assets" / "discovery-en.json",
        "source": "SCP Docs public EN catalog snapshot",
        "url_prefixes": ("https://scp-wiki.wikidot.com/", "https://scp-int.wikidot.com/"),
        "manifests": EN_MANIFESTS,
        "structural_tags": EN_STRUCTURAL_TAGS,
        "eerie_tags": EN_EERIE_TAGS,
        "strange_tags": EN_STRANGE_TAGS,
        "world_tags": EN_WORLD_TAGS,
        "featured_tags": {"featured"},
    },
}

MODE_ORDER = ("popular", "short", "long", "eerie", "strange", "world", "hidden", "recent")

OBJECT_CLASS_TAGS = (
    "safe", "euclid", "keter", "thaumiel", "neutralized", "explained",
    "pending", "apollyon", "archon", "ticonderoga", "decommissioned",
    "esoteric-class",
)


def _route_url(url: str) -> str:
    route_id = hashlib.sha256(url.encode("utf-8")).hexdigest()[:24]
    source = base64.urlsafe_b64encode(url.encode("utf-8")).decode("ascii").rstrip("=")
    return f"open/?id={route_id}&source={source}"


def _display_tags(tags: list[str], structural_tags: set[str] | None = None) -> list[str]:
    excluded = STRUCTURAL_TAGS if structural_tags is None else structural_tags
    visible = [tag for tag in tags if tag not in excluded and not tag.startswith("_") and len(tag) <= 28]
    return visible[:10]


def _object_class(tags: set[str]) -> str | None:
    return next((tag for tag in OBJECT_CLASS_TAGS if tag in tags), None)


def _modes(
    kind: str,
    score: int,
    characters: int,
    created_at: int | None,
    tags: set[str],
    *,
    locale: str = "ja",
) -> list[str]:
    cfg = LOCALE_CONFIGS[locale]
    modes: list[str] = []
    if score >= 100:
        modes.append("popular")
    if 1_000 <= characters <= 6_500 and score >= 20:
        modes.append("short")
    if characters >= 20_000 and score >= 25:
        modes.append("long")
    if score >= 20 and tags & cfg["eerie_tags"]:
        modes.append("eerie")
    if score >= 20 and tags & cfg["strange_tags"]:
        modes.append("strange")
    if score >= 20 and (kind in {"Tale", "Canon", "GoI"} or tags & cfg["world_tags"]):
        modes.append("world")
    if 15 <= score <= 80 and not tags & cfg["featured_tags"]:
        modes.append("hidden")
    if created_at is not None:
        modes.append("recent")
    return modes


def load_candidates(branch_dir: Path, *, locale: str = "ja") -> tuple[list[dict[str, Any]], list[str]]:
    cfg = LOCALE_CONFIGS[locale]
    articles: dict[str, dict[str, Any]] = {}
    generated_at: list[str] = []

    for filename, kind in cfg["manifests"].items():
        path = branch_dir / filename
        if not path.exists():
            continue
        payload = json.loads(path.read_text(encoding="utf-8"))
        if payload.get("generatedAt"):
            generated_at.append(str(payload["generatedAt"]))
        metadata = payload.get("metadata", {})
        for entry in payload.get("entries", []):
            article_id = str(entry.get("i", "")).lower()
            title = str(entry.get("t", "")).strip()
            url = str(entry.get("u", "")).strip()
            if url.startswith("http://"):
                url = "https://" + url.removeprefix("http://")
            if not article_id or not title or not url.startswith(cfg["url_prefixes"]):
                continue
            meta = metadata.get(article_id, {})
            score = int(meta.get("os") or 0)
            characters = int(meta.get("cc") or 0)
            created_at = int(meta["ct"]) if meta.get("ct") is not None else None
            raw_tags = [str(tag) for tag in meta.get("g", []) if isinstance(tag, str)]
            tag_set = set(raw_tags)
            modes = _modes(kind, score, characters, created_at, tag_set, locale=locale)
            candidate = {
                "id": article_id,
                "title": title,
                "url": url,
                "openUrl": _route_url(url),
                "kind": kind,
                "score": score,
                "characters": characters,
                "tags": _display_tags(raw_tags, cfg["structural_tags"]),
                "modes": modes,
            }
            object_class = _object_class(tag_set)
            if object_class:
                candidate["objectClass"] = object_class
            if created_at is not None:
                candidate["createdAt"] = created_at
            existing = articles.get(url)
            if existing is None or score > existing["score"]:
                articles[url] = candidate

    return list(articles.values()), generated_at


def build_catalog(branch_dir: Path, *, locale: str = "ja") -> dict[str, Any]:
    cfg = LOCALE_CONFIGS[locale]
    candidates, generated_at = load_candidates(branch_dir, locale=locale)
    articles = sorted(candidates, key=lambda article: (article["kind"], article["id"]))
    mode_counts = {
        mode: sum(mode in article["modes"] for article in articles)
        for mode in MODE_ORDER
    }
    kind_counts = {
        kind: sum(article["kind"] == kind for article in articles)
        for kind in dict.fromkeys(cfg["manifests"].values())
    }
    object_class_counts = {
        object_class: sum(article.get("objectClass") == object_class for article in articles)
        for object_class in OBJECT_CLASS_TAGS
    }
    return {
        "schemaVersion": 2,
        "catalogGeneratedAt": max(generated_at) if generated_at else None,
        "source": cfg["source"],
        "articleCount": len(articles),
        "kindCounts": kind_counts,
        "objectClassCounts": object_class_counts,
        "modeCounts": mode_counts,
        "articles": articles,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Build lightweight article-discovery catalogs.")
    parser.add_argument("--lang", choices=["ja", "en", "all"], default="ja")
    parser.add_argument("--branch-dir", type=Path, default=None)
    parser.add_argument("--output", type=Path, default=None)
    args = parser.parse_args()

    locales = ["ja", "en"] if args.lang == "all" else [args.lang]
    for locale in locales:
        cfg = LOCALE_CONFIGS[locale]
        branch_dir = args.branch_dir if (args.branch_dir and len(locales) == 1) else (DATA_ROOT / cfg["branch"])
        output = args.output if (args.output and len(locales) == 1) else cfg["output"]
        catalog = build_catalog(branch_dir, locale=locale)
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(
            json.dumps(catalog, ensure_ascii=False, separators=(",", ":")) + "\n",
            encoding="utf-8",
        )
        print(f"wrote {len(catalog['articles'])} articles ({locale}) to {output}")


if __name__ == "__main__":
    main()
