#!/usr/bin/env python3
"""Generate dedicated static SEO pages for all 24 Japanese and 16 English reading shelves:
  /reading/ja/<theme_id>.html  (24 pages)
  /reading/en/<theme_id>.html  (16 pages)

Each shelf page has search-intent-optimized <title>/<meta>, CollectionPage + ItemList +
BreadcrumbList JSON-LD, editorial summaries, reading times, verified explainer links,
direct internal links to /scp/ detail pages, sibling shelf cross-links, and guide links.
"""
from __future__ import annotations

import argparse
import json
from html import escape
from pathlib import Path
from typing import Any

from fresh_feed_ui import _explainer_links_html
from guides_pages import guide_promo_strip
from reading_ssr import _format_detail
from scp_link_index import scp_page_href

ROOT = Path(__file__).resolve().parents[1]
BASE_URL = "https://scpdocs.link"
APP_STORE_URL = "https://apps.apple.com/app/scp-docs/id6765882660"

# Search-intent-optimized SEO titles (all <= 62 chars)
JA_SEO_TITLES = {
    "first-steps": "【初心者向け】最初に読むおすすめSCP 18選 — SCP Docs",
    "with-explainers": "解説付きの名作おすすめSCP 14選（考察・動画と楽しむ） — SCP Docs",
    "short-reads": "短く読めるおすすめSCP 18選（数分で読める名作） — SCP Docs",
    "not-scary": "怖くない・癒やし系おすすめSCP 14選（寝る前も安心） — SCP Docs",
    "jp-picks": "SCP-JPおすすめ名作18選（日本支部の代表作） — SCP Docs",
    "intl-gems": "海外支部の名作翻訳SCP 15選（CN・KO・FR・RUほか） — SCP Docs",
    "horror": "怖い・ホラー系おすすめSCP 18選（定番怪異〜心理恐怖） — SCP Docs",
    "emotional": "泣ける・心に残る感動系おすすめSCP 18選 — SCP Docs",
    "funny-warm": "笑える・面白いおすすめSCP 18選（コメディ・ジョーク） — SCP Docs",
    "long-reads": "読み応え抜群の長編おすすめSCP 18選 — SCP Docs",
    "urban-legend": "怪談・都市伝説系おすすめSCP 14選（民俗・和風怪異） — SCP Docs",
    "explained-twist": "解明済み（SCP-EX）おすすめ名作12選 — SCP Docs",
    "scp-001": "SCP-001 提言おすすめ14選（日本支部・翻訳の名作入門） — SCP Docs",
    "goi-showcase": "要注意団体（GoI）おすすめSCP・記事14選 — SCP Docs",
    "canon-gateways": "SCP カノン入門おすすめ14選（定番シェアードワールド） — SCP Docs",
    "class-keter-thaumiel": "Keter・ThaumielおすすめSCP 14選 — SCP Docs",
    "k-class-apocalypse": "終末・K-クラスシナリオおすすめSCP 14選 — SCP Docs",
    "beyond-reports": "Tale・GoI・Canonおすすめ18選（報告書の外の物語） — SCP Docs",
    "food-and-drink": "食べもの・飲みもの系おすすめSCP 10選 — SCP Docs",
    "mind-bending": "認識災害・反ミームおすすめSCP 18選 — SCP Docs",
    "time-space": "時間・宇宙・SF系おすすめSCP 18選 — SCP Docs",
    "creatures": "生きもの・動物系おすすめSCP 18選 — SCP Docs",
    "science-medical": "科学・医療・人体系おすすめSCP 14選 — SCP Docs",
    "format-surprises": "仕掛け・ギミック系おすすめSCP 18選 — SCP Docs",
}

EN_SEO_TITLES = {
    "starter": "Best Starter SCPs: 12 Classic Files to Read First — SCP Docs",
    "community": "Top Community-Picked SCP Articles (12 Classics) — SCP Docs",
    "short": "Best Short SCP Reads: 12 Compact Anomalies — SCP Docs",
    "safe_gentle": "Not Scary & Gentle SCPs: 12 Wholesome Files — SCP Docs",
    "horror": "Scariest Horror SCPs: 12 Dread & Creepy Files — SCP Docs",
    "emotional": "Most Emotional & Sad SCPs: 12 Moving Stories — SCP Docs",
    "funny": "Funniest & Joke SCPs: 12 Comedy Anomalies — SCP Docs",
    "long": "Best Long-Read SCP Epics: 12 Deep Explorations — SCP Docs",
    "explained": "Best Explained SCPs (SCP-EX): 12 Notable Files — SCP Docs",
    "scp001": "Best SCP-001 Proposals: 12 Origin Files — SCP Docs",
    "keter_thaumiel": "Best Keter & Thaumiel SCPs: 12 High-Stakes Files — SCP Docs",
    "tales": "Best SCP Foundation Tales: 12 Story Picks — SCP Docs",
    "world": "Best SCP Canons & GoI Formats: 12 World Picks — SCP Docs",
    "mind": "Best Antimemetic & Cognitohazard SCPs (12 Picks) — SCP Docs",
    "scifi": "Best Sci-Fi & Cosmic SCPs: 12 Big-Idea Files — SCP Docs",
    "medical": "Best Medical & Biological SCPs: 12 Clinical Files — SCP Docs",
}


def _render_shelf_html(
    *,
    locale: str,
    theme: dict[str, Any],
    all_themes: list[dict[str, Any]],
    by_id: dict[str, dict[str, Any]],
    global_reasons: dict[str, str],
    ui: dict[str, Any],
    categories_map: dict[str, str],
) -> str:
    f = escape
    tid = str(theme["id"])
    depth = "../../"
    canonical = f"{BASE_URL}/reading/{locale}/{tid}.html"
    if locale == "ja":
        html_lang = "ja"
        home_href, reading_href, discover_href, links_href, rec_href = (
            f"{depth}index-ja.html", f"{depth}reading-ja.html", f"{depth}discover-ja.html",
            f"{depth}links-ja.html", f"{depth}recommend-ja.html",
        )
        home_lbl, reading_lbl, discover_lbl, links_lbl = "ホーム", "テーマで読む", "記事を探す", "解説リンク集"
        page_title = JA_SEO_TITLES.get(tid, f"{theme['label']}おすすめSCP — SCP Docs")
        meta_desc = f"{theme['title']}。{theme['description']}"[:155]
        cat_label = categories_map.get(str(theme.get("category") or ""), "選書リスト")
        detail_link_lbl = "解説・詳細ページ →"
        open_all_lbl = "全24テーマの一覧へ戻る ←"
        quiz_lbl = "3問おすすめSCP診断 →"
        sibling_heading = f"同じカテゴリ（{cat_label}）の選書"
        other_heading = "その他の人気選書"
        scope_note = "※ 記事本文は転載していません。本文・著者表示・CC BY-SA 3.0 ライセンスの正本は各公式Wikiをご参照ください。"
        og_img = f"{BASE_URL}/assets/images/home-ja.png"
    else:
        html_lang = "en"
        home_href, reading_href, discover_href, links_href, rec_href = (
            f"{depth}index.html", f"{depth}reading.html", f"{depth}discover.html",
            f"{depth}links.html", f"{depth}recommend.html",
        )
        home_lbl, reading_lbl, discover_lbl, links_lbl = "Home", "Collections", "Search", "Links & Explainers"
        page_title = EN_SEO_TITLES.get(tid, f"{theme['label']} SCP Collection — SCP Docs")
        meta_desc = f"{theme['title']}. {theme['description']}"[:155]
        cat_label = categories_map.get(str(theme.get("category") or ""), "Collection")
        detail_link_lbl = "Explainer & Guide Page →"
        open_all_lbl = "← All 16 reading collections"
        quiz_lbl = "3-Question SCP Picker →"
        sibling_heading = f"More in {cat_label}"
        other_heading = "Explore other collections"
        scope_note = "Article bodies are not mirrored here. Full text, authorship, and CC BY-SA 3.0 licenses remain authoritative on the official SCP Wikis."
        og_img = f"{BASE_URL}/assets/images/home-en.png"

    notes_map = theme.get("articleNotes") or {}
    resolved = [by_id[aid] for aid in (theme.get("articleIds") or []) if aid in by_id]

    rows: list[str] = []
    item_list_elements: list[dict[str, Any]] = []
    for idx, article in enumerate(resolved, start=1):
        aid = str(article["id"])
        note = notes_map.get(aid)
        reason_text = ""
        credit_html = ""
        if isinstance(note, dict) and note.get("reason"):
            reason_text = str(note["reason"])
            if note.get("originalUrl") and note.get("author"):
                credit_html = (
                    f'\n                <p class="reading-list-meta">'
                    f'<a href="{f(str(note["originalUrl"]))}" target="_blank" rel="noopener noreferrer">原作: {f(str(note["author"]))}</a>'
                    f' · <a href="{f(str(note.get("licenseUrl", "")))}">{f(str(note.get("license", "")))}</a></p>'
                )
        elif aid in global_reasons and global_reasons[aid]:
            reason_text = str(global_reasons[aid])

        reason_html = f'\n                <p class="reading-list-reason">{f(reason_text)}</p>{credit_html}' if reason_text else ""
        scp_href = scp_page_href(aid, locale, depth=depth)
        scp_link_html = (
            f'\n                <p class="reading-list-detail-link"><a href="{f(scp_href)}">{f(detail_link_lbl)}</a></p>'
            if scp_href else ""
        )
        explainer_html = _explainer_links_html(article, locale)
        explainer_line = f"\n                {explainer_html}" if explainer_html else ""
        rows.append(
            f"""            <li class="reading-list-article">
              <span class="reading-list-number">{idx:02d}</span>
              <div>
                <p class="reading-list-file">{f(aid)}</p>
                <h4><a href="{f(str(article['url']))}" target="_blank" rel="noopener noreferrer">{f(str(article['title']))}</a></h4>
                <p class="reading-list-meta">{f(_format_detail(article, locale, ui))}</p>{reason_html}{scp_link_html}{explainer_line}
              </div>
            </li>"""
        )
        item_url = f"{BASE_URL}/{scp_href.removeprefix(depth)}" if scp_href else str(article["url"])
        item_list_elements.append({
            "@type": "ListItem",
            "position": idx,
            "name": f"{aid.upper()} — {article['title']}",
            "url": item_url,
        })

    same_cat = [t for t in all_themes if t["id"] != tid and t.get("category") == theme.get("category")]
    other_cat = [t for t in all_themes if t["id"] != tid and t.get("category") != theme.get("category")][:8]

    def _shelf_chips(items: list[dict[str, Any]]) -> str:
        return "\n".join(
            f'          <a class="guide-strip-card" href="{f(str(t["id"]))}.html">'
            f'<strong>{f(str(t["label"]))}</strong>'
            f'<span>{len(t.get("articleIds") or [])} {f(ui["article_word"])} · {f(str(t["title"]))}</span></a>'
            for t in items
        )

    ld_obj = {
        "@context": "https://schema.org",
        "@type": "CollectionPage",
        "name": page_title,
        "description": meta_desc,
        "url": canonical,
        "inLanguage": html_lang,
        "mainEntity": {
            "@type": "ItemList",
            "numberOfItems": len(item_list_elements),
            "itemListElement": item_list_elements,
        },
        "breadcrumb": {
            "@type": "BreadcrumbList",
            "itemListElement": [
                {"@type": "ListItem", "position": 1, "name": home_lbl, "url": f"{BASE_URL}/" if locale == "en" else f"{BASE_URL}/index-ja.html"},
                {"@type": "ListItem", "position": 2, "name": reading_lbl, "url": f"{BASE_URL}/reading.html" if locale == "en" else f"{BASE_URL}/reading-ja.html"},
                {"@type": "ListItem", "position": 3, "name": str(theme["label"]), "url": canonical},
            ],
        },
    }
    ld_json = json.dumps(ld_obj, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    guides_html = guide_promo_strip(locale, depth=depth)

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
            <a href="{reading_href}" aria-current="page">{f(reading_lbl)}</a>
            <a href="{links_href}">{f(links_lbl)}</a>
            <a class="nav-store" href="{APP_STORE_URL}" target="_blank" rel="noopener noreferrer">App Store</a>
          </nav>
        </div>
      </div>
    </header>

    <main class="main-pad reading-page">
      <nav class="breadcrumb-nav" aria-label="Breadcrumb">
        <a href="{home_href}">{f(home_lbl)}</a> / <a href="{reading_href}">{f(reading_lbl)}</a> / <span>{f(str(theme['label']))}</span>
      </nav>

      <section class="hero search-catalog-hero" aria-labelledby="shelf-title">
        <p class="section-label">SCP CURATED COLLECTION / {f(cat_label)}</p>
        <h1 id="shelf-title" class="hero-title">{f(str(theme['label']))}：<span class="accent">{f(str(theme['title']))}</span></h1>
        <p class="hero-lede">{f(str(theme['description']))}</p>
        <div class="scp-detail-actions">
          <a class="btn-ghost" href="{reading_href}"><span class="btn-main">{f(open_all_lbl)}</span></a>
          <a class="btn-ghost" href="{rec_href}"><span class="btn-main">{f(quiz_lbl)}</span></a>
        </div>
      </section>

      <section class="reading-list-panel" aria-labelledby="shelf-list-heading" style="margin-top:24px;">
        <div class="reading-list-header">
          <div>
            <p class="section-label">{f(str(theme['label']))}</p>
            <h2 id="shelf-list-heading" style="margin:0 0 8px;color:var(--navy);font-family:var(--font-serif);font-size:clamp(22px,3vw,30px);">{f(str(theme['title']))}</h2>
            <p>{f(str(theme['description']))}</p>
          </div>
          <p class="reading-list-count">{len(resolved):,} {f(ui['article_word'])}</p>
        </div>
        <ol class="reading-list-articles">
{chr(10).join(rows)}
        </ol>
      </section>

      <section class="guide-strip" aria-labelledby="sibling-shelves-title">
        <p class="section-label">RELATED COLLECTIONS</p>
        <h2 id="sibling-shelves-title" class="guide-strip-heading">{f(sibling_heading)}</h2>
        <div class="guide-strip-grid">
{_shelf_chips(same_cat)}
        </div>
      </section>

      <section class="guide-strip" aria-labelledby="other-shelves-title">
        <p class="section-label">MORE COLLECTIONS</p>
        <h2 id="other-shelves-title" class="guide-strip-heading">{f(other_heading)}</h2>
        <div class="guide-strip-grid">
{_shelf_chips(other_cat)}
        </div>
      </section>

{guides_html}
      <p class="scope-note">{f(scope_note)}</p>
    </main>

    <footer class="site-footer">
      <div class="site-footer-inner">
        <div><strong>SCP Docs</strong> — {f(str(theme['label']))}</div>
        <div><a href="{home_href}">{f(home_lbl)}</a> · <a href="{reading_href}">{f(reading_lbl)}</a> · <a href="{links_href}">{f(links_lbl)}</a> · &copy; 2026 NutsWorks</div>
      </div>
    </footer>
  </div>
</body>

</html>
"""


def build_reading_pages(site_root: Path) -> list[str]:
    """Build /reading/ja/*.html (24) and /reading/en/*.html (16) and return canonical URLs."""
    urls: list[str] = []
    discovery_ja = json.loads((ROOT / "assets" / "discovery-ja.json").read_text(encoding="utf-8"))
    ja_by_id = {a["id"]: a for a in discovery_ja.get("articles", []) if a.get("id")}

    for locale, rec_file in (("ja", "recommendations-ja.json"), ("en", "recommendations-en.json")):
        payload = json.loads((ROOT / "assets" / rec_file).read_text(encoding="utf-8"))
        themes = payload.get("themes") or []
        raw_ui = payload.get("ui") or {}
        ui = {
            "article_word": raw_ui.get("article_word") or ("記事" if locale == "ja" else "articles"),
            "character_word": raw_ui.get("character_word") or ("文字" if locale == "ja" else "chars"),
            "minute_word": raw_ui.get("minute_word") or ("分" if locale == "ja" else "min"),
            "approx_prefix": raw_ui.get("approx_prefix", "約" if locale == "ja" else "~"),
            "under_minute": raw_ui.get("under_minute") or ("1分未満" if locale == "ja" else "< 1 min"),
            "kind_labels": raw_ui.get("kind_labels") or {},
        }
        categories_map = {c["id"]: c["label"] for c in (payload.get("categories") or []) if c.get("id")}
        by_id = (
            {a["id"]: a for a in payload["articles"] if a.get("id")}
            if isinstance(payload.get("articles"), list) and payload["articles"]
            else ja_by_id
        )
        global_reasons = payload.get("articleReasons") or {}

        out_dir = site_root / "reading" / locale
        out_dir.mkdir(parents=True, exist_ok=True)
        for theme in themes:
            html = _render_shelf_html(
                locale=locale,
                theme=theme,
                all_themes=themes,
                by_id=by_id,
                global_reasons=global_reasons,
                ui=ui,
                categories_map=categories_map,
            )
            (out_dir / f"{theme['id']}.html").write_text(html, encoding="utf-8")
            urls.append(f"{BASE_URL}/reading/{locale}/{theme['id']}.html")

    return urls


def main() -> None:
    parser = argparse.ArgumentParser(description="Generate dedicated static reading shelf SEO pages.")
    parser.add_argument("--site-root", type=Path, required=True)
    args = parser.parse_args()
    urls = build_reading_pages(args.site_root)
    print(f"Built {len(urls)} static reading shelf pages in {args.site_root / 'reading'}")


if __name__ == "__main__":
    main()
