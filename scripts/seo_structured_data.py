"""JSON-LD structured data builder for SCP Docs static pages."""
from __future__ import annotations

import json
import re
from html import unescape
from typing import Any


def _strip_tags(raw: str) -> str:
    text = re.sub(r"<[^>]+>", " ", str(raw or ""))
    return re.sub(r"\s+", " ", unescape(text)).strip()


def build_json_ld(
    page: str,
    lang_code: str,
    *,
    url: str,
    html_lang: str,
    title: str,
    description: str,
    image_url: str,
    app_store_url: str,
    base_url: str,
    home_url: str | None = None,
    home_label: str = "Home",
    page_label: str | None = None,
    faqs: list[tuple[str, str]] | None = None,
    reading_themes: list[dict[str, Any]] | None = None,
) -> str:
    payload: dict[str, Any] | None = None

    if page == "index":
        website: dict[str, Any] = {
            "@type": "WebSite",
            "name": "SCP Docs",
            "url": f"{base_url}/",
            "inLanguage": html_lang,
        }
        search_target = (
            f"{base_url}/discover.html?q={{search_term_string}}"
            if lang_code == "en"
            else f"{base_url}/discover-{lang_code.lower()}.html?q={{search_term_string}}"
        )
        website["potentialAction"] = {
            "@type": "SearchAction",
            "target": search_target,
            "query-input": "required name=search_term_string",
        }
        mobile_app: dict[str, Any] = {
            "@type": "MobileApplication",
            "name": "SCP Docs",
            "description": description,
            "operatingSystem": "iOS 17+",
            "applicationCategory": "BooksApplication",
            "url": url,
            "downloadUrl": app_store_url,
            "installUrl": app_store_url,
            "image": image_url,
            "inLanguage": html_lang,
            "offers": {
                "@type": "Offer",
                "price": "0",
                "priceCurrency": "USD",
            },
            "publisher": {
                "@type": "Organization",
                "name": "NutsWorks",
                "url": f"{base_url}/",
            },
        }
        payload = {
            "@context": "https://schema.org",
            "@graph": [website, mobile_app],
        }
    elif page == "links":
        if lang_code == "ja":
            hubs = [
                ("アニヲタWiki(仮) — SCP Foundation", "https://w.atwiki.jp/aniwotawiki/pages/28674.html"),
                ("ピクシブ百科事典 — SCP財団", "https://dic.pixiv.net/a/SCP%E8%B2%A1%E5%9B%A3"),
                ("ニコニコ大百科 — SCP Foundation", "https://dic.nicovideo.jp/a/SCP+Foundation"),
                ("404studio_ゆっくりSCP解説", "https://www.youtube.com/@404studio_scp"),
                ("r/SCPDeclassified", "https://www.reddit.com/r/SCPDeclassified/"),
                ("SCP財団 日本支部（SCP-JP）", "https://scp-jp.wikidot.com/"),
            ]
        elif lang_code == "en":
            hubs = [
                ("r/SCPDeclassified", "https://www.reddit.com/r/SCPDeclassified/"),
                ("The Exploring Series", "https://www.youtube.com/@TheExploringSeries"),
                ("The Volgun", "https://www.youtube.com/@TheVolgun"),
                ("SCP Wiki (English Branch)", "https://scp-wiki.wikidot.com/"),
                ("SCP-INT Translation Archive", "https://scp-int.wikidot.com/"),
            ]
        else:
            from tools_locale_copy import BRANCH_INFO, REGIONAL_EXPLAINERS

            b = BRANCH_INFO[lang_code]
            hubs = [(b["wiki_name"], b["wiki_url"])]
            for _, r_title, r_url, _, _ in REGIONAL_EXPLAINERS.get(lang_code, []):
                hubs.append((r_title.rstrip(" ↗"), r_url))
            hubs.extend([
                ("r/SCPDeclassified", "https://www.reddit.com/r/SCPDeclassified/"),
                ("The Exploring Series", "https://www.youtube.com/@TheExploringSeries"),
                ("The Volgun", "https://www.youtube.com/@TheVolgun"),
                ("SCP Wiki (English)", "https://scp-wiki.wikidot.com/"),
                ("SCP-INT", "https://scp-int.wikidot.com/"),
            ])
        payload = {
            "@context": "https://schema.org",
            "@type": "CollectionPage",
            "name": title,
            "description": description,
            "url": url,
            "inLanguage": html_lang,
            "mainEntity": {
                "@type": "ItemList",
                "itemListElement": [
                    {
                        "@type": "ListItem",
                        "position": idx,
                        "name": name,
                        "url": href,
                    }
                    for idx, (name, href) in enumerate(hubs, start=1)
                ],
            },
        }
    elif page == "reading":
        doc: dict[str, Any] = {
            "@context": "https://schema.org",
            "@type": "CollectionPage",
            "name": title,
            "description": description,
            "url": url,
            "inLanguage": html_lang,
        }
        if reading_themes:
            doc["mainEntity"] = {
                "@type": "ItemList",
                "itemListElement": [
                    {
                        "@type": "ListItem",
                        "position": idx,
                        "name": str(t.get("title") or t.get("label") or ""),
                        "description": str(t.get("description") or ""),
                    }
                    for idx, t in enumerate(reading_themes, start=1)
                    if t.get("title") or t.get("label")
                ],
            }
        payload = doc
    elif page == "support" and faqs:
        entities = []
        for q, a in faqs:
            q_txt = _strip_tags(q)
            a_txt = _strip_tags(a)
            if q_txt and a_txt:
                entities.append(
                    {
                        "@type": "Question",
                        "name": q_txt,
                        "acceptedAnswer": {
                            "@type": "Answer",
                            "text": a_txt,
                        },
                    }
                )
        if entities:
            payload = {
                "@context": "https://schema.org",
                "@type": "FAQPage",
                "name": title,
                "url": url,
                "inLanguage": html_lang,
                "mainEntity": entities,
            }
    elif page in {"discover", "recommend", "features", "changelog"}:
        payload = {
            "@context": "https://schema.org",
            "@type": "WebPage",
            "name": title,
            "description": description,
            "url": url,
            "inLanguage": html_lang,
            "isPartOf": {
                "@type": "WebSite",
                "name": "SCP Docs",
                "url": f"{base_url}/",
            },
        }

    if not payload:
        return ""
    if page != "index" and not page.startswith("guide-") and home_url and isinstance(payload, dict) and "@type" in payload:
        payload["breadcrumb"] = {
            "@type": "BreadcrumbList",
            "itemListElement": [
                {"@type": "ListItem", "position": 1, "name": home_label, "item": home_url},
                {"@type": "ListItem", "position": 2, "name": page_label or title, "item": url},
            ],
        }
    serialized = json.dumps(payload, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    return f'\n  <script type="application/ld+json">{serialized}</script>'
