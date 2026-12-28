#!/usr/bin/env python3
"""Generate robots.txt and hreflang-aware sitemap.xml for https://scpdocs.link."""
from __future__ import annotations

import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path
from xml.sax.saxutils import escape

ROOT = Path(__file__).resolve().parents[1]
SCRIPTS_DIR = Path(__file__).resolve().parent
if str(SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPTS_DIR))

from generate_pages import BASE_URL, LANGS, page_available, page_file, page_url

JST = timezone(timedelta(hours=9))
SITEMAP_PAGES = (
    "index",
    "discover",
    "links",
    "reading",
    "recommend",
    "features",
    "support",
    "privacy",
    "terms",
    "rating-safety",
    "changelog",
    "guide-classes",
    "guide-glossary",
    "guide-goi",
)


def build_robots() -> str:
    return (
        "User-agent: *\n"
        "Allow: /\n"
        "Disallow: /open/\n"
        "Disallow: /launch/\n\n"
        f"Sitemap: {BASE_URL}/sitemap.xml\n"
        f"Sitemap: {BASE_URL}/sitemap-scp.xml\n"
    )


def build_sitemap(lastmod: str) -> tuple[str, int]:
    lines = [
        '<?xml version="1.0" encoding="UTF-8"?>',
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"',
        '        xmlns:xhtml="http://www.w3.org/1999/xhtml">',
    ]
    count = 0
    for page in SITEMAP_PAGES:
        available_langs = [
            code for code in LANGS if page_available(page, code) and (ROOT / page_file(page, code)).is_file()
        ]
        if not available_langs:
            continue
        alternates = [
            (LANGS[code].html_lang, page_url(page, code))
            for code in available_langs
        ]
        x_default = page_url(page, "en") if "en" in available_langs else alternates[0][1]

        for code in available_langs:
            loc = page_url(page, code)
            lines.append("  <url>")
            lines.append(f"    <loc>{escape(loc)}</loc>")
            lines.append(f"    <lastmod>{escape(lastmod)}</lastmod>")
            for hreflang, href in alternates:
                lines.append(
                    f'    <xhtml:link rel="alternate" hreflang="{escape(hreflang)}" href="{escape(href)}" />'
                )
            lines.append(
                f'    <xhtml:link rel="alternate" hreflang="x-default" href="{escape(x_default)}" />'
            )
            lines.append("  </url>")
            count += 1

    lines.append("</urlset>")
    return "\n".join(lines) + "\n", count


def main() -> None:
    lastmod = datetime.now(JST).strftime("%Y-%m-%d")
    robots_path = ROOT / "robots.txt"
    sitemap_path = ROOT / "sitemap.xml"

    robots_path.write_text(build_robots(), encoding="utf-8")
    sitemap_xml, count = build_sitemap(lastmod)
    sitemap_path.write_text(sitemap_xml, encoding="utf-8")
    print(f"wrote robots.txt and sitemap.xml ({count} URLs, lastmod={lastmod})")


if __name__ == "__main__":
    main()
