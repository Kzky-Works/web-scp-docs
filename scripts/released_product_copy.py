"""Public product copy and 6.2.0 showcase for SCP docs (2026-12-08).

17 UI/site locales; ASC's 19 regional metadata entries are not 19 UI languages.
Source: 6.2.0 ASC metadata, 6.2.0 press kit, and current entitlement/sharing contracts.
"""
import json
from html import escape
from pathlib import Path

COPY = json.loads(Path(__file__).with_name("released_product_copy.json").read_text(encoding="utf-8"))
RELEASE_620 = json.loads(Path(__file__).with_name("release_620_copy.json").read_text(encoding="utf-8"))
CHANGELOG_DATA = json.loads(Path(__file__).with_name("changelog.json").read_text(encoding="utf-8"))

LATEST_RELEASE = next(v for v in CHANGELOG_DATA["versions"] if v.get("date"))
LATEST_VERSION = LATEST_RELEASE["version"]
LATEST_DATE = LATEST_RELEASE["date"]

WHATS_NEW_HEADING = {
    "en": f"What's new in {LATEST_VERSION}",
    "ja": f"{LATEST_VERSION} の新機能",
    "fr": f"Nouveautés {LATEST_VERSION}",
    "ru": f"Новое в {LATEST_VERSION}",
    "ko": f"{LATEST_VERSION} 새 기능",
    "es": f"Novedades en {LATEST_VERSION}",
    "pl": f"Nowości w {LATEST_VERSION}",
    "cs": f"Novinky ve verzi {LATEST_VERSION}",
    "de": f"Neu in {LATEST_VERSION}",
    "it": f"Novità nella {LATEST_VERSION}",
    "pt-BR": f"Novidades da {LATEST_VERSION}",
    "th": f"มีอะไรใหม่ใน {LATEST_VERSION}",
    "vi": f"Tính năng mới {LATEST_VERSION}",
    "zh-Hans": f"{LATEST_VERSION} 新功能",
    "zh-Hant": f"{LATEST_VERSION} 新功能",
    "tr": f"{LATEST_VERSION} yenilikleri",
    "id": f"Yang baru di {LATEST_VERSION}",
}

CHANGELOG_LINK_LABEL = {
    "en": "Full version history →",
    "ja": "すべての更新履歴を見る →",
    "fr": "Historique complet des versions →",
    "ru": "Полная история версий →",
    "ko": "전체 업데이트 내역 보기 →",
    "es": "Historial completo de versiones →",
    "pl": "Pełna historia zmian →",
    "cs": "Celá historie verzí →",
    "de": "Vollständiger Versionsverlauf →",
    "it": "Cronologia completa delle versioni →",
    "pt-BR": "Histórico completo de versões →",
    "th": "ดูประวัติการอัปเดตทั้งหมด →",
    "vi": "Xem toàn bộ lịch sử phiên bản →",
    "zh-Hans": "查看完整更新历史 →",
    "zh-Hant": "查看完整更新紀錄 →",
    "tr": "Tüm sürüm geçmişi →",
    "id": "Lihat riwayat versi lengkap →",
}


def x_spotlight_card(lang: str, x_url: str) -> str:
    h = RELEASE_620[lang]
    f = escape
    return f"""      <section class="x-spotlight-section" aria-label="X @SCPdocs">
        <div class="card-invert x-spotlight-banner">
          <div class="x-spotlight-copy">
            <p class="store-cta-kicker" style="margin:0 0 6px;">{f(h['x_kicker'])}</p>
            <h2 class="x-spotlight-title">{f(h['x_title'])}</h2>
            <p style="margin:0;color:#deddd7;">{f(h['x_copy'])}</p>
          </div>
          <a class="store-cta-link" href="{f(x_url)}" target="_blank" rel="noopener noreferrer">
            <span class="store-cta-link-main">{f(h['x_cta'])} ↗</span>
            <span class="store-cta-link-sub">{f(h['x_sub'])}</span>
          </a>
        </div>
      </section>"""


def english_discovery_promo(g) -> str:
    return """      <section class="home-reading-promo" aria-label="Search and collections">
        <form class="hero-catalog-search home-en-search" action="discover.html" method="get" role="search">
          <label for="home-catalog-query">Search 20,000+ English SCP articles</label>
          <div class="hero-catalog-search-row">
            <input id="home-catalog-query" name="q" type="search" placeholder="Number, title, or tag (e.g. 173, antimemetic)" autocomplete="off" />
            <button type="submit">Search</button>
          </div>
          <div class="hero-search-links" aria-label="Quick filters">
            <a href="discover.html?mode=popular">Top rated</a><a href="discover.html?mode=short">Short reads</a>
            <a href="discover.html?mode=eerie">Horror</a><a href="discover.html?kind=Tale">Tales</a>
            <a href="discover.html?kind=SCP-INT">SCP-INT</a><a href="discover.html?kind=GoI">GoI</a>
          </div>
        </form>
        <div class="home-search-actions">
          <a class="home-route-entry" href="discover.html"><span><strong>Search English catalog</strong><small>Filter by tag, Object Class, length &amp; score</small></span><b>→</b></a>
          <a class="home-route-entry" href="reading.html"><span><strong>Themed collections</strong><small>Curated lists for horror, short reads &amp; sci-fi</small></span><b>→</b></a>
          <a class="home-route-entry-sub" href="recommend.html"><span><strong>Pick by Taste</strong><small>Match SCPs from files you like &amp; content chips</small></span><b>→</b></a>
          <a class="home-route-entry-sub" href="links.html"><span><strong>Links &amp; Explainers</strong><small>2,300+ direct explainer &amp; video links</small></span><b>→</b></a>
        </div>
      </section>"""


def interactive_tools_promo(lang: str) -> str:
    if lang == "ja":
        return """      <section class="tools-promo-section" aria-label="おすすめツール・リンク集">
        <div class="tools-promo-grid">
          <a class="tools-promo-card" href="recommend-ja.html">
            <p class="section-label" style="margin:0 0 6px;">TASTE-BASED PICKER</p>
            <strong>迷ったら、好みからSCPを選ぶ →</strong>
            <span>好きなSCPや怖さ・読後感・雰囲気・テーマから、次に読む5本を提案します。</span>
          </a>
          <a class="tools-promo-card" href="links-ja.html">
            <p class="section-label" style="margin:0 0 6px;">SCP EXPLAINERS &amp; LINKS</p>
            <strong>SCP解説・リンク集（1,500件超の直リンク） →</strong>
            <span>アニヲタWiki・ピクシブ百科事典・公式ガイド・海外考察へのダイレクト導線。</span>
          </a>
        </div>
      </section>"""
    if lang == "en":
        return """      <section class="tools-promo-section" aria-label="Discovery tools and links">
        <div class="tools-promo-grid">
          <a class="tools-promo-card" href="recommend.html">
            <p class="section-label" style="margin:0 0 6px;">TASTE-BASED PICKER</p>
            <strong>Not sure what to read? Pick SCPs by Taste →</strong>
            <span>Choose SCPs you like or mix scare level, aftertaste, mood, and themes for 5 tailored picks.</span>
          </a>
          <a class="tools-promo-card" href="links.html">
            <p class="section-label" style="margin:0 0 6px;">SCP EXPLAINERS &amp; LINKS</p>
            <strong>SCP Links &amp; Explainers Directory →</strong>
            <span>Direct links to official SCP Wiki guides, r/SCPDeclassified, and The Exploring Series.</span>
          </a>
        </div>
      </section>"""
    return ""


def install(g):
    """Reuse the site's layout, hero, brand, screenshots and language routing."""
    for lang in g["LANGS"]:
        title, free, premium, share_title, share, scope = COPY[lang]
        h = RELEASE_620[lang]
        f = escape
        latest_items = LATEST_RELEASE["notes"][lang]
        latest_bullets = "\n".join(f"              <li>{f(item)}</li>" for item in latest_items)
        latest_label = WHATS_NEW_HEADING.get(lang, f"What's new in {LATEST_VERSION}")
        changelog_href = g["page_file"]("changelog", lang)
        changelog_label = CHANGELOG_LINK_LABEL.get(lang, "Full version history →")
        media_showcase = f"""<section class="release-showcase" aria-labelledby="whats-new-title">
          <p class="section-label">{f(latest_label)} · {f(LATEST_DATE)}</p>
          <h2 id="whats-new-title" class="section-title-lg">{f(h['whats_new_title'])}</h2>
          <p class="lede" style="margin-top:0;max-width:66ch;">{f(h['promo'])}</p>
          <div class="card" style="margin-top:18px;">
            <ul class="ft-list" style="margin-bottom:10px;">
{latest_bullets}
            </ul>
            <p style="margin:0;"><a class="home-text-link" href="{f(changelog_href)}">{f(changelog_label)}</a></p>
          </div>
          <div class="media-showcase-grid">
            <figure class="press-figure">
              <video class="tour-video" controls playsinline preload="metadata" poster="{f(g['screenshot_path'](lang, 'home'))}">
                <source src="press/scp-docs-6-2-0-tour.mp4" type="video/mp4" />
              </video>
              <figcaption>{f(h['tour_caption'])}</figcaption>
            </figure>
            <figure class="press-figure">
              <a href="press/scp-docs-translation-comparison.png" target="_blank" rel="noopener noreferrer">
                <img src="press/scp-docs-translation-comparison.png" alt="{f(h['translation_caption'])}" width="2400" height="1350" loading="lazy" />
              </a>
              <figcaption>{f(h['translation_caption'])}</figcaption>
            </figure>
          </div>
        </section>"""

        use_sidebar = lang in g.get("SIDEBAR_LOCALES", set())
        if use_sidebar:
            if lang == "ja":
                free_badge, prem_badge = "無料", "月額・年額"
                free_chips = (
                    "              <ul class=\"plan-chips\">\n"
                    "                <li>基本検索・タグ絞り込み・作者ページ</li>\n"
                    "                <li>4種スキン・フォロー1件無料</li>\n"
                    "                <li>お気に入り20 / 後で読む100</li>\n"
                    "              </ul>"
                )
                prem_chips = (
                    "              <ul class=\"plan-chips\">\n"
                    "                <li>広告非表示・機密書類/観測窓/認識フィルタスキン</li>\n"
                    "                <li>AI音声読み上げ＆プレーヤー・ハイライト・オフライン</li>\n"
                    "                <li>フォルダ・保存検索・フォロー無制限</li>\n"
                    "              </ul>"
                )
                mid_name, bottom_name, ad_size, ad_aria = "本文間・横長広告", "フッター直前・横長広告", "レスポンシブ横長", "広告"
            elif lang == "en":
                free_badge, prem_badge = "FREE", "MONTHLY / YEARLY"
                free_chips = (
                    "              <ul class=\"plan-chips\">\n"
                    "                <li>Search, tag filters &amp; author pages</li>\n"
                    "                <li>4 skins &amp; 1 free follow alert</li>\n"
                    "                <li>20 favorites / 100 read-later</li>\n"
                    "              </ul>"
                )
                prem_chips = (
                    "              <ul class=\"plan-chips\">\n"
                    "                <li>Ad-free &amp; Dossier / Observation Glass / Cognito skins</li>\n"
                    "                <li>AI read-aloud player, highlights, notes &amp; offline</li>\n"
                    "                <li>Folders, saved searches &amp; unlimited follows</li>\n"
                    "              </ul>"
                )
                mid_name, bottom_name, ad_size, ad_aria = "In-Content Ad", "Footer Ad", "Responsive Horizontal", "Advertisement"
            else:
                free_badge, prem_badge = "FREE", "PREMIUM"
                free_chips = ""
                prem_chips = ""
                mid_name, bottom_name, ad_size, ad_aria = "In-Content Ad", "Footer Ad", "Responsive Horizontal", "Advertisement"

            plan_grid = f"""<div class="plan-bento-grid">
            <article class="plan-card">
              <div class="plan-card-head"><h3>Free</h3><span class="plan-badge">{free_badge}</span></div>
{free_chips}
              <p>{f(free)}</p>
            </article>
            <article class="plan-card plan-card-premium">
              <div class="plan-card-head"><h3>Premium</h3><span class="plan-badge">{prem_badge}</span></div>
{prem_chips}
              <p>{f(premium)}</p>
            </article>
          </div>"""
            share_card = f'<div class="card share-bento-card"><h3>{f(share_title)}</h3><p>{f(share)}</p></div>'
            scope_html = f'<p class="scope-note">{f(scope)}</p>'
            mid_ad = g["ad_slot_html"]("mid", variant="banner", name=mid_name, size=ad_size, aria_label=ad_aria)
            bottom_ad = g["ad_slot_html"]("bottom", variant="banner", name=bottom_name, size=ad_size, aria_label=ad_aria)
        else:
            plan_grid = f"""<div class="grid-2">
            <article class="card"><h3>Free</h3><p>{f(free)}</p></article>
            <article class="card"><h3>Premium</h3><p>{f(premium)}</p></article>
          </div>"""
            share_card = f'<div class="card" style="margin-top:24px;"><h3>{f(share_title)}</h3><p>{f(share)}</p></div>'
            scope_html = f"<p>{f(scope)}</p>"
            mid_ad = ""
            bottom_ad = ""

        current = f"""<section class="released-section" aria-labelledby="released-title">
          <p class="section-label">SCP docs · {f(LATEST_VERSION)} · {f(LATEST_DATE)}</p>
          <h2 id="released-title" class="section-title-lg">{f(title)}</h2>
          {plan_grid}
          {share_card}
          {scope_html}
          <a class="btn-primary" href="{g['APP_STORE_URL']}" target="_blank" rel="noopener noreferrer">
            <span class="btn-main">App Store</span>
            <span class="btn-sub">iPhone / iPad · iOS 17+</span>
          </a>
        </section>"""

        x_card = "" if use_sidebar else x_spotlight_card(lang, g["X_URL"])

        old = g["INDEX"][lang]["body"]
        # Keep the existing search console in JA and existing hero in other locales.
        hero = old[: old.index("</section>") + len("</section>")]
        hero = hero.replace("13+", "16+")
        from fresh_feed_ui import render_fresh_feed_section

        fresh_feed = render_fresh_feed_section(lang)
        if lang == "ja":
            lead_sections = hero + fresh_feed
            features_link = '<a class="home-app-summary-link" href="features-ja.html">アプリの機能を見る →</a>'
            drawer_label = f"{LATEST_VERSION} の新機能・紹介動画・Free / Premium の詳細を見る"
        elif lang == "en":
            promo = english_discovery_promo(g)
            lead_sections = hero + promo + fresh_feed
            features_link = '<a class="home-app-summary-link" href="features.html">Explore all features →</a>'
            drawer_label = f"View {LATEST_VERSION} highlights, tour video & Free / Premium details"
        else:
            promo = g["reading_home_promo"](lang)
            lead_sections = hero + fresh_feed + promo
            features_link = (
                f'<a class="home-app-summary-link" href="{g["page_file"]("features", lang)}">{f(g["LANGS"][lang].nav["features"])} →</a>'
                if lang in g["FULL_PAGE_LANGS"]
                else ""
            )
            drawer_label = f"{LATEST_VERSION} · {f(title)}"

        app_summary_section = f"""      <section class="home-app-summary" aria-labelledby="home-app-summary-title">
        <div class="home-app-summary-head">
          <div>
            <p class="section-label">SCP DOCS FOR IPHONE &amp; IPAD · {f(LATEST_VERSION)}</p>
            <h2 id="home-app-summary-title" class="section-title-lg">{f(h['whats_new_title'])}</h2>
            <p>{f(h['promo'])}</p>
          </div>
          <div class="home-app-summary-cta">
            <a class="btn-primary" href="{g['APP_STORE_URL']}" target="_blank" rel="noopener noreferrer"><span class="btn-main">App Store ↗</span></a>
            {features_link}
          </div>
        </div>
        <details class="home-details-drawer">
          <summary>{drawer_label}</summary>
          <div class="home-details-drawer-body">
            {media_showcase}
            {current}
          </div>
        </details>
      </section>"""
        g["INDEX"][lang]["body"] = lead_sections + mid_ad + app_summary_section + bottom_ad + x_card + "</main>"

        if lang in g["FEATURES"]:
            kinds = ["home", "reader", "dossier", "search"]
            captions = h.get("screens_captions", ["Home", "Reader", "Dossier", "Search"])
            screens = "\n".join(
                f'<figure class="screen-frame"><img src="{g["screenshot_path"](lang, kind)}" alt="SCP docs · {f(cap)}" width="600" height="1304" loading="lazy" /><figcaption>{f(cap)}</figcaption></figure>'
                for kind, cap in zip(kinds, captions)
            )
            features_h1 = {
                "ja": "SCP docs の iOS アプリ",
                "en": "SCP docs iOS App",
                "fr": "Application iOS SCP docs",
                "ru": "Приложение SCP docs для iOS",
                "ko": "SCP docs iOS 앱",
                "es": "App iOS de SCP docs",
                "pl": "Aplikacja SCP docs na iOS",
                "cs": "Aplikace SCP docs pro iOS",
                "de": "SCP docs iOS-App",
                "it": "App iOS SCP docs",
                "pt-BR": "App SCP docs para iOS",
                "th": "แอป iOS SCP docs",
                "vi": "Ứng dụng iOS SCP docs",
                "zh-Hans": "SCP docs iOS 应用",
                "zh-Hant": "SCP docs iOS 應用程式",
                "tr": "SCP docs iOS Uygulaması",
                "id": "Aplikasi iOS SCP docs",
            }.get(lang, "SCP docs iOS App")
            g["FEATURES"][lang]["body"] = (
                '<main class="main-pad">'
                + f'<h1 class="page-h1">{f(features_h1)}</h1>'
                + media_showcase
                + mid_ad
                + current
                + f'<section style="margin-top:40px;"><p class="section-label">6.2.0 Screens · Home / Reader / Dossier / Search</p><div class="feature-shot-grid">{screens}</div></section>'
                + bottom_ad
                + x_card
                + "</main>"
            )

        data = g["SUPPORT_TEXT"][lang]
        old_faqs = data["faqs"]
        data["faqs"] = [old_faqs[0], old_faqs[1], (title, free), ("Premium", premium), (share_title, share)]
        g["SEARCH_SUPPORT_COPY"][lang] = (premium, premium)

    for lang, cmp in g["FEATURE_CMP"].items():
        cmp["rows"][6] = (cmp["rows"][6][0], "no", "yes")
