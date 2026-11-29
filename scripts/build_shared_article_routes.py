#!/usr/bin/env python3
"""Build small static route shards for SCP docs shared article links."""

from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
from typing import Any
from urllib.parse import urlparse

SCHEMA_VERSION = 1
ROUTE_ID_HEX_LENGTH = 24
ALLOWED_LANGUAGES = ("EN", "ES", "FR", "JP", "KO", "PL", "RU", "CN", "TH", "DE", "IT", "PT", "VN", "CS", "ZH-TR", "TR", "ID")
ALLOWED_HOSTS = {
    "scp-wiki.wikidot.com",
    "scp-int.wikidot.com",
    "lafundacionscp.wikidot.com",
    "fondationscp.wikidot.com",
    "scp-jp.wikidot.com",
    "scpko.wikidot.com",
    "scp-pl.wikidot.com",
    "scpfoundation.net",
    "scp-ru.wikidot.com",
    "scp-wiki-cn.wikidot.com",
    "scp-th.wikidot.com",
    "scp-wiki-de.wikidot.com",
    "fondazionescp.wikidot.com", "scp-pt-br.wikidot.com", "scp-vn.wikidot.com",
    "scp-cs.wikidot.com", "scp-zh-tr.wikidot.com", "scpvakfi.wikidot.com", "scp-id.wikidot.com",
}


def normalize_language(raw: Any) -> str:
    value = str(raw or "").strip().upper()
    return {"PT/BR": "PT", "PT-BR": "PT", "ZH-TW": "ZH-TR"}.get(value, value)


def normalize_url(raw: Any) -> str:
    value = str(raw or "").strip()
    if not value:
        return ""
    parsed = urlparse(value if "://" in value else f"https://{value}")
    host = (parsed.hostname or "").lower().removeprefix("www.")
    if host == "scp-ru.wikidot.com":
        host = "scpfoundation.net"
    if host not in ALLOWED_HOSTS:
        return ""
    path = parsed.path.rstrip("/") or "/"
    scheme = "http" if host == "scp-th.wikidot.com" else "https"
    return f"{scheme}://{host}{path}"


def route_id(source_url: str) -> str:
    normalized = normalize_url(source_url)
    if not normalized:
        return ""
    return hashlib.sha256(normalized.encode("utf-8")).hexdigest()[:ROUTE_ID_HEX_LENGTH]


def build_routes(payload: dict[str, Any]) -> dict[str, dict[str, Any]]:
    routes: dict[str, dict[str, Any]] = {}
    for raw_entry in payload.get("entries") or []:
        if not isinstance(raw_entry, dict):
            continue
        source_url = normalize_url(raw_entry.get("sourceURL"))
        identifier = route_id(source_url)
        if not source_url or not identifier:
            continue

        versions: dict[str, str] = {}
        for raw_version in raw_entry.get("versions") or []:
            if not isinstance(raw_version, dict):
                continue
            language = normalize_language(raw_version.get("language"))
            url = normalize_url(raw_version.get("url"))
            if language in ALLOWED_LANGUAGES and url:
                versions[language] = url

        raw_original = raw_entry.get("original") if isinstance(raw_entry.get("original"), dict) else {}
        original_language = normalize_language(raw_original.get("language"))
        original_url = normalize_url(raw_original.get("url"))
        route = {
            "sourceURL": source_url,
            "original": {"language": original_language, "url": original_url},
            "versions": {language: versions[language] for language in ALLOWED_LANGUAGES if language in versions},
        }
        existing = routes.get(identifier)
        if existing is not None and existing["sourceURL"] != source_url:
            raise ValueError(f"route ID collision: {identifier}: {existing['sourceURL']} != {source_url}")
        routes[identifier] = route
    return routes


def add_version_aliases(routes: dict[str, dict[str, Any]]) -> tuple[int, int]:
    """Make every confirmed official version of a work reachable from its own URL.

    The manifest keys a work by one registered URL (often the EN/INT copy), so a reader on the
    original or another official translation found no route. Each alias key gets the same original
    and version list, with ``sourceURL`` set to that version itself so the route ID check in the
    app, the link bridge and the web router still holds. A primary route always wins over an
    alias. When two different works claim the same version URL with different version lists, the
    alias is dropped rather than guessed. Returns (aliases added, ambiguous URLs dropped).
    """
    aliases: dict[str, dict[str, Any]] = {}
    ambiguous: set[str] = set()
    for route in list(routes.values()):
        candidates = set(route["versions"].values())
        if route["original"]["url"]:
            candidates.add(route["original"]["url"])
        for url in sorted(candidates):
            if not url or url == route["sourceURL"]:
                continue
            identifier = route_id(url)
            if not identifier:
                continue
            primary = routes.get(identifier)
            if primary is not None:
                if primary["sourceURL"] != url:
                    raise ValueError(f"route ID collision: {identifier}: {primary['sourceURL']} != {url}")
                continue
            if identifier in ambiguous:
                continue
            alias = {
                "sourceURL": url,
                "original": dict(route["original"]),
                "versions": dict(route["versions"]),
            }
            existing = aliases.get(identifier)
            if existing is not None:
                if existing != alias:
                    del aliases[identifier]
                    ambiguous.add(identifier)
                continue
            aliases[identifier] = alias
    routes.update(aliases)
    return len(aliases), len(ambiguous)


def add_catalog_routes(
    routes: dict[str, dict[str, Any]],
    catalog: dict[str, Any],
    language: str,
) -> None:
    normalized_language = language.upper()
    if normalized_language not in ALLOWED_LANGUAGES:
        raise ValueError(f"unsupported catalog language: {language}")
    for article in catalog.get("articles") or []:
        if not isinstance(article, dict):
            continue
        source_url = normalize_url(article.get("url"))
        identifier = route_id(source_url)
        if not source_url or not identifier:
            continue
        existing = routes.get(identifier)
        if existing is not None:
            if existing["sourceURL"] != source_url:
                raise ValueError(
                    f"route ID collision: {identifier}: {existing['sourceURL']} != {source_url}"
                )
            existing["versions"][normalized_language] = source_url
            continue
        routes[identifier] = {
            "sourceURL": source_url,
            "original": {"language": normalized_language, "url": source_url},
            "versions": {normalized_language: source_url},
        }


def write_shards(routes: dict[str, dict[str, Any]], output_dir: Path, generated_at: str) -> None:
    output_dir.mkdir(parents=True, exist_ok=True)
    for existing in output_dir.glob("*.json"):
        existing.unlink()

    shards: dict[str, dict[str, dict[str, Any]]] = {}
    for identifier, route in routes.items():
        shards.setdefault(identifier[:2], {})[identifier] = route

    for prefix, shard_routes in sorted(shards.items()):
        payload = {
            "schemaVersion": SCHEMA_VERSION,
            "generatedAt": generated_at,
            "routes": {key: shard_routes[key] for key in sorted(shard_routes)},
        }
        (output_dir / f"{prefix}.json").write_text(
            json.dumps(payload, ensure_ascii=False, separators=(",", ":")) + "\n",
            encoding="utf-8",
        )

    index = {
        "schemaVersion": SCHEMA_VERSION,
        "generatedAt": generated_at,
        "routeCount": len(routes),
        "shards": sorted(shards),
    }
    (output_dir / "index.json").write_text(
        json.dumps(index, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("source", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--catalog", type=Path)
    parser.add_argument("--catalog-language", default="JP")
    args = parser.parse_args()

    with args.source.open(encoding="utf-8") as handle:
        payload = json.load(handle)
    if not isinstance(payload, dict):
        raise ValueError("translation manifest root must be an object")
    routes = build_routes(payload)
    alias_count, ambiguous_count = add_version_aliases(routes)
    print(f"OK: added {alias_count} official-version aliases; dropped {ambiguous_count} ambiguous URLs")
    if args.catalog is not None:
        with args.catalog.open(encoding="utf-8") as handle:
            catalog = json.load(handle)
        if not isinstance(catalog, dict):
            raise ValueError("catalog root must be an object")
        add_catalog_routes(routes, catalog, args.catalog_language)
    write_shards(routes, args.output, str(payload.get("generatedAt") or ""))
    print(f"OK: wrote {len(routes)} routes to {args.output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
