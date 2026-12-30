#!/usr/bin/env python3
from __future__ import annotations

from dataclasses import dataclass
from html import escape
from pathlib import Path
from textwrap import dedent

from added_locale_copy import (
    ADDED_INDEX_TEXT,
    ADDED_LANGUAGE_SPECS,
    ADDED_PRIVACY_TEXT,
    ADDED_SUPPORT_TEXT,
)
from extra_locales_copy import (
    ADDED_FEATURES_META,
    ADDED_SAFETY_TEXT,
    ADDED_TERMS_TEXT,
)
from reading_locale_copy import READING_LOCALES
from tools_locale_copy import (
    BRANCH_INFO,
    DISCOVER_COPY,
    LINKS_COPY,
    NAV_TOOLS,
    RECOMMEND_COPY,
)


ROOT = Path(__file__).resolve().parents[1]
BASE_URL = "https://scpdocs.link"
APP_STORE_URL = "https://apps.apple.com/app/scp-docs/id6765882660"
CONTACT_EMAIL = "scpdocs_admin@proton.me"
X_URL = "https://x.com/SCPdocs"
COPYRIGHT_HOLDER = "NutsWorks"
COPYRIGHT_YEAR = 2026

# Google AdSense & 2-column editorial sidebar configuration.
ADSENSE_CLIENT = "ca-pub-6247409434954317"
ADSENSE_SLOTS: dict[str, str] = {
    "sidebar": "8208148022",
    "mid": "6344402014",
    "bottom": "8233692049",
}
SIDEBAR_PAGES = {"index", "discover", "reading", "features", "support", "links"}
SIDEBAR_LOCALES = {
    "en", "ja", "fr", "ru", "ko", "es", "pl",
    "cs", "de", "it", "pt-BR", "th", "vi", "zh-Hans", "zh-Hant", "tr", "id",
}

SIDEBAR_APP_CTA: dict[str, str] = {
    "en": "Get SCP Docs on App Store",
    "ja": "iPhone・iPadアプリを見る",
    "fr": "Voir SCP Docs sur l’App Store",
    "ru": "SCP Docs в App Store",
    "ko": "App Store에서 앱 보기",
    "es": "Ver SCP Docs en App Store",
    "pl": "Zobacz SCP Docs w App Store",
    "cs": "Zobrazit SCP Docs v App Store",
    "de": "SCP Docs im App Store ansehen",
    "it": "Scopri SCP Docs su App Store",
    "pt-BR": "Ver SCP Docs na App Store",
    "th": "ดู SCP Docs บน App Store",
    "vi": "Xem SCP Docs trên App Store",
    "zh-Hans": "在 App Store 查看应用",
    "zh-Hant": "在 App Store 查看 App",
    "tr": "App Store’da SCP Docs’u gör",
    "id": "Lihat SCP Docs di App Store",
}

X_LOGO_SVG = (
    '<svg viewBox="0 0 24 24" width="16" height="16" fill="currentColor" aria-hidden="true">'
    '<path d="M18.244 2.25h3.308l-7.227 8.26 8.502 11.24H16.17l-5.214-6.817L4.99 21.75H1.68l7.73-8.835L1.254 2.25H8.08l4.713 6.231zm-1.161 17.52h1.833L7.084 4.126H5.117z"/>'
    "</svg>"
)

# Minimal "containment marker" favicon, URL-encoded inline SVG.
FAVICON_SVG = (
    "%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E"
    "%3Crect width='64' height='64' rx='12' fill='%230a0c0e'/%3E"
    "%3Ccircle cx='32' cy='34' r='15' fill='none' stroke='%23e13030' stroke-width='5'/%3E"
    "%3Crect x='28' y='8' width='8' height='12' fill='%23e13030'/%3E"
    "%3Ccircle cx='32' cy='34' r='5' fill='%23e13030'/%3E"
    "%3C/svg%3E"
)


@dataclass(frozen=True)
class Language:
    code: str
    suffix: str
    label: str
    html_lang: str
    og_locale: str
    switch_label: str
    switch_aria: str
    nav: dict[str, str]
    footer_back: str
    footer_contact: str


LANGS: dict[str, Language] = {
    "en": Language(
        code="en",
        suffix="",
        label="EN",
        html_lang="en",
        og_locale="en_US",
        switch_label="Language",
        switch_aria="Language switcher",
        nav={
            "index": "Home",
            "features": "Features",
            "privacy": "Privacy",
            "support": "Support",
            "terms": "Terms",
            "rating-safety": "Safety",
        },
        footer_back="Back to home",
        footer_contact="Contact",
    ),
    "ja": Language(
        code="ja",
        suffix="-ja",
        label="日本語",
        html_lang="ja",
        og_locale="ja_JP",
        switch_label="Language",
        switch_aria="言語切り替え",
        nav={
            "index": "ホーム",
            "features": "機能",
            "privacy": "プライバシー",
            "support": "サポート",
            "terms": "利用規約",
            "rating-safety": "安全方針",
        },
        footer_back="ホームへ戻る",
        footer_contact="連絡先",
    ),
    "fr": Language(
        code="fr",
        suffix="-fr",
        label="FR",
        html_lang="fr",
        og_locale="fr_FR",
        switch_label="Language",
        switch_aria="Sélection de la langue",
        nav={
            "index": "Accueil",
            "features": "Fonctionnalités",
            "privacy": "Confidentialité",
            "support": "Assistance",
            "terms": "Conditions",
            "rating-safety": "Sécurité",
        },
        footer_back="Retour à l'accueil",
        footer_contact="Contact",
    ),
    "ru": Language(
        code="ru",
        suffix="-ru",
        label="RU",
        html_lang="ru",
        og_locale="ru_RU",
        switch_label="Язык",
        switch_aria="Выбор языка",
        nav={
            "index": "Главная",
            "features": "Возможности",
            "privacy": "Конфиденциальность",
            "support": "Поддержка",
            "terms": "Условия",
            "rating-safety": "Безопасность",
        },
        footer_back="Назад на главную",
        footer_contact="Контакт",
    ),
    "ko": Language(
        code="ko",
        suffix="-ko",
        label="한국어",
        html_lang="ko",
        og_locale="ko_KR",
        switch_label="Language",
        switch_aria="언어 선택",
        nav={
            "index": "홈",
            "features": "기능",
            "privacy": "개인정보",
            "support": "지원",
            "terms": "이용약관",
            "rating-safety": "안전",
        },
        footer_back="홈으로 돌아가기",
        footer_contact="문의",
    ),
    "es": Language(
        code="es",
        suffix="-es",
        label="ES",
        html_lang="es",
        og_locale="es_ES",
        switch_label="Idioma",
        switch_aria="Selector de idioma",
        nav={
            "index": "Inicio",
            "features": "Funciones",
            "privacy": "Privacidad",
            "support": "Soporte",
            "terms": "Términos",
            "rating-safety": "Seguridad",
        },
        footer_back="Volver al inicio",
        footer_contact="Contacto",
    ),
    "pl": Language(
        code="pl",
        suffix="-pl",
        label="PL",
        html_lang="pl",
        og_locale="pl_PL",
        switch_label="Język",
        switch_aria="Wybór języka",
        nav={
            "index": "Start",
            "features": "Funkcje",
            "privacy": "Prywatność",
            "support": "Wsparcie",
            "terms": "Warunki",
            "rating-safety": "Bezpieczeństwo",
        },
        footer_back="Powrót na stronę główną",
        footer_contact="Kontakt",
    ),
}

FULL_PAGE_LANGS = tuple(LANGS)
ADDED_PAGE_LANGS = tuple(ADDED_LANGUAGE_SPECS)

for code, spec in ADDED_LANGUAGE_SPECS.items():
    LANGS[code] = Language(code=code, **spec)


PAGE_ORDER = ["index", "features", "privacy", "support", "terms", "rating-safety"]
ADDED_LOCALIZED_PAGES = {"index", "privacy", "support"}


def page_available(page: str, lang_code: str) -> bool:
    if page in {"guide-classes", "guide-glossary", "guide-goi"}:
        return lang_code in {"en", "ja"}
    return lang_code in LANGS and page in {
        "index",
        "discover",
        "recommend",
        "reading",
        "links",
        "features",
        "support",
        "privacy",
        "terms",
        "rating-safety",
        "changelog",
    }


def page_file(page: str, lang_code: str) -> str:
    if not page_available(page, lang_code):
        return page_file(page, "en")
    suffix = LANGS[lang_code].suffix
    if page == "index":
        return "index.html" if lang_code == "en" else f"index{suffix}.html"
    return f"{page}{suffix}.html"


def page_url(page: str, lang_code: str) -> str:
    if page == "index" and lang_code == "en":
        return f"{BASE_URL}/"
    return f"{BASE_URL}/{page_file(page, lang_code)}"


def screenshot_path(lang_code: str, kind: str) -> str:
    # 6.2.0 Home screenshots exist for all 17 site locales; feature screens exist
    # for the 7 full-page locales and fall back to English for added locales.
    normalized = lang_code.lower()
    if kind == "home":
        return f"assets/images/home-{normalized}.png"
    if kind in {"reader", "dossier", "search", "downloads"}:
        shot_lang = normalized if lang_code in FULL_PAGE_LANGS else "en"
        return f"assets/images/{kind}-{shot_lang}.png"
    shot_lang = normalized if lang_code in {"en", "ja", "fr", "ru", "ko"} else "en"
    return f"assets/images/{kind}-{shot_lang}.png"


def screenshot_url(lang_code: str, kind: str) -> str:
    return f"{BASE_URL}/{screenshot_path(lang_code, kind)}"


def linked_versions(page: str, active_lang: str) -> str:
    links = []
    for code, lang in LANGS.items():
        if not page_available(page, code):
            continue
        current = ' aria-current="true"' if code == active_lang else ""
        links.append(
            f'<a href="{page_file(page, code)}"{current} lang="{lang.html_lang}">{lang.label}</a>'
        )
    return "\n".join(f"            {link}" for link in links)


def head_alternates(page: str) -> str:
    rows = [
        f'  <link rel="alternate" hreflang="{code}" href="{page_url(page, code)}" />'
        for code in LANGS
        if page_available(page, code)
    ]
    rows.append(f'  <link rel="alternate" hreflang="x-default" href="{page_url(page, "en")}" />')
    return "\n".join(rows)


def og_locale_alternates(page: str, active_lang: str) -> str:
    return "\n".join(
        f'  <meta property="og:locale:alternate" content="{lang.og_locale}" />'
        for code, lang in LANGS.items()
        if code != active_lang and page_available(page, code)
    )


def nav(page: str, active_lang: str) -> str:
    lang = LANGS[active_lang]
    tools = NAV_TOOLS[active_lang]
    index_current = ' aria-current="page"' if page == "index" else ""
    discover_current = ' aria-current="page"' if page == "discover" else ""
    recommend_current = ' aria-current="page"' if page == "recommend" else ""
    reading_current = ' aria-current="page"' if page == "reading" else ""
    links_current = ' aria-current="page"' if page == "links" else ""
    features_current = ' aria-current="page"' if page == "features" else ""
    support_current = ' aria-current="page"' if page == "support" else ""
    discover_href = page_file("discover", active_lang)
    features_label = "アプリ" if active_lang == "ja" else lang.nav["features"]
    rows = [
        f'            <a href="{page_file("index", active_lang)}"{index_current}>{lang.nav["index"]}</a>',
        f'            <a href="{discover_href}"{discover_current}>{tools["discover"]}</a>',
        f'            <a href="{page_file("recommend", active_lang)}"{recommend_current}>{tools["recommend"]}</a>',
        f'            <a href="{page_file("reading", active_lang)}"{reading_current}>{READING_LOCALES[active_lang]["nav_reading"]}</a>',
        f'            <a href="{page_file("links", active_lang)}"{links_current}>{tools["links"]}</a>',
        f'            <a href="{page_file("features", active_lang)}"{features_current}>{features_label}</a>',
        f'            <a href="{page_file("support", active_lang)}"{support_current}>{lang.nav["support"]}</a>',
        f'            <a class="nav-store" href="{APP_STORE_URL}" target="_blank"\n'
        '              rel="noopener noreferrer">App Store</a>',
    ]
    return "\n".join(rows)


def header(page: str, active_lang: str, brand_line: str, title: str) -> str:
    from home_v3 import header_tagline

    lang = LANGS[active_lang]
    home = page_file("index", active_lang)
    mobile_cta_label = "アプリ" if active_lang == "ja" else ("Get the app" if active_lang == "en" else "App Store")
    hidden_h1 = (
        f'\n          <h1 class="visually-hidden">{title}</h1>'
        if page not in {"index", "features", "support", "discover", "reading", "recommend", "links", "guide-classes", "guide-glossary", "guide-goi"}
        else ""
    )
    brand = f"""        <div class="site-brand-block">
          <a class="site-brand" href="{home}" aria-label="SCP Docs">
            <img src="assets/images/app-icon-6.0.0.png" alt="" width="64" height="64" />
            <span class="site-brand-copy">
              <span class="site-wordmark"><strong>SCP</strong><span>docs</span></span>
              <span class="site-brand-tagline">{header_tagline(active_lang)}</span>
            </span>
          </a>
          <a class="mobile-store-cta" href="{APP_STORE_URL}" target="_blank" rel="noopener noreferrer">{mobile_cta_label}</a>{hidden_h1}
        </div>"""
    language_control = f"""          <details class="language-menu">
            <summary>{lang.switch_label}</summary>
            <div class="language-options" aria-label="{lang.switch_aria}">
{linked_versions(page, active_lang)}
            </div>
          </details>"""
    return f"""    <header class="terminal-header header-v3">
      <div class="terminal-header-inner">
{brand}
        <div class="terminal-header-actions">
{language_control}
          <nav class="nav" aria-label="Primary navigation">
{nav(page, active_lang)}
          </nav>
        </div>
      </div>
    </header>"""


def footer(active_lang: str, page_title: str) -> str:
    lang = LANGS[active_lang]
    from changelog_page import CHANGELOG_TEXT

    legal_links = f"""
          <div class="footer-site-links">
          <a href="{page_file("privacy", active_lang)}">{lang.nav["privacy"]}</a>
          <a href="{page_file("terms", active_lang)}">{lang.nav["terms"]}</a>
          <a href="{page_file("rating-safety", active_lang)}">{lang.nav["rating-safety"]}</a>
          <a href="{page_file("changelog", active_lang)}">{CHANGELOG_TEXT[active_lang][0]}</a>
        </div>"""
    return f"""    <footer class="site-footer">
      <div class="site-footer-inner">
        <div>
          <strong>SCP Docs</strong> — {page_title}{legal_links}
        </div>
        <div>
          {lang.footer_contact}: <a href="mailto:{CONTACT_EMAIL}">{CONTACT_EMAIL}</a><br />
          X: <a href="{X_URL}" target="_blank" rel="noopener noreferrer">@SCPdocs</a><br />
          <span class="ft-muted"><a href="{page_file("index", active_lang)}">{lang.footer_back}</a></span><br />
          <span class="ft-muted">&copy; {COPYRIGHT_YEAR} {COPYRIGHT_HOLDER}</span>
        </div>
      </div>
    </footer>"""


def ad_slot_html(
    slot_key: str,
    *,
    variant: str = "banner",
    name: str = "コンテンツ内広告",
    size: str = "レスポンシブ横長",
    aria_label: str = "広告",
) -> str:
    slot_id = ADSENSE_SLOTS.get(slot_key, "")
    ad_format = "rectangle" if variant == "sidebar" else "horizontal"
    slot_attr = f' data-ad-slot="{escape(slot_id, quote=True)}"' if slot_id else ' data-ad-slot=""'
    return f"""<aside class="ad-slot ad-slot-{variant}" aria-label="{escape(aria_label, quote=True)}" data-ad-name="{escape(name, quote=True)}" data-ad-size="{escape(size, quote=True)}" data-ad-slot-id="{escape(slot_id, quote=True)}">
        <div class="ad-slot-label"><span>ADVERTISEMENT</span></div>
        <div class="ad-slot-frame">
          <ins class="adsbygoogle" style="display:block" data-ad-client="{ADSENSE_CLIENT}"{slot_attr} data-ad-format="{ad_format}" data-full-width-responsive="true"></ins>
        </div>
      </aside>"""


def right_sidebar(lang_code: str, *, page: str = "") -> str:
    from released_product_copy import RELEASE_620

    h = RELEASE_620.get(lang_code, RELEASE_620["en"])
    f = escape
    app_cta = SIDEBAR_APP_CTA.get(lang_code, SIDEBAR_APP_CTA["en"])
    if lang_code == "ja":
        aside_label = "X公式アカウントと広告"
        ad_name = "追従サイドバー広告"
        ad_size = "300×250"
        ad_aria = "広告"
    else:
        aside_label = "Official X & Advertisement"
        ad_name = "Sticky Sidebar Ad"
        ad_size = "300×250"
        ad_aria = "Advertisement"
    sidebar_app_block = ""
    if page == "links":
        from links_page import build_links_app_showcase
        sidebar_app_block = "\n" + build_links_app_showcase(lang_code, placement="sidebar")
    sidebar_ad = ad_slot_html(
        "sidebar",
        variant="sidebar",
        name=ad_name,
        size=ad_size,
        aria_label=ad_aria,
    )
    return f"""    <aside class="site-sidebar" aria-label="{f(aside_label)}">
      <div class="sidebar-x-card">
        <div class="sidebar-x-head">
          <span class="sidebar-x-icon">{X_LOGO_SVG}</span>
          <div class="sidebar-x-meta">
            <span class="sidebar-x-kicker">DAILY SCP SPOTLIGHT</span>
            <span class="sidebar-x-handle">@SCPdocs</span>
          </div>
        </div>
        <h2 class="sidebar-x-title">{f(h['x_title'])}</h2>
        <p class="sidebar-x-desc">{f(h['x_copy'])}</p>
        <a class="sidebar-x-cta" href="{f(X_URL)}" target="_blank" rel="noopener noreferrer">
          <span>{f(h['x_cta'])}</span>
          <span aria-hidden="true">↗</span>
        </a>
        <a class="sidebar-x-cta-sub" href="{f(APP_STORE_URL)}" target="_blank" rel="noopener noreferrer">
          <span>{f(app_cta)}</span>
          <span aria-hidden="true">↗</span>
        </a>
      </div>{sidebar_app_block}
      {sidebar_ad}
    </aside>"""


def layout(
    page: str,
    lang_code: str,
    *,
    title: str,
    description: str,
    brand_line: str,
    h1: str,
    page_title: str,
    body: str,
    og_type: str = "article",
    image: bool = False,
    script: str | None = None,
    faqs: list[tuple[str, str]] | None = None,
    reading_themes: list[dict[str, object]] | None = None,
) -> str:
    from seo_structured_data import build_json_ld

    lang = LANGS[lang_code]
    favicon = "assets/images/app-icon-6.0.0.png"
    from home_v3 import HOME_V3_LANGS

    use_ads = lang_code in SIDEBAR_LOCALES and page in SIDEBAR_PAGES
    use_sidebar = use_ads and not (page == "index" and lang_code in HOME_V3_LANGS)
    page_script_tag = f'\n  <script src="{script}" defer></script>' if script else ""
    explainer_script_tag = (
        '\n  <script src="assets/explainer-links.js" defer></script>'
        if page in {"discover", "reading", "recommend", "links"}
        else ""
    )
    rss_link_tag = ""
    if page == "index" and lang_code == "en":
        rss_link_tag = f'\n  <link rel="alternate" type="application/rss+xml" title="SCP Docs — New &amp; Daily SCP Picks" href="{BASE_URL}/feed.xml" />'
    elif page == "index" and lang_code == "ja":
        rss_link_tag = f'\n  <link rel="alternate" type="application/rss+xml" title="SCP Docs — 新着・今日のピックアップSCP" href="{BASE_URL}/feed-ja.xml" />'
    ads_head_tags = (
        f'\n  <script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client={ADSENSE_CLIENT}" crossorigin="anonymous"></script>'
        '\n  <script src="assets/ads.js" defer></script>'
        if use_ads
        else ""
    )
    image_url = screenshot_url(lang_code, "home")
    if image:
        image_tags = f"""
  <meta property="og:image" content="{image_url}" />
  <meta name="twitter:card" content="summary_large_image" />
  <meta name="twitter:image" content="{image_url}" />"""
    else:
        image_tags = '\n  <meta name="twitter:card" content="summary" />'

    json_ld_tag = build_json_ld(
        page,
        lang_code,
        url=page_url(page, lang_code),
        html_lang=lang.html_lang,
        title=title,
        description=description,
        image_url=image_url,
        app_store_url=APP_STORE_URL,
        base_url=BASE_URL,
        home_url=page_url("index", lang_code),
        home_label=lang.nav["index"],
        page_label=page_title,
        faqs=faqs,
        reading_themes=reading_themes,
    )

    wrapper_class = "layout-wide has-sidebar" if use_sidebar else "layout-wide"
    content_block = (
        f'    <div class="site-shell">\n{body}\n\n{right_sidebar(lang_code, page=page)}\n    </div>'
        if use_sidebar
        else body
    )

    html = f"""<!DOCTYPE html>
<html lang="{lang.html_lang}">

<head>
  <meta charset="utf-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover" />
  <meta name="apple-itunes-app" content="app-id=6765882660" />
  <meta name="description" content="{escape(description, quote=True)}" />
  <meta name="theme-color" content="#f4f0e6" />
  <link rel="icon" href="{favicon}" />
  <title>{escape(title)}</title>
  <link rel="canonical" href="{page_url(page, lang_code)}" />{rss_link_tag}
{head_alternates(page)}
  <meta property="og:type" content="{og_type}" />
  <meta property="og:site_name" content="SCP Docs" />
  <meta property="og:locale" content="{lang.og_locale}" />
{og_locale_alternates(page, lang_code)}
  <meta property="og:title" content="{escape(title, quote=True)}" />
  <meta property="og:description" content="{escape(description, quote=True)}" />
  <meta property="og:url" content="{page_url(page, lang_code)}" />{image_tags}
  <meta name="twitter:title" content="{escape(title, quote=True)}" />
  <meta name="twitter:description" content="{escape(description, quote=True)}" />{json_ld_tag}
  <link rel="stylesheet" href="assets/styles.css" />
  <script src="assets/header-compact.js" defer></script>
  <script src="assets/analytics.js?v=20260831-1" defer></script>{ads_head_tags}{explainer_script_tag}{page_script_tag}
</head>

<body>
  <div class="{wrapper_class}">
{header(page, lang_code, brand_line, h1)}

{content_block}

{footer(lang_code, page_title)}
  </div>
</body>

</html>
"""
    return html


INDEX_STRINGS: dict[str, dict[str, object]] = {
    "en": {
        "title": "SCP Docs — 24,000+ SCP Articles & Multi-Branch Reader for iPhone",
        "description": "Search 24,000+ SCP articles, Tales, Canons, and GoIs in your browser, or read official SCP sites worldwide in your own language in SCP Docs for iPhone and iPad.",
        "lede": "SCP Docs is a <strong>native iOS reader</strong> for <strong>24,000+ SCP reports from official sites worldwide</strong>. Browse SCPs, Tales, Canons, and GoIs with clear tags, read other branches translated right in the app, customize your Home screen, and switch between 5 skins including Sigma-9 and Dossier.",
        "hero_alt": "English SCP Docs 6.2.0 home screen with continue reading, recommended articles, archive routes, and search",
        "cta_main": "Get on the App Store",
        "cta_sub": "iPhone / iPad · iOS 17+",
        "cta2_main": "Explore the features",
        "cta2_sub": "What's new in 6.3.2",
        "badges": ["24,000+ articles", "In-app translation", "5 skins", "No account needed"],
        "stats": [
            ("17", "archive branches"),
            ("24k+", "SCP articles"),
            ("5", "reader skins"),
            ("0", "accounts required"),
        ],
        "screens_title": "Screens that match the workflow",
        "screens": [
            ("home", "Home screen with branch selection, continue reading, archive routes, and quick filters", "Home: branch, archive routes, and continue reading"),
            ("catalog", "SCP catalog list with article rows, series filters, and block filters", "Catalog: browse articles before you know the number"),
            ("library", "Library history screen with read status, ratings, bookmarks, quick actions, and sort controls", "Library: history, ratings, bookmarks, and saved state"),
            ("search", "Search screen with number, keyword, tag, site, type, Object Class, and advanced filters", "Search: number, keyword, tag, and advanced filters"),
        ],
        "workspace_title": "Browse the archive, then keep your place",
        "workspace_p1": "The app is organized around Home, Library, Search, and Settings. Home acts as the archive entry point, with continue-reading, quick search presets, random discovery, and directory routes for SCP reports, Tales, Canons, Canon series, Groups of Interest, guides, and related collections.",
        "workspace_p2": "Library turns browsing into a personal shelf. History, read status, ratings, bookmarks, read-later items, scroll position, memos, folders, and resume-reading data stay tied to the articles you open, so your path through the archive remains visible on device. Articles reopen automatically at your last scroll position, and Read Later items are stored for offline reading automatically.",
        "scope_title": "Official sites worldwide, one archive workflow",
        "scope_p": "SCP Docs supports the English main SCP Foundation archive plus the Japanese, French, Russian, Korean, Spanish, Polish, Chinese, Thai, German, Italian, Portuguese, Vietnamese, Czech, Traditional Chinese, Turkish, and Indonesian branches. Switching branches changes Home, search, in-app lists, article destinations, and the app UI language. SCP International and translated archive entry points are listed where catalog data is available.",
        "scope_items": [
            ("Archive lists", "Start from branch-aware directories for SCP articles, Tales, Canons, Canon series, GoI, Joke SCPs, SCP-EX, collections, recent articles, and related routes."),
            ("Catalogs", "Every catalog adds an \"Unread only\" filter, sort by number or official rating, and a \"Top rated\" lens gathering each branch's highest-rated articles."),
            ("Search", "All search tools are free: combine document types and branches, then filter by number, title, tags, Object Class, document text, memos, reading status, official score, length, ratings, and saved state. Saved searches and new-match alerts are free too."),
            ("Library", "Save articles as bookmarks or read-later items, rate them, add memos, group favorites into folders, and resume from stored scroll positions."),
            ("Reader", "Cleaner typography, themes, scroll tools, better dark mode, and more faithful rendering for specially formatted source pages."),
        ],
        "premium_title": "Tools for deeper reading",
        "premium_cols": [
            [
                ("Reading stats", "Reading time, catalog coverage, frequently read Object Classes and tags, rating trends, memo insights, backlog status, and logs by day, month, and year."),
                ("Personal memos", "Premium unlocks memo editing so you can leave private notes on articles and sync them through your own iCloud Drive when available."),
                ("Bookmark folders", "Organize saved articles into folders that can sync through your own iCloud Drive, along with memos and saved searches."),
            ],
            [
                ("Listen and save", "Text-to-speech reads article text aloud in the article's own language rather than the app language, and offline snapshots keep eligible saved articles available without a connection."),
                ("Share as cards", "Turn an article or selected list into a styled share card for X and other social apps, with templates and optional comments."),
                ("Ads and limits", "Premium hides ads, expands save limits, and unlocks memo editing. A rewarded ad can grant temporary Premium access when available."),
            ],
        ],
        "req_title": "System requirements",
        "req_items": [
            ("OS", "iOS 17 or later."),
            ("Network", "required for catalog refresh, online article viewing, source-site content, ads, purchase checks, and app links."),
            ("Accounts", "no SCP Foundation or Wikidot account is required for reading in the app."),
        ],
        "cta_title": "Open the archive",
        "legal_p": "Source articles, author credits, copyright notices, and licensing terms remain governed by their source sites. SCP-related works are commonly published under Creative Commons BY-SA 3.0, but each source page is authoritative.",
        "store_name": "SCP Docs for iPhone",
        "store_note": "Built for iOS 17 and later. App UI supports seventeen languages, including English, Japanese, French, Russian, Korean, Spanish, Polish, Chinese, Thai, German, Italian, Portuguese, Vietnamese, Czech, Traditional Chinese, Turkish, and Indonesian.",
        "store_main": "Get on the App Store",
    },
    "ja": {
        "title": "SCP Docs — SCP記事を探す・読む",
        "description": "SCP-JP、翻訳SCP、Tales、Canon、GoIをブラウザで検索し、iPhone・iPadではSCP Docsでそのまま読めるSCPリーダーです。",
        "lede": "SCP、Tales、Canon、GoIを、番号・タイトル・タグから検索できます。文書種別、Object Class、長さ、Wiki評価を組み合わせて、次に読む記事を探せます。iPhone・iPadでは検索結果を<strong>SCP Docs</strong>で開けます。",
        "hero_alt": "続きから読む、書庫ルート、検索フィルタを表示した日本語UIのSCP Docsホーム画面",
        "cta_main": "App Store で入手",
        "cta_sub": "iPhone · iOS 17+",
        "cta2_main": "機能を見る",
        "cta2_sub": "Field guide",
        "badges": ["SCP記事リーダー", "無料 + プレミアム", "16+", "アカウント不要"],
        "stats": [
            ("17", "対応支部"),
            ("横断", "カタログ検索"),
            ("0", "必要なアカウント"),
            ("17+", "対応 iOS"),
        ],
        "screens_title": "ワークフローに対応した画面",
        "screens": [
            ("home", "支部選択、続きから読む、書庫ルート、クイックフィルタを表示したホーム画面", "ホーム: 支部、書庫ルート、続きから読む"),
            ("catalog", "シリーズと番号ブロックで記事を探せるSCPカタログ画面", "カタログ: 番号を知らなくても一覧から探す"),
            ("library", "読書状態、評価、ブックマーク、保存状態を表示したライブラリ画面", "ライブラリ: 履歴、評価、ブックマーク、保存状態"),
            ("search", "番号、キーワード、タグ、支部、種別、Object Class、高度な絞り込みを表示した検索画面", "検索: 番号、キーワード、タグ、高度な絞り込み"),
        ],
        "workspace_title": "読む、探す、整理する、戻ってくる",
        "workspace_p1": "アプリはホーム、書庫、検索、設定を中心に構成されています。現在のホームは「続きから読む」、検索プリセット、ランダム発見、Stories / Tales / Canons / Series / GoI / ガイド類などへ進む整理されたディレクトリを備えます。",
        "workspace_p2": "閲覧履歴、読了状態、評価、ブックマーク、後で読む、スクロール位置、メモ、フォルダ、続きから読むデータを記事に結びつけて保存し、読んできた経路を端末内で見失いにくくします。記事は前回のスクロール位置から自動的に開き、「後で読む」に入れた記事は自動でオフライン保存されます。",
        "scope_title": "世界中の公式サイトをひとつの読書フローに",
        "scope_p": "英語本家 SCP Foundation アーカイブと、日本・フランス・ロシア・韓国・スペイン・ポーランド・中国・タイ・ドイツ・イタリア・ポルトガル・ベトナム・チェコ・繁体字中国・トルコ・インドネシア支部に対応しています。支部を切り替えると、ホーム、検索、アプリ内リスト、記事リンク先、アプリUI言語が切り替わります。データがある範囲で SCP International や翻訳アーカイブの入口も整理します。",
        "scope_items": [
            ("書庫リスト", "SCP記事、Tales、Canons、Canonシリーズ、GoI、Joke SCP、SCP-EX、コレクション、新着記事、関連ディレクトリ。"),
            ("カタログ", "各カタログに「未読のみ」フィルタ、番号順・公式評価順の並び替え、各支部の評価上位記事をまとめた「評価の高い記事」レンズを追加。"),
            ("検索", "検索機能はすべて無料です。対象文書や支部を組み合わせ、番号・タイトル・タグ・Object Class・本文・メモ・読書状態・公式評価・長さ・好み度・保存状態まで絞り込めます。検索条件の保存と新着通知も無料で使えます。"),
            ("書庫", "ブックマーク、後で読む、評価、メモ、フォルダ、スクロール位置を記事に結びつけて、あとから戻れる状態にします。"),
            ("リーダー", "文字組み、テーマ、スクロール操作、ダークモード、特殊レイアウト記事の再現性を見直した本文表示。"),
        ],
        "premium_title": "深く読むためのツール",
        "premium_cols": [
            [
                ("読書統計", "読書時間、カタログ読了率、よく読むオブジェクトクラスやタグ、評価傾向、メモ、積読、曜日・月・年ごとの記録を表示します。"),
                ("個人メモ", "プレミアムでは記事へのメモ編集を解放し、利用可能な場合は自分の iCloud Drive 経由で同期できます。"),
                ("ブックマークフォルダ", "保存した記事をフォルダで整理し、メモや保存検索とともに自分の iCloud Drive 経由で同期できます。"),
            ],
            [
                ("聴く、保存する", "読み上げ機能はアプリ言語ではなく記事自体の言語で本文を音声再生し、対象記事のオフライン保存で通信がない場面でも読み返せます。"),
                ("カードで共有", "記事や選んだリストを、X などで共有しやすいカード画像にできます。テンプレートとコメントにも対応します。"),
                ("広告と上限", "プレミアムでは広告非表示、保存上限拡張、メモ編集を利用できます。利用可能な場合はリワード広告で一時的にプレミアムを解放できます。"),
            ],
        ],
        "req_title": "動作環境",
        "req_items": [
            ("OS", "iOS 17以降。"),
            ("通信", "カタログ更新、オンライン記事表示、元サイトコンテンツ、広告、購入確認、外部リンクに必要です。"),
            ("アカウント", "アプリで読むだけなら SCP Foundation や Wikidot のアカウントは不要です。"),
        ],
        "cta_title": "SCP Docsで読む",
        "legal_p": "記事本文、著者表示、著作権表示、ライセンス条件は各提供元サイトが正本です。SCP 関連作品は一般に Creative Commons BY-SA 3.0 のもとで公開されていますが、個別ページの表示が優先されます。",
        "store_name": "SCP Docs for iPhone",
        "store_note": "iOS 17以降に対応。アプリUIは英語・日本語・フランス語・ロシア語・韓国語・スペイン語・ポーランド語・簡体字中国語・タイ語・ドイツ語・イタリア語・ポルトガル語・ベトナム語・チェコ語・繁体字中国語・トルコ語・インドネシア語に対応しています。",
        "store_main": "App Store で見る",
    },
    "fr": {
        "title": "SCP Docs — Archive de la Fondation pour iPhone",
        "description": "SCP Docs est un lecteur iOS pour les archives SCP Wiki, avec recherche par branche, état de lecture, recherches enregistrées, partage et outils Premium.",
        "lede": "SCP Docs est un <strong>lecteur iOS conçu pour les articles du SCP Wiki et de ses branches</strong>. Il transforme les pages publiques en espace de lecture natif pour parcourir les archives, chercher par branche, sauvegarder ce qui compte et reprendre vos rapports en cours.",
        "hero_alt": "Écran d'accueil SCP Docs en français avec reprise de lecture, routes d'archive et filtres de recherche",
        "cta_main": "Voir sur l'App Store",
        "cta_sub": "iPhone · iOS 17+",
        "cta2_main": "Découvrir les fonctions",
        "cta2_sub": "Field guide",
        "badges": ["Lecteur SCP Wiki", "Gratuit + Premium", "16+", "Sans compte"],
        "stats": [
            ("17", "branches d'archives"),
            ("10+", "routes d'archive"),
            ("0", "compte requis"),
            ("17+", "conçu pour iOS"),
        ],
        "screens_title": "Écrans alignés sur le flux",
        "screens": [
            ("home", "Accueil avec sélection de branche, reprise de lecture, routes d'archive et filtres rapides", "Accueil : branche, routes d'archive et reprise"),
            ("catalog", "Liste de catalogue SCP avec séries, blocs et lignes d'articles", "Catalogue : parcourir avant de connaître le numéro"),
            ("library", "Bibliothèque avec historique, état de lecture, notes, favoris et actions rapides", "Bibliothèque : historique, notes, favoris et état sauvegardé"),
            ("search", "Recherche avec numéro, mot-clé, tag, branche, type, classe d'objet et filtres avancés", "Recherche : numéro, mot-clé, tag et filtres avancés"),
        ],
        "workspace_title": "Lire, chercher, organiser, reprendre",
        "workspace_p1": "L'app s'organise autour d'Accueil, Bibliothèque, Recherche et Réglages. L'accueil met en avant la reprise de lecture, les préréglages de recherche, la découverte aléatoire et des itinéraires plus clairs vers Stories, Tales, Canons, Series, GoI, guides et collections associées.",
        "workspace_p2": "Historique, état lu/non lu, notes, favoris, éléments à lire plus tard, position de défilement, mémos, dossiers et reprise de lecture restent liés aux articles ouverts, pour garder votre parcours visible sur l'appareil. Les articles se rouvrent automatiquement à votre dernière position de défilement, et les éléments « À lire plus tard » sont stockés automatiquement hors ligne.",
        "scope_title": "Les sites officiels du monde entier, un même flux de lecture",
        "scope_p": "SCP Docs prend en charge l'archive principale anglaise de la SCP Foundation ainsi que les branches japonaise, française, russe, coréenne, espagnole, polonaise, chinoise, thaïlandaise, allemande, italienne, portugaise, vietnamienne, tchèque, chinoise traditionnelle, turque et indonésienne. Changer de branche modifie l'accueil, la recherche, les listes intégrées, les destinations d'articles et la langue de l'interface. SCP International et les archives traduites sont listés lorsque les données existent.",
        "scope_items": [
            ("Listes d'archives", "SCP, Tales, Canons, séries Canon, GoI, Joke SCP, SCP-EX, collections, articles récents et répertoires associés."),
            ("Catalogues", "Chaque catalogue ajoute un filtre « Non lus », un tri par numéro ou note officielle, et une loupe « Les mieux notés » réunissant les articles les mieux notés de chaque branche."),
            ("Recherche", "Tous les outils de recherche sont gratuits : combinez types de documents et branches, puis filtrez par numéro, titre, tags, classe d'objet, texte, mémos, état de lecture, score officiel, longueur, notes et état de sauvegarde. Les recherches enregistrées et alertes sont également gratuites."),
            ("Bibliothèque", "favoris, à lire plus tard, notes, mémos, dossiers et position de défilement restent liés aux articles pour y revenir plus facilement."),
            ("Lecteur", "typographie plus claire, thèmes, outils de défilement, meilleur mode sombre et rendu plus fidèle des pages à mise en forme spéciale."),
        ],
        "premium_title": "Des outils pour lire plus loin",
        "premium_cols": [
            [
                ("Statistiques de lecture", "Temps de lecture, progression du catalogue, classes d'objet et tags les plus lus, tendances de notes, mémos, pile à lire et journaux par jour, mois et année."),
                ("Mémos personnels", "Premium permet de modifier des mémos privés sur les articles et de les synchroniser via votre propre iCloud Drive lorsqu'il est disponible."),
                ("Dossiers de favoris", "Organisez les articles sauvegardés dans des dossiers pouvant se synchroniser via votre iCloud Drive, avec mémos et recherches enregistrées."),
            ],
            [
                ("Écouter et sauvegarder", "La synthèse vocale lit les articles à voix haute dans la langue de l'article plutôt que celle de l'app, et les instantanés hors ligne gardent les articles éligibles accessibles sans connexion."),
                ("Partager en cartes", "Transformez un article ou une liste choisie en carte de partage pour X et d'autres apps sociales, avec modèles et commentaire facultatif."),
                ("Publicités et limites", "Premium masque les publicités, étend les limites de sauvegarde et déverrouille l'édition de mémos. Une publicité récompensée peut donner un accès Premium temporaire lorsqu'elle est disponible."),
            ],
        ],
        "req_title": "Configuration requise",
        "req_items": [
            ("OS", "iOS 17 ou version ultérieure."),
            ("Réseau", "requis pour actualiser les catalogues, lire en ligne, charger les sites sources, publicités, vérifications d'achat et liens externes."),
            ("Comptes", "aucun compte SCP Foundation ou Wikidot n'est requis pour lire dans l'app."),
        ],
        "cta_title": "Ouvrir l'archive",
        "legal_p": "Les articles sources, crédits d'auteurs, mentions de copyright et conditions de licence restent régis par les sites sources. Les œuvres SCP sont généralement publiées sous Creative Commons BY-SA 3.0, mais chaque page source fait autorité.",
        "store_name": "SCP Docs pour iPhone",
        "store_note": "Nécessite iOS 17 ou version ultérieure. L'interface prend en charge dix-sept langues : anglais, japonais, français, russe, coréen, espagnol, polonais, chinois, thaïlandais, allemand, italien, portugais, vietnamien, tchèque, chinois traditionnel, turc et indonésien.",
        "store_main": "Voir sur l'App Store",
    },
    "ru": {
        "title": "SCP Docs — читалка архива Фонда для iPhone",
        "description": "SCP Docs — нативная iOS-читалка архивов SCP Wiki: каталоги филиалов, поиск, Библиотека, сохранённые поиски, публикация карточек и Premium-инструменты.",
        "lede": "SCP Docs — <strong>нативная iOS-читалка статей SCP Wiki и филиалов</strong>. Она превращает публичные исходные страницы в нативное рабочее пространство архива: просматривайте каталоги филиалов, ищите по номеру или названию, сохраняйте важные файлы, организуйте их в Библиотеке и возвращайтесь к тем самым отчётам, которые читали.",
        "hero_alt": "Главный экран SCP Docs на русском с продолжением чтения, маршрутами архива и поисковыми фильтрами",
        "cta_main": "Открыть в App Store",
        "cta_sub": "iPhone · iOS 17+",
        "cta2_main": "Смотреть возможности",
        "cta2_sub": "Field guide",
        "badges": ["Читалка SCP Wiki", "Бесплатно + Premium", "16+", "Без аккаунта"],
        "stats": [
            ("17", "филиалов архива"),
            ("10+", "маршрутов каталога"),
            ("0", "аккаунтов нужно"),
            ("17+", "для iOS"),
        ],
        "screens_title": "Экраны, соответствующие сценарию",
        "screens": [
            ("home", "Главная с выбором филиала, продолжением чтения, маршрутами архива и быстрыми фильтрами", "Главная: филиал, маршруты архива и продолжение чтения"),
            ("catalog", "Каталог SCP со списком статей, сериями и блоками номеров", "Каталог: просматривайте статьи до того, как знаете номер"),
            ("library", "Библиотека с историей, статусом чтения, оценками, закладками и быстрыми действиями", "Библиотека: история, оценки, закладки и сохранённое состояние"),
            ("search", "Поиск по номеру, ключевым словам, тегам, филиалу, типу, классу объекта и расширенным фильтрам", "Поиск: номер, ключевое слово, тег и расширенные фильтры"),
        ],
        "workspace_title": "Читайте, ищите, организуйте, возвращайтесь",
        "workspace_p1": "Приложение построено вокруг Главной, Библиотеки, Поиска и Настроек. Главная служит входом в архив: продолжение чтения, пресеты поиска, случайное открытие и маршруты каталога для отчётов SCP, Tales, Canons, серий Canon, Групп Интереса, руководств и связанных коллекций.",
        "workspace_p2": "Библиотека превращает просмотр в личную полку. История, статус чтения, оценки, закладки, «прочитать позже», позиция прокрутки, заметки, папки и данные продолжения чтения остаются привязанными к открытым статьям, поэтому ваш путь по архиву виден на устройстве. Статьи автоматически открываются на последней позиции прокрутки, а материалы «прочитать позже» автоматически сохраняются для чтения офлайн.",
        "scope_title": "Официальные сайты со всего мира — один рабочий процесс",
        "scope_p": "SCP Docs поддерживает основной английский архив SCP Foundation, а также японский, французский, русский, корейский, испанский, польский, китайский, тайский, немецкий, итальянский, португальский, вьетнамский, чешский, традиционный китайский, турецкий и индонезийский филиалы. Смена филиала меняет Главную, поиск, списки, переходы к статьям и язык интерфейса. SCP International и переведённые архивы перечислены там, где есть данные.",
        "scope_items": [
            ("Списки архива", "Начинайте с каталогов филиала: статьи SCP, Tales, Canons, серии Canon, GoI, Joke SCP, SCP-EX, коллекции, недавние статьи и связанные маршруты."),
            ("Каталоги", "В каждом каталоге появился фильтр «Только непрочитанные», сортировка по номеру или официальному рейтингу и линза «С высоким рейтингом» с лучшими статьями каждого филиала."),
            ("Поиск", "Все инструменты поиска бесплатны: сочетайте типы документов и филиалы, фильтруйте по номеру, названию, тегам, классу объекта, тексту, заметкам, статусу чтения, официальному рейтингу, длине, личной оценке и состоянию сохранения. Сохранённые поиски и уведомления тоже бесплатны."),
            ("Библиотека", "Сохраняйте статьи как закладки или «прочитать позже», оценивайте, добавляйте заметки, группируйте избранное в папки и продолжайте с сохранённой позиции прокрутки."),
            ("Ридер", "Более чистая типографика, темы, инструменты прокрутки, улучшенная тёмная тема и более точное отображение специально свёрстанных страниц."),
        ],
        "premium_title": "Инструменты для глубокого чтения",
        "premium_cols": [
            [
                ("Статистика чтения", "Время чтения, покрытие каталога, часто читаемые классы объектов и теги, тренды оценок, заметки, очередь и журналы по дням, месяцам и годам."),
                ("Личные заметки", "Premium открывает редактирование личных заметок к статьям и их синхронизацию через ваш iCloud Drive, когда он доступен."),
                ("Папки закладок", "Организуйте сохранённые статьи в папки, которые могут синхронизироваться через ваш iCloud Drive вместе с заметками и сохранёнными поисками."),
            ],
            [
                ("Слушать и сохранять", "Синтез речи читает текст статьи вслух на языке самой статьи, а не языке приложения, а офлайн-снимки сохраняют подходящие статьи доступными без соединения."),
                ("Карточки для публикации", "Превратите статью или выбранный список в стилизованную карточку для X и других социальных приложений, с шаблонами и необязательным комментарием."),
                ("Реклама и лимиты", "Premium скрывает рекламу, расширяет лимиты сохранения и открывает редактирование заметок. Рекламный просмотр может дать временный Premium, когда доступен."),
            ],
        ],
        "req_title": "Требования",
        "req_items": [
            ("OS", "iOS 17 или новее."),
            ("Сеть", "нужна для обновления каталогов, онлайн-чтения, контента исходных сайтов, рекламы, проверок покупок и внешних ссылок."),
            ("Аккаунты", "для чтения в приложении не нужен аккаунт SCP Foundation или Wikidot."),
        ],
        "cta_title": "Открыть архив",
        "legal_p": "Исходные статьи, сведения об авторах, уведомления об авторских правах и условия лицензий регулируются исходными сайтами. Работы SCP обычно публикуются под Creative Commons BY-SA 3.0, но каждая исходная страница является основным источником.",
        "store_name": "SCP Docs для iPhone",
        "store_note": "Требуется iOS 17 или новее. Интерфейс поддерживает английский, японский, французский, русский, корейский, испанский, польский, китайский, тайский, немецкий, итальянский, португальский, вьетнамский, чешский, традиционный китайский, турецкий и индонезийский языки.",
        "store_main": "Открыть в App Store",
    },
    "ko": {
        "title": "SCP Docs — iPhone용 재단 아카이브 리더",
        "description": "SCP Docs는 SCP Wiki 아카이브를 위한 네이티브 iOS 리더입니다. 지부 디렉터리, 아카이브 탐색, 라이브러리 정리, 저장 검색, 공유, 프리미엄 읽기 도구를 제공합니다.",
        "lede": "SCP Docs는 SCP Wiki와 지부 사이트의 글을 위한 <strong>네이티브 iOS 리더</strong>입니다. 공개된 원본 페이지를 네이티브 아카이브 작업 공간으로 바꿔 줍니다: 지부 디렉터리 탐색, 번호·제목 검색, 중요한 문서 저장, 라이브러리 정리, 그리고 읽던 보고서로 정확히 복귀할 수 있습니다.",
        "hero_alt": "이어 읽기, 아카이브 경로, 검색 필터가 보이는 한국어 UI의 SCP Docs 홈 화면",
        "cta_main": "App Store에서 받기",
        "cta_sub": "iPhone · iOS 17+",
        "cta2_main": "기능 살펴보기",
        "cta2_sub": "Field guide",
        "badges": ["SCP Wiki 리더", "무료 + 프리미엄", "16+", "계정 불필요"],
        "stats": [
            ("17", "지원 지부"),
            ("10+", "아카이브 경로"),
            ("0", "필요한 계정"),
            ("17+", "지원 iOS"),
        ],
        "screens_title": "흐름에 맞춘 화면",
        "screens": [
            ("home", "지부 선택, 이어 읽기, 아카이브 경로, 빠른 필터가 보이는 홈 화면", "홈: 지부, 아카이브 경로, 이어 읽기"),
            ("catalog", "시리즈와 번호 블록으로 글을 찾는 SCP 카탈로그 화면", "카탈로그: 번호를 몰라도 목록에서 탐색"),
            ("library", "읽기 상태, 평점, 북마크, 저장 상태를 보여 주는 라이브러리 화면", "라이브러리: 기록, 평점, 북마크, 저장 상태"),
            ("search", "번호, 키워드, 태그, 지부, 종류, Object Class, 고급 필터가 보이는 검색 화면", "검색: 번호, 키워드, 태그, 고급 필터"),
        ],
        "workspace_title": "읽고, 찾고, 정리하고, 다시 돌아오기",
        "workspace_p1": "앱은 홈, 라이브러리, 검색, 설정을 중심으로 구성됩니다. 홈은 아카이브 진입점 역할을 하며 이어 읽기, 빠른 검색 프리셋, 랜덤 발견, 그리고 SCP 보고서, Tales, Canons, Canon 시리즈, GoI, 가이드, 관련 컬렉션으로 이어지는 디렉터리 경로를 제공합니다.",
        "workspace_p2": "라이브러리는 탐색을 개인 서가로 바꿉니다. 기록, 읽음 상태, 평점, 북마크, 나중에 읽기, 스크롤 위치, 메모, 폴더, 이어 읽기 데이터가 열어 본 글에 연결되어 남아, 아카이브를 지나온 경로가 기기 안에서 보입니다. 글은 마지막 스크롤 위치에서 자동으로 다시 열리고, '나중에 읽기'에 담은 글은 자동으로 오프라인 저장됩니다.",
        "scope_title": "전 세계 공식 사이트, 하나의 아카이브 흐름",
        "scope_p": "SCP Docs는 영어 본가 SCP Foundation 아카이브와 일본어, 프랑스어, 러시아어, 한국어, 스페인어, 폴란드어, 중국어, 태국어, 독일어, 이탈리아어, 포르투갈어, 베트남어, 체코어, 번체 중국어, 터키어, 인도네시아어 지부를 지원합니다. 지부를 바꾸면 홈, 검색, 앱 내 목록, 글 링크 대상, 앱 UI 언어가 함께 바뀝니다. 데이터가 있는 범위에서 SCP International과 번역 아카이브 진입점도 정리됩니다.",
        "scope_items": [
            ("아카이브 목록", "SCP 글, Tales, Canons, Canon 시리즈, GoI, Joke SCP, SCP-EX, 컬렉션, 최근 글, 관련 경로의 지부별 디렉터리에서 시작합니다."),
            ("카탈로그", "모든 카탈로그에 '읽지 않음만' 필터, 번호순·공식 평가순 정렬, 각 지부의 평가 상위 기사를 모은 '높은 평가 기사' 렌즈를 추가했습니다."),
            ("검색", "모든 검색 기능은 무료입니다. 문서 종류와 지부를 조합하고 번호, 제목, 태그, Object Class, 본문, 메모, 읽기 상태, 공식 점수, 길이, 개인 평점, 저장 상태로 필터링할 수 있습니다. 검색 조건 저장과 새 결과 알림도 무료입니다."),
            ("라이브러리", "글을 북마크나 나중에 읽기로 저장하고, 평가하고, 메모를 남기고, 즐겨찾기를 폴더로 묶고, 저장된 스크롤 위치에서 이어 읽습니다."),
            ("리더", "더 깔끔한 타이포그래피, 테마, 스크롤 도구, 개선된 다크 모드, 특수 형식 페이지의 더 충실한 렌더링."),
        ],
        "premium_title": "더 깊이 읽기 위한 도구",
        "premium_cols": [
            [
                ("읽기 통계", "읽기 시간, 카탈로그 커버리지, 자주 읽는 Object Class와 태그, 평점 추세, 메모 인사이트, 읽기 대기 상태, 일·월·년 기록을 보여 줍니다."),
                ("개인 메모", "프리미엄은 글에 개인 메모를 편집하고, 가능한 경우 자신의 iCloud Drive로 동기화할 수 있게 합니다."),
                ("북마크 폴더", "저장한 글을 폴더로 정리하고 메모, 저장 검색과 함께 사용자의 iCloud Drive를 통해 동기화할 수 있습니다."),
            ],
            [
                ("듣고 저장하기", "텍스트 음성 변환은 앱 언어가 아닌 글 자체의 언어로 본문을 읽어 주고, 오프라인 스냅샷은 저장 가능한 글을 연결 없이도 볼 수 있게 유지합니다."),
                ("카드로 공유", "글 하나 또는 선택한 목록을 X 등 소셜 앱에 공유하기 좋은 스타일 카드로 만듭니다. 템플릿과 선택 코멘트를 지원합니다."),
                ("광고와 한도", "프리미엄은 광고 숨김, 저장 한도 확장, 메모 편집을 제공합니다. 제공되는 경우 리워드 광고로 임시 프리미엄을 받을 수 있습니다."),
            ],
        ],
        "req_title": "요구 사항",
        "req_items": [
            ("OS", "iOS 17 이상."),
            ("네트워크", "카탈로그 새로고침, 온라인 글 보기, 원본 사이트 콘텐츠, 광고, 구매 확인, 외부 링크에 필요합니다."),
            ("계정", "앱에서 읽기만 할 경우 SCP Foundation이나 Wikidot 계정은 필요하지 않습니다."),
        ],
        "cta_title": "아카이브 열기",
        "legal_p": "원본 글, 저자 표시, 저작권 고지, 라이선스 조건은 각 원본 사이트가 기준입니다. SCP 관련 작품은 일반적으로 Creative Commons BY-SA 3.0으로 공개되지만, 개별 원본 페이지가 우선합니다.",
        "store_name": "iPhone용 SCP Docs",
        "store_note": "iOS 17 이상 지원. 앱 UI는 영어, 일본어, 프랑스어, 러시아어, 한국어, 스페인어, 폴란드어, 중국어, 태국어, 독일어, 이탈리아어, 포르투갈어, 베트남어, 체코어, 번체 중국어, 터키어, 인도네시아어를 지원합니다.",
        "store_main": "App Store에서 보기",
    },
    "es": {
        "title": "SCP Docs — Lector del Archivo de la Fundación para iPhone",
        "description": "SCP Docs es un lector iOS nativo para los archivos de SCP Wiki, con directorios por rama, navegación guiada, Biblioteca, búsquedas guardadas, tarjetas para compartir y herramientas Premium.",
        "lede": "SCP Docs es un <strong>lector iOS para los artículos de SCP Wiki y sus ramas</strong>. Convierte las páginas públicas de origen en un espacio de lectura nativo: recorre los directorios de cada rama, busca por número o título, guarda los expedientes importantes, organízalos en tu Biblioteca y vuelve exactamente a los informes que estabas leyendo.",
        "hero_alt": "Pantalla de inicio de SCP Docs con continuar leyendo, rutas de archivo y filtros de búsqueda",
        "cta_main": "Descargar en el App Store",
        "cta_sub": "iPhone · iOS 17+",
        "cta2_main": "Explorar las funciones",
        "cta2_sub": "Field guide",
        "badges": ["Lector de SCP Wiki", "Gratis + Premium", "16+", "Sin cuenta"],
        "stats": [
            ("17", "ramas del archivo"),
            ("10+", "rutas de directorio"),
            ("0", "cuentas necesarias"),
            ("17+", "hecha para iOS"),
        ],
        "screens_title": "Pantallas alineadas con el flujo de lectura",
        "screens": [
            ("home", "Pantalla de inicio con selección de rama, continuar leyendo, rutas de archivo y filtros rápidos", "Inicio: rama, rutas de archivo y continuar leyendo"),
            ("catalog", "Catálogo SCP con filas de artículos, filtros por serie y por bloque", "Catálogo: explora artículos antes de saber el número"),
            ("library", "Biblioteca con historial, estado de lectura, valoraciones, marcadores y acciones rápidas", "Biblioteca: historial, valoraciones, marcadores y estado guardado"),
            ("search", "Búsqueda por número, palabra clave, etiqueta, rama, tipo, Clase de Objeto y filtros avanzados", "Búsqueda: número, palabra clave, etiqueta y filtros avanzados"),
        ],
        "workspace_title": "Explora el archivo y conserva tu lugar",
        "workspace_p1": "La app se organiza en Inicio, Biblioteca, Búsqueda y Ajustes. Inicio funciona como puerta de entrada al archivo: continuar leyendo, preajustes de búsqueda, descubrimiento aleatorio y rutas de directorio hacia informes SCP, Tales, Canons, series Canon, Grupos de Interés, guías y colecciones relacionadas.",
        "workspace_p2": "La Biblioteca convierte la navegación en una estantería personal. Historial, estado de lectura, valoraciones, marcadores, leer más tarde, posición de desplazamiento, notas, carpetas y datos de reanudación quedan ligados a los artículos que abres, de modo que tu recorrido por el archivo sigue visible en el dispositivo. Los artículos se reabren automáticamente en tu última posición de desplazamiento, y los artículos de «Leer más tarde» se guardan automáticamente para leer sin conexión.",
        "scope_title": "Sitios oficiales de todo el mundo, un mismo flujo de archivo",
        "scope_p": "SCP Docs es compatible con el archivo principal en inglés de la SCP Foundation y con las ramas japonesa, francesa, rusa, coreana, española, polaca, china, tailandesa, alemana, italiana, portuguesa, vietnamita, checa, china tradicional, turca e indonesia. Al cambiar de rama cambian el Inicio, la búsqueda, las listas integradas, los destinos de los artículos y el idioma de la interfaz. SCP International y los archivos traducidos se listan donde existen datos.",
        "scope_items": [
            ("Listas de archivo", "Empieza por los directorios de cada rama: artículos SCP, Tales, Canons, series Canon, GoI, Joke SCP, SCP-EX, colecciones, artículos recientes y rutas relacionadas."),
            ("Catálogos", "Cada catálogo suma un filtro «Solo no leídos», orden por número o puntuación oficial, y una lente «Mejor valorados» que reúne los artículos mejor puntuados de cada rama."),
            ("Búsqueda", "Todas las herramientas de búsqueda son gratuitas: combina tipos de documento y ramas, y filtra por número, título, etiquetas, Clase de Objeto, texto, notas, estado de lectura, puntuación oficial, longitud, valoración personal y estado guardado. Las búsquedas guardadas y los avisos también son gratis."),
            ("Biblioteca", "Guarda artículos como marcadores o para leer más tarde, valóralos, añade notas, agrupa favoritos en carpetas y reanuda desde la posición de desplazamiento guardada."),
            ("Lector", "Tipografía más limpia, temas, herramientas de desplazamiento, mejor modo oscuro y un renderizado más fiel de las páginas con formato especial."),
        ],
        "premium_title": "Herramientas para leer más a fondo",
        "premium_cols": [
            [
                ("Estadísticas de lectura", "Tiempo de lectura, cobertura del catálogo, Clases de Objeto y etiquetas más leídas, tendencias de valoración, notas, pila de pendientes y registros por día, mes y año."),
                ("Notas personales", "Premium permite editar notas privadas en los artículos y sincronizarlas mediante tu propio iCloud Drive cuando está disponible."),
                ("Carpetas de marcadores", "Organiza los artículos guardados en carpetas que pueden sincronizarse a través de tu propio iCloud Drive, junto con notas y búsquedas guardadas."),
            ],
            [
                ("Escuchar y guardar", "La lectura en voz alta reproduce el texto del artículo en el idioma del propio artículo, no el de la app, y las instantáneas sin conexión mantienen disponibles los artículos guardados aptos."),
                ("Compartir como tarjetas", "Convierte un artículo o una lista elegida en una tarjeta con estilo para X y otras apps sociales, con plantillas y comentario opcional."),
                ("Anuncios y límites", "Premium oculta los anuncios, amplía los límites de guardado y desbloquea la edición de notas. Un anuncio con recompensa puede otorgar acceso Premium temporal cuando esté disponible."),
            ],
        ],
        "req_title": "Requisitos del sistema",
        "req_items": [
            ("OS", "iOS 17 o posterior."),
            ("Red", "necesaria para actualizar catálogos, leer en línea, cargar contenido de los sitios de origen, anuncios, verificaciones de compra y enlaces externos."),
            ("Cuentas", "no se necesita cuenta de SCP Foundation ni de Wikidot para leer en la app."),
        ],
        "cta_title": "Abrir el archivo",
        "legal_p": "Los artículos de origen, los créditos de autor, los avisos de copyright y las condiciones de licencia siguen rigiéndose por los sitios de origen. Las obras SCP suelen publicarse bajo Creative Commons BY-SA 3.0, pero cada página de origen es la referencia autorizada.",
        "store_name": "SCP Docs para iPhone",
        "store_note": "Requiere iOS 17 o posterior. La interfaz está disponible en inglés, japonés, francés, ruso, coreano, español, polaco, chino, tailandés, alemán, italiano, portugués, vietnamita, checo, chino tradicional, turco e indonesio.",
        "store_main": "Ver en el App Store",
    },
    "pl": {
        "title": "SCP Docs — czytnik archiwów Fundacji na iPhone'a",
        "description": "SCP Docs to natywny czytnik SCP Wiki na iOS z katalogami oddziałów, wyszukiwaniem, Biblioteką, zapisanymi wyszukiwaniami, udostępnianiem i narzędziami Premium.",
        "lede": "SCP Docs to <strong>natywny czytnik na iOS</strong> do artykułów SCP Wiki i stron oddziałów. Zmienia publiczne strony źródłowe w natywne miejsce pracy z archiwum: przeglądaj katalogi oddziałów, wyszukuj po numerze lub tytule, zapisuj ważne akta, porządkuj je w Bibliotece i wracaj dokładnie tam, gdzie przerwano czytanie.",
        "hero_alt": "Ekran główny SCP Docs z kontynuacją czytania, trasami archiwum i filtrami wyszukiwania",
        "cta_main": "Pobierz w App Store",
        "cta_sub": "iPhone · iOS 17+",
        "cta2_main": "Poznaj funkcje",
        "cta2_sub": "Przewodnik",
        "badges": ["Czytnik SCP Wiki", "Bezpłatna + Premium", "Od 16 lat", "Bez konta"],
        "stats": [
            ("17", "oddziałów archiwum"),
            ("10+", "tras katalogów"),
            ("0", "wymaganych kont"),
            ("17+", "wersja iOS"),
        ],
        "screens_title": "Ekrany dopasowane do sposobu czytania",
        "screens": [
            ("home", "Ekran główny z wyborem oddziału, kontynuacją czytania, trasami archiwum i szybkimi filtrami", "Start: oddział, trasy archiwum i kontynuacja czytania"),
            ("catalog", "Katalog SCP z listą artykułów oraz filtrami serii i bloków numerów", "Katalog: przeglądaj artykuły, zanim poznasz numer"),
            ("library", "Biblioteka z historią, stanem czytania, ocenami, zakładkami i szybkimi akcjami", "Biblioteka: historia, oceny, zakładki i zapisany stan"),
            ("search", "Wyszukiwanie po numerze, słowie kluczowym, tagu, oddziale, typie, Klasie Obiektu i filtrach zaawansowanych", "Wyszukiwanie: numer, słowo kluczowe, tag i filtry zaawansowane"),
        ],
        "workspace_title": "Przeglądaj archiwum i zachowuj swoje miejsce",
        "workspace_p1": "Aplikacja opiera się na ekranach Start, Biblioteka, Wyszukiwanie i Ustawienia. Start jest wejściem do archiwum: pozwala kontynuować czytanie, korzystać z szybkich wyszukiwań, losowo odkrywać treści i otwierać katalogi raportów SCP, Opowieści, Kanonów, serii kanonów, Grup Interesów, poradników i powiązanych zbiorów.",
        "workspace_p2": "Biblioteka zmienia przeglądanie w osobistą półkę. Historia, stan przeczytania, oceny, zakładki, lista do przeczytania, pozycja przewijania, notatki, foldery i dane kontynuacji pozostają powiązane z otwieranymi artykułami. Artykuły otwierają się automatycznie w ostatnim miejscu, a pozycje z listy „Do przeczytania” są automatycznie zapisywane do czytania offline.",
        "scope_title": "Oficjalne strony z całego świata, jeden sposób pracy z archiwum",
        "scope_p": "SCP Docs obsługuje główne angielskie archiwum SCP Foundation oraz oddziały japoński, francuski, rosyjski, koreański, hiszpański, polski, chiński, tajski, niemiecki, włoski, portugalski, wietnamski, czeski, tradycyjnego języka chińskiego, turecki i indonezyjski. Zmiana oddziału przełącza ekran Start, wyszukiwanie, listy, docelowe strony artykułów i język interfejsu. SCP International i archiwa tłumaczeń są dostępne tam, gdzie istnieją dane.",
        "scope_items": [
            ("Listy archiwum", "Zacznij od katalogów właściwych dla oddziału: artykułów SCP, Opowieści, Kanonów, serii kanonów, GoI, Joke SCP, SCP-EX, kolekcji, nowych artykułów i powiązanych tras."),
            ("Katalogi", "Każdy katalog ma filtr „Tylko nieprzeczytane”, sortowanie po numerze lub oficjalnej ocenie oraz widok „Najwyżej oceniane” z najlepszymi artykułami danego oddziału."),
            ("Wyszukiwanie", "Wszystkie narzędzia wyszukiwania są bezpłatne: łącz typy dokumentów i oddziały, a następnie filtruj po numerze, tytule, tagach, Klasie Obiektu, tekście, notatkach, stanie czytania, oficjalnej ocenie, długości, własnej ocenie i stanie zapisu. Zapisane wyszukiwania i alerty też są bezpłatne."),
            ("Biblioteka", "Zapisuj artykuły jako zakładki lub pozycje do przeczytania, oceniaj je, dodawaj notatki, grupuj ulubione w folderach i wracaj do zapisanej pozycji przewijania."),
            ("Reader", "Czytelniejsza typografia, motywy, narzędzia przewijania, lepszy tryb ciemny i wierniejsze wyświetlanie specjalnie formatowanych stron źródłowych."),
        ],
        "premium_title": "Narzędzia do głębszego czytania",
        "premium_cols": [
            [
                ("Statystyki czytania", "Czas czytania, pokrycie katalogu, najczęstsze Klasy Obiektu i tagi, trendy ocen, notatki, zaległości oraz dzienniki dzienne, miesięczne i roczne."),
                ("Prywatne notatki", "Premium odblokowuje edycję prywatnych notatek do artykułów oraz ich synchronizację przez własny iCloud Drive, gdy jest dostępny."),
                ("Foldery zakładek", "Porządkuj zapisane artykuły w folderach synchronizowanych przez własny iCloud Drive wraz z notatkami i zapisanymi wyszukiwaniami."),
            ],
            [
                ("Słuchanie i zapis", "Synteza mowy czyta tekst w języku artykułu, a nie interfejsu aplikacji, a kopie offline przechowują wybrane zapisane artykuły bez połączenia."),
                ("Udostępnianie jako karty", "Zamieniaj artykuł lub wybraną listę w stylizowaną kartę do X i innych aplikacji społecznościowych, z szablonami i opcjonalnym komentarzem."),
                ("Reklamy i limity", "Premium ukrywa reklamy, zwiększa limity zapisu i odblokowuje edycję notatek. Reklama z nagrodą może czasowo odblokować Premium, gdy ta opcja jest dostępna."),
            ],
        ],
        "req_title": "Wymagania systemowe",
        "req_items": [
            ("OS", "iOS 17 lub nowszy."),
            ("Sieć", "wymagana do odświeżania katalogów, czytania online, pobierania treści źródłowych, reklam, weryfikacji zakupów i otwierania odnośników."),
            ("Konta", "do czytania w aplikacji nie jest wymagane konto SCP Foundation ani Wikidot."),
        ],
        "cta_title": "Otwórz archiwum",
        "legal_p": "Artykuły źródłowe, autorstwo, informacje o prawach autorskich i warunki licencji podlegają stronom źródłowym. Utwory SCP są zwykle publikowane na licencji Creative Commons BY-SA 3.0, ale rozstrzygająca jest każda strona źródłowa.",
        "store_name": "SCP Docs na iPhone'a",
        "store_note": "Wymaga iOS 17 lub nowszego. Interfejs obsługuje angielski, japoński, francuski, rosyjski, koreański, hiszpański, polski, chiński, tajski, niemiecki, włoski, portugalski, wietnamski, czeski, tradycyjny chiński, turecki i indonezyjski.",
        "store_main": "Pobierz w App Store",
    },
}


BRANCH_COUNT = "17"

HERO_HEADINGS = {
    "en": "The archive,<br />made <span class=\"accent\">readable.</span>",
    "ja": "SCP記事を、<br /><span class=\"accent\">探しやすく、読みやすく。</span>",
    "fr": "Les archives,<br /><span class=\"accent\">enfin lisibles.</span>",
    "ru": "Архив,<br /><span class=\"accent\">который удобно читать.</span>",
    "ko": "아카이브를,<br /><span class=\"accent\">읽는 사람의 손에.</span>",
    "es": "El archivo,<br /><span class=\"accent\">hecho para leer.</span>",
    "pl": "Archiwum,<br /><span class=\"accent\">które da się czytać.</span>",
    "cs": "Archiv,<br /><span class=\"accent\">který se dobře čte.</span>",
    "de": "Das Archiv,<br /><span class=\"accent\">lesbar gemacht.</span>",
    "it": "L'archivio,<br /><span class=\"accent\">pensato per leggere.</span>",
    "pt-BR": "O arquivo,<br /><span class=\"accent\">feito para ler.</span>",
    "th": "คลังข้อมูล<br /><span class=\"accent\">ที่สร้างมาเพื่อการอ่าน</span>",
    "vi": "Kho lưu trữ,<br /><span class=\"accent\">được tạo để đọc.</span>",
    "zh-Hans": "让档案，<br /><span class=\"accent\">真正适合阅读。</span>",
    "zh-Hant": "讓檔案，<br /><span class=\"accent\">真正適合閱讀。</span>",
    "tr": "Arşiv,<br /><span class=\"accent\">okumak için tasarlandı.</span>",
    "id": "Arsip,<br /><span class=\"accent\">dibuat untuk dibaca.</span>",
}

FEATURE_SPOTLIGHT_COPY = {
    "en": {
        "label": "Current field kit",
        "title": "Find the file. Mark the passage. Build your own archive.",
        "search_title": "Powerful search, free for everyone",
        "search_body": "Every search tool is free. Start from one persistent number-or-keyword field, keep results visible while condition chips change, and combine branch, document type, tag, Object Class, text, memo, reading state, score, length, rating, and saved-state filters. Saved searches and new-match alerts are free too.",
        "organize_title": "Folders that work like files, not a flat bookmark list",
        "organize_body": "Premium folders support nesting, moving, multi-select actions, manual ordering, drag and drop, inline renaming, and list or grid views. Folder structure can sync through your own iCloud Drive.",
        "highlight_title": "Three-color highlights, ready to revisit",
        "highlight_body": "Select a passage in the reader, save it in yellow, blue, or pink, and return to it from the Library. Standard, quick, and manual interaction modes adapt the tool to careful reading, fast capture, or deliberate markup; highlights can sync through iCloud.",
        "search_caption": "Search keeps the query and active conditions in one place",
        "library_caption": "Library gathers folders, highlights, memos, ratings, history, and saved state",
    },
    "ja": {
        "label": "最新の読書ツール",
        "title": "検索して読む。気になった記事を整理する。",
        "search_title": "すべて無料の高機能検索",
        "search_body": "検索機能はすべて無料です。入口は「番号・キーワード」の1つだけ。結果を残したまま、支部、対象文書、タグ、Object Class、本文、メモ、読書状態、公式評価、長さ、好み度、保存状態を組み合わせられます。保存検索と新着通知も無料です。",
        "organize_title": "ブックマーク一覧ではなく、ファイルのように使えるフォルダ",
        "organize_body": "プレミアムのフォルダは、ネスト、フォルダ間移動、複数選択、手動並べ替え、ドラッグ＆ドロップ、インライン名称変更、リスト／グリッド切替に対応。構成は自分の iCloud Drive 経由で同期できます。",
        "highlight_title": "3色のハイライトを、あとから見返す",
        "highlight_body": "リーダーで気になった本文を選び、黄色・青・ピンクで保存。ライブラリのハイライト一覧から元の箇所へ戻れます。標準・クイック・手動の3モードで、精読、素早い記録、意図した範囲だけの保存を使い分けられ、iCloud同期にも対応します。",
        "search_caption": "検索語と適用中の条件を、ひとつの画面で見失わない",
        "library_caption": "フォルダ、ハイライト、メモ、評価、履歴、保存状態をひとつの書庫へ",
    },
    "fr": {
        "label": "Outils de lecture actuels",
        "title": "Trouver le dossier. Marquer le passage. Construire ses archives.",
        "search_title": "Une recherche puissante, gratuite pour tous",
        "search_body": "Tous les outils de recherche sont gratuits. Un seul champ accueille numéro ou mot-clé ; les résultats restent visibles pendant que vous combinez branche, type de document, tags, classe d'objet, texte, mémos, état de lecture, score, longueur, note et état sauvegardé. Recherches enregistrées et alertes sont gratuites aussi.",
        "organize_title": "Des dossiers qui fonctionnent comme de vrais fichiers",
        "organize_body": "Les dossiers Premium prennent en charge l'imbrication, le déplacement, la sélection multiple, l'ordre manuel, le glisser-déposer, le renommage direct et les vues liste ou grille. Leur structure peut se synchroniser via votre iCloud Drive.",
        "highlight_title": "Trois couleurs de surlignage à retrouver ensuite",
        "highlight_body": "Sélectionnez un passage, enregistrez-le en jaune, bleu ou rose, puis retrouvez-le dans la Bibliothèque. Les modes standard, rapide et manuel s'adaptent à la lecture attentive ou à la capture immédiate, avec synchronisation iCloud.",
        "search_caption": "La requête et les critères actifs restent réunis",
        "library_caption": "Dossiers, surlignages, mémos, notes, historique et état sauvegardé",
    },
    "ru": {
        "label": "Актуальные инструменты",
        "title": "Найдите файл. Отметьте фрагмент. Соберите свой архив.",
        "search_title": "Мощный поиск, бесплатный для всех",
        "search_body": "Все инструменты поиска бесплатны. Единое поле принимает номер или ключевые слова, а результаты остаются на экране, пока вы сочетаете филиал, тип документа, теги, класс объекта, текст, заметки, статус чтения, рейтинг, длину, личную оценку и состояние сохранения. Сохранённые поиски и уведомления тоже бесплатны.",
        "organize_title": "Папки как файлы, а не плоский список закладок",
        "organize_body": "Premium-папки поддерживают вложенность, перемещение, множественный выбор, ручной порядок, перетаскивание, переименование и виды списком или сеткой. Структура может синхронизироваться через ваш iCloud Drive.",
        "highlight_title": "Трёхцветные выделения, к которым можно вернуться",
        "highlight_body": "Выделите фрагмент жёлтым, синим или розовым и откройте его позже из Библиотеки. Стандартный, быстрый и ручной режимы подходят для внимательного чтения и быстрой фиксации; выделения синхронизируются через iCloud.",
        "search_caption": "Запрос и активные условия остаются в одном месте",
        "library_caption": "Папки, выделения, заметки, оценки, история и сохранённое состояние",
    },
    "ko": {
        "label": "최신 읽기 도구",
        "title": "문서를 찾고, 구절을 표시하고, 나만의 아카이브를 만드세요.",
        "search_title": "모두에게 무료인 강력한 검색",
        "search_body": "모든 검색 기능은 무료입니다. 하나의 번호·키워드 입력란에서 시작해 결과를 유지한 채 지부, 문서 종류, 태그, Object Class, 본문, 메모, 읽기 상태, 공식 점수, 길이, 개인 평점, 저장 상태를 조합할 수 있습니다. 저장 검색과 새 결과 알림도 무료입니다.",
        "organize_title": "평면 북마크가 아닌 파일처럼 쓰는 폴더",
        "organize_body": "프리미엄 폴더는 중첩, 이동, 다중 선택, 수동 정렬, 드래그 앤 드롭, 인라인 이름 변경, 목록·그리드 보기를 지원합니다. 폴더 구조는 사용자의 iCloud Drive를 통해 동기화할 수 있습니다.",
        "highlight_title": "세 가지 색으로 표시하고 다시 찾아보기",
        "highlight_body": "리더에서 구절을 선택해 노랑, 파랑, 분홍으로 저장하고 라이브러리에서 원문으로 돌아갈 수 있습니다. 표준·빠른·수동 모드는 정독과 빠른 기록에 맞게 동작하며 iCloud 동기화를 지원합니다.",
        "search_caption": "검색어와 적용 조건을 한 화면에 유지",
        "library_caption": "폴더, 하이라이트, 메모, 평점, 기록, 저장 상태를 한곳에",
    },
    "es": {
        "label": "Herramientas actuales",
        "title": "Encuentra el expediente. Marca el pasaje. Construye tu archivo.",
        "search_title": "Búsqueda potente, gratis para todos",
        "search_body": "Todas las funciones de búsqueda son gratuitas. Empieza en un campo de número o palabra clave y mantén los resultados visibles mientras combinas rama, tipo de documento, etiquetas, Clase de Objeto, texto, notas, estado de lectura, puntuación, longitud, valoración y estado guardado. Las búsquedas guardadas y los avisos también son gratis.",
        "organize_title": "Carpetas que funcionan como archivos reales",
        "organize_body": "Las carpetas Premium admiten anidación, traslado, selección múltiple, orden manual, arrastrar y soltar, cambio de nombre y vistas de lista o cuadrícula. La estructura puede sincronizarse mediante tu iCloud Drive.",
        "highlight_title": "Resaltados en tres colores para volver después",
        "highlight_body": "Selecciona un pasaje, guárdalo en amarillo, azul o rosa y recupéralo desde la Biblioteca. Los modos estándar, rápido y manual se adaptan a la lectura atenta o a la captura inmediata, con sincronización iCloud.",
        "search_caption": "Consulta y condiciones activas permanecen juntas",
        "library_caption": "Carpetas, resaltados, notas, valoraciones, historial y estado guardado",
    },
    "pl": {
        "label": "Aktualne narzędzia",
        "title": "Znajdź akta. Zaznacz fragment. Zbuduj własne archiwum.",
        "search_title": "Potężne wyszukiwanie bezpłatne dla wszystkich",
        "search_body": "Wszystkie funkcje wyszukiwania są bezpłatne. Zacznij od jednego pola numeru lub słowa kluczowego i zachowaj wyniki podczas łączenia oddziału, typu dokumentu, tagów, Klasy Obiektu, tekstu, notatek, stanu czytania, oceny, długości i stanu zapisu. Zapisane wyszukiwania i alerty też są bezpłatne.",
        "organize_title": "Foldery działające jak pliki, nie płaska lista zakładek",
        "organize_body": "Foldery Premium obsługują zagnieżdżanie, przenoszenie, wielokrotny wybór, ręczną kolejność, przeciąganie, zmianę nazwy oraz widok listy lub siatki. Struktura może synchronizować się przez własny iCloud Drive.",
        "highlight_title": "Trzy kolory zaznaczeń do późniejszego powrotu",
        "highlight_body": "Zaznacz fragment na żółto, niebiesko lub różowo i wróć do niego z Biblioteki. Tryby standardowy, szybki i ręczny wspierają uważne czytanie i szybkie notowanie, a zaznaczenia mogą synchronizować się przez iCloud.",
        "search_caption": "Zapytanie i aktywne warunki pozostają razem",
        "library_caption": "Foldery, zaznaczenia, notatki, oceny, historia i zapisany stan",
    },
}

# Added-locale landing pages use the same verified screenshots and concise,
# localized descriptions. English is intentionally used as the fallback when a
# localized screenshot does not exist yet.
for _code in ADDED_PAGE_LANGS:
    if _code not in FEATURE_SPOTLIGHT_COPY:
        _copy = ADDED_INDEX_TEXT[_code]
        FEATURE_SPOTLIGHT_COPY[_code] = {
            "label": "SCP Docs / Current",
            "title": _copy["library_title"],
            "search_title": _copy["archive_title"],
            "search_body": _copy["archive_copy"],
            "organize_title": _copy["library_title"],
            "organize_body": _copy["library_copy"],
            "highlight_title": "Highlights / Premium",
            "highlight_body": _copy["premium_copy"],
            "search_caption": _copy["hero_alt"],
            "library_caption": _copy["library_title"],
        }


def capability_showcase(lang: str) -> str:
    s = FEATURE_SPOTLIGHT_COPY[lang]
    search_image = "assets/images/search-current-ja.png" if lang == "ja" else screenshot_path(lang, "search")
    library_image = "assets/images/library-sections-ja.png" if lang == "ja" else screenshot_path(lang, "library")
    return f"""      <section class="capability-showcase" aria-labelledby="capability-title">
        <div class="section-heading-row">
          <div>
            <p class="section-label">{s['label']}</p>
            <h2 id="capability-title" class="section-title-lg">{s['title']}</h2>
          </div>
          <span class="archive-stamp" aria-hidden="true">CURRENT<br />FIELD KIT</span>
        </div>
        <article class="capability-story capability-story-search">
          <div class="capability-copy">
            <span class="capability-number">01 / SEARCH</span>
            <h3>{s['search_title']}</h3>
            <p>{s['search_body']}</p>
          </div>
          <figure class="capability-screen">
            <a class="capability-image-link" href="{search_image}" target="_blank" rel="noopener">
              <img src="{search_image}" alt="{s['search_caption']}" loading="lazy" />
            </a>
            <figcaption>{s['search_caption']}</figcaption>
          </figure>
        </article>
        <article class="capability-story capability-story-library">
          <figure class="capability-screen">
            <a class="capability-image-link" href="{library_image}" target="_blank" rel="noopener">
              <img src="{library_image}" alt="{s['library_caption']}" loading="lazy" />
            </a>
            <figcaption>{s['library_caption']}</figcaption>
          </figure>
          <div class="capability-copy capability-copy-stack">
            <div>
              <span class="capability-number">02 / FOLDERS</span>
              <h3>{s['organize_title']}</h3>
              <p>{s['organize_body']}</p>
            </div>
            <div class="highlight-note">
              <span class="capability-number">03 / HIGHLIGHTS</span>
              <h3>{s['highlight_title']}</h3>
              <p>{s['highlight_body']}</p>
              <div class="highlight-swatches" aria-hidden="true"><i></i><i></i><i></i></div>
            </div>
          </div>
        </article>
      </section>"""


def build_japanese_index() -> dict[str, str]:
    from links_page import build_release_notice

    s = INDEX_STRINGS["ja"]
    release_notice = build_release_notice("ja")
    body = f"""
    <main class="main-pad home-ja">
{release_notice}
      <section class="hero home-search-hero" aria-labelledby="hero-title">
        <p class="hero-kicker"><span class="blink">●</span> THIS SITE / SCP ARTICLE SEARCH</p>
        <h1 id="hero-title" class="hero-title">読みたい<br /><span class="accent">SCP記事を探す。</span></h1>
        <p class="hero-lede">SCP-JP・翻訳SCP・Tale・Canon・GoIを番号やタグで横断検索。気になる記事はそのまま iPhone / iPad アプリでも読めます。</p>
        <form class="hero-catalog-search" action="discover-ja.html" method="get" role="search">
          <label for="home-catalog-query">SCP記事を検索</label>
          <div class="hero-catalog-search-row">
            <input id="home-catalog-query" name="q" type="search" placeholder="番号・キーワード（例：173）" autocomplete="off" />
            <button type="submit">検索</button>
          </div>
          <div class="hero-search-links" aria-label="すぐに探す">
            <a href="discover-ja.html?mode=popular">高評価</a><a href="discover-ja.html?mode=short">短く読める</a>
            <a href="discover-ja.html?kind=Tale">Tales</a><a href="discover-ja.html?kind=Canon">Canon</a>
            <a href="discover-ja.html?kind=GoI">GoI</a>
          </div>
        </form>
        <div class="home-search-actions">
          <a class="home-route-entry" href="discover-ja.html"><span><strong>条件を指定して詳しく探す</strong><small>タグ・クラス・文字数・評価で絞り込む</small></span><b>→</b></a>
          <a class="home-route-entry" href="reading-ja.html"><span><strong>テーマで読む</strong><small>ホラー、短編、SFなど気分から選ぶ</small></span><b>→</b></a>
          <a class="home-route-entry-sub" href="recommend-ja.html"><span><strong>好みからSCPを選ぶ</strong><small>好きな作品や怖さ・読後感・雰囲気から5本を提案</small></span><b>→</b></a>
          <a class="home-route-entry-sub" href="links-ja.html"><span><strong>SCP解説・リンク集</strong><small>2,300件超の解説ページ・動画へ直行</small></span><b>→</b></a>
        </div>
      </section>

      <section class="home-app-section" aria-labelledby="home-app-title">
        <div class="home-app-grid">
          <div class="home-app-copy">
            <p class="section-label">SCP Docs app</p>
            <h2 id="home-app-title" class="section-title-lg">見つけた記事を、<br />快適に読み、整理する。</h2>
            <p class="lede">SCP Docsは、SCP記事を探して読むためのiPhone・iPad向けアプリです。読みかけの記事へ戻り、気になった記事をライブラリで整理できます。</p>
            <ul class="home-app-points">
              <li>検索機能はすべて無料です</li>
              <li>お気に入り・後で読むは無料で各20件、プレミアムで各200件まで保存</li>
              <li>プレミアムでフォルダ、3色ハイライト、オフライン保存に対応</li>
            </ul>
            <div class="hero-cta">
              <a class="btn-primary" href="{APP_STORE_URL}" target="_blank" rel="noopener noreferrer">
                <span class="btn-main">App Storeで見る</span>
                <span class="btn-sub">iPhone・iPad</span>
              </a>
              <a class="btn-ghost" href="features-ja.html">
                <span class="btn-main">アプリの機能を見る</span>
                <span class="btn-sub">Screens and details</span>
              </a>
            </div>
          </div>
          <figure class="home-app-shot">
            <img src="{screenshot_path('ja', 'home')}" alt="SCP Docsの日本語ホーム画面" loading="lazy" />
            <figcaption>ホーム、カタログ、続きから読む</figcaption>
          </figure>
        </div>

        <div class="home-feature-pair">
          <article class="home-feature-card">
            <figure><img src="assets/images/search-current-ja.png" alt="SCP Docsの検索条件画面" loading="lazy" /></figure>
            <div>
              <p class="capability-number">SEARCH / FREE</p>
              <h3>検索はすべて無料</h3>
              <p>番号・キーワードから始め、支部、文書種別、タグ、Object Class、本文、読書状態などを組み合わせられます。</p>
            </div>
          </article>
          <article class="home-feature-card">
            <figure><img src="assets/images/library-sections-ja.png" alt="フォルダとハイライトを表示したSCP Docsのライブラリ画面" loading="lazy" /></figure>
            <div>
              <p class="capability-number">ORGANIZE / PREMIUM</p>
              <h3>フォルダとハイライト</h3>
              <p>プレミアムでは、お気に入り・後で読むを各200件まで保存できます。フォルダ整理と、本文を3色で残して元の位置へ戻るハイライトにも対応します。</p>
            </div>
          </article>
        </div>
      </section>

      <section class="home-destinations" aria-labelledby="home-destinations-title">
        <p class="section-label">Site guide</p>
        <h2 id="home-destinations-title" class="section-title-lg">目的に合わせて進む</h2>
        <div class="home-destination-grid">
          <a href="discover-ja.html"><strong>記事を探す</strong><span>番号・キーワード・条件から検索</span></a>
          <a href="features-ja.html"><strong>アプリの機能</strong><span>画面と機能、無料・プレミアムの違い</span></a>
          <a href="support-ja.html"><strong>サポート</strong><span>使い方、動作環境、よくある質問</span></a>
        </div>
        <p class="home-project-note">SCP Docsは記事の検索と読書状態の整理を支援します。記事本文、著者表示、ライセンス条件は各提供元サイトの表示が優先されます。</p>
      </section>
    </main>"""
    return {"title": s["title"], "description": s["description"], "body": body}


def reading_home_promo(lang: str) -> str:
    copy = READING_LOCALES[lang]
    return f"""      <section class="home-reading-promo" aria-label="{escape(copy['nav_reading'], quote=True)}">
        <a class="home-route-entry" href="{page_file('reading', lang)}">
          <span><strong>{copy['nav_reading']}</strong><small>{copy['description']}</small></span><b>→</b>
        </a>
      </section>"""


def build_index(lang: str) -> dict[str, str]:
    if lang == "ja":
        return build_japanese_index()
    s = INDEX_STRINGS[lang]
    l = LANGS[lang]
    badges = "\n".join(f"              <li>{b}</li>" for b in s["badges"])
    stats = "\n".join(
        f"""          <div class="hero-stat"><span class="num">{BRANCH_COUNT if index == 0 else num}</span><span class="lbl">{lbl}</span></div>"""
        for index, (num, lbl) in enumerate(s["stats"])
    )
    screens = "\n".join(
        f"""          <figure class="screen-frame">
            <img src="{screenshot_path(lang, kind)}" alt="{alt}" loading="lazy" />
            <figcaption>{cap}</figcaption>
          </figure>"""
        for kind, alt, cap in s["screens"]
    )
    scope_items = "\n".join(
        f"            <li><strong>{k}</strong> — {v}</li>" for k, v in s["scope_items"]
    )
    premium_cols = "\n".join(
        f"""          <div class="card">
            <dl class="dl-flat">
{chr(10).join(f'              <dt>{dt}</dt>{chr(10)}              <dd>{dd}</dd>' for dt, dd in col)}
            </dl>
          </div>"""
        for col in s["premium_cols"]
    )
    req_items = "\n".join(
        f"            <li><strong>{k}</strong> — {v}</li>" for k, v in s["req_items"]
    )
    pills = "\n".join(
        f'            <a class="pill" href="{page_file(p, lang)}">{l.nav[p]}</a>'
        for p in ["features", "privacy", "support", "terms", "rating-safety"]
    )
    discovery = ""
    hero_actions = f"""            <div class="hero-cta">
              <a class="btn-primary" href="{APP_STORE_URL}" target="_blank" rel="noopener noreferrer">
                <span class="btn-main">{s['cta_main']}</span>
                <span class="btn-sub">{s['cta_sub']}</span>
              </a>
              <a class="btn-ghost" href="{page_file('features', lang)}">
                <span class="btn-main">{s['cta2_main']}</span>
                <span class="btn-sub">{s['cta2_sub']}</span>
              </a>
            </div>"""
    from links_page import build_release_notice

    hero_kicker = "PERSONAL ARCHIVE ACCESS · <span class=\"accent\">IOS READER</span>"
    release_notice = build_release_notice(lang)
    body = f"""
    <main class="main-pad">
{release_notice}
      <section class="hero" aria-labelledby="hero-title">
        <div class="hero-grid">
          <div class="hero-copy">
            <p class="hero-kicker"><span class="blink">●</span> {hero_kicker}</p>
            <h1 id="hero-title" class="hero-title">{HERO_HEADINGS[lang]}</h1>
            <p class="hero-lede">{s['lede']}</p>
{hero_actions}
            <ul class="hero-badges">
{badges}
            </ul>
          </div>
          <figure class="hero-shot" aria-label="SCP Docs app preview">
            <img src="{screenshot_path(lang, 'home')}" alt="{s['hero_alt']}" />
          </figure>
        </div>
        <div class="hero-stats">
{stats}
        </div>
      </section>

{discovery}
{reading_home_promo(lang)}

{capability_showcase(lang)}

      <section aria-labelledby="screens-title" style="margin-top:64px;">
        <p class="section-label">Field screens</p>
        <h2 id="screens-title" class="section-title-lg">{s['screens_title']}</h2>
        <div class="feature-shot-grid">
{screens}
        </div>
      </section>

      <section aria-labelledby="workspace-title" style="margin-top:56px;">
        <p class="section-label">Reading workspace</p>
        <h2 id="workspace-title" class="section-title-lg">{s['workspace_title']}</h2>
        <div class="grid-2">
          <div class="card">
            <p style="margin:0;">{s['workspace_p1']}</p>
          </div>
          <div class="card">
            <p style="margin:0;">{s['workspace_p2']}</p>
          </div>
        </div>
      </section>

      <section aria-labelledby="branch-title" style="margin-top:56px;">
        <p class="section-label">Content scope</p>
        <h2 id="branch-title" class="section-title-lg">{s['scope_title']}</h2>
        <div class="card">
          <p style="margin-top:0;">{s['scope_p']}</p>
          <ul class="ft-list">
{scope_items}
          </ul>
        </div>
      </section>

      <section aria-labelledby="premium-title" style="margin-top:56px;">
        <p class="section-label">Premium</p>
        <h2 id="premium-title" class="section-title-lg">{s['premium_title']}</h2>
        <div class="grid-2">
{premium_cols}
        </div>
      </section>

      <section aria-labelledby="req-title" style="margin-top:56px;">
        <p class="section-label">Requirements</p>
        <h2 id="req-title" class="section-title-lg">{s['req_title']}</h2>
        <div class="card-flat">
          <ul class="ft-list">
{req_items}
          </ul>
        </div>
      </section>

      <section aria-labelledby="cta-title" style="margin-top:56px;">
        <p class="section-label">Deployment</p>
        <h2 id="cta-title" class="section-title-lg">{s['cta_title']}</h2>
        <div class="card-invert">
          <p class="lede" style="margin-top:0;">{s['legal_p']}</p>
          <div class="pill-row">
{pills}
          </div>
          <div class="store-cta" aria-label="SCP Docs App Store link">
            <div class="store-cta-copy">
              <span class="store-cta-kicker">Available on the App Store</span>
              <strong>{s['store_name']}</strong>
              <span>{s['store_note']}</span>
            </div>
            <a class="store-cta-link" href="{APP_STORE_URL}" target="_blank"
              rel="noopener noreferrer" aria-label="SCP Docs — App Store">
              <span class="store-cta-link-main">{s['store_main']}</span>
              <span class="store-cta-link-sub">View on Apple</span>
            </a>
          </div>
        </div>
      </section>
    </main>"""
    return {"title": s["title"], "description": s["description"], "body": body}


def build_added_index(lang: str) -> dict[str, str]:
    from links_page import build_release_notice

    s = ADDED_INDEX_TEXT[lang]
    l = LANGS[lang]
    release_notice = build_release_notice(lang)
    body = f"""
    <main class="main-pad">
{release_notice}
      <section class="hero" aria-labelledby="hero-title">
        <div class="hero-grid">
          <div class="hero-copy">
            <p class="hero-kicker"><span class="blink">●</span> PERSONAL ARCHIVE ACCESS · <span class="accent">IOS READER</span></p>
            <h1 id="hero-title" class="hero-title">{HERO_HEADINGS[lang]}</h1>
            <p class="hero-lede">{s["lede"]}</p>
            <div class="hero-cta">
              <a class="btn-primary" href="{APP_STORE_URL}" target="_blank" rel="noopener noreferrer">
                <span class="btn-main">{s["cta_main"]}</span>
                <span class="btn-sub">{s["cta_sub"]}</span>
              </a>
              <a class="btn-ghost" href="{page_file("support", lang)}">
                <span class="btn-main">{l.nav["support"]}</span>
                <span class="btn-sub">{s["support_sub"]}</span>
              </a>
            </div>
          </div>
          <figure class="hero-shot" aria-label="SCP Docs app preview">
            <img src="{screenshot_path(lang, "home")}" alt="{s["hero_alt"]}" />
          </figure>
        </div>
        <div class="hero-stats">
          <div class="hero-stat"><span class="num">{BRANCH_COUNT}</span><span class="lbl">{s["branches_stat"]}</span></div>
          <div class="hero-stat"><span class="num">10+</span><span class="lbl">{s["routes_stat"]}</span></div>
          <div class="hero-stat"><span class="num">0</span><span class="lbl">{s["accounts_stat"]}</span></div>
          <div class="hero-stat"><span class="num">17+</span><span class="lbl">iOS</span></div>
        </div>
      </section>

{reading_home_promo(lang)}

{capability_showcase(lang)}

      <section aria-labelledby="archive-title" style="margin-top:56px;">
        <p class="section-label">Archive</p>
        <h2 id="archive-title" class="section-title-lg">{s["archive_title"]}</h2>
        <div class="grid-2">
          <div class="card"><p style="margin:0;">{s["archive_copy"]}</p></div>
          <div class="card"><p style="margin:0;">{s["branches_copy"]}</p></div>
        </div>
      </section>

      <section aria-labelledby="library-title" style="margin-top:56px;">
        <p class="section-label">Library &amp; Premium</p>
        <h2 id="library-title" class="section-title-lg">{s["library_title"]}</h2>
        <div class="grid-2">
          <div class="card"><p style="margin:0;">{s["library_copy"]}</p></div>
          <div class="card"><p style="margin:0;">{s["premium_copy"]}</p></div>
        </div>
      </section>

      <section aria-labelledby="requirements-title" style="margin-top:56px;">
        <p class="section-label">Requirements</p>
        <h2 id="requirements-title" class="section-title-lg">{s["requirements_title"]}</h2>
        <div class="card-flat">
          <p>{s["requirements_copy"]}</p>
          <p class="ft-muted">{s["legal_copy"]}</p>
          <div class="pill-row">
            <a class="pill" href="{page_file("privacy", lang)}">{l.nav["privacy"]}</a>
            <a class="pill" href="{page_file("support", lang)}">{l.nav["support"]}</a>
            <a class="pill" href="{page_file("terms", lang)}">{l.nav["terms"]}</a>
          </div>
        </div>
      </section>
    </main>"""
    return {"title": s["title"], "description": s["description"], "body": body}


INDEX: dict[str, dict[str, str]] = {
    code: build_index(code) for code in FULL_PAGE_LANGS
}
INDEX.update({code: build_added_index(code) for code in ADDED_PAGE_LANGS})


FEATURES: dict[str, dict[str, str]] = {}


# Free vs Premium comparison table. Cell values: "yes", "no", or (css_class, text).
FEATURE_CMP: dict[str, dict[str, object]] = {
    "en": {
        "title": "Free vs Premium",
        "col_feature": "Capability",
        "col_free": "Free",
        "col_premium": "Premium",
        "note": "Premium is provided as an auto-renewing subscription through the App Store. When available, a rewarded ad can grant temporary Premium access without a subscription.",
        "rows": [
            ("All search features and filters", "yes", "yes"),
            ("Archive directories & catalog browsing", "yes", "yes"),
            ("History, bookmarks, read-later, ratings", "yes", "yes"),
            ("Reader themes, typography & dark mode", "yes", "yes"),
            ("Ads", ("part", "shown"), ("yes", "hidden")),
            ("Save limits", ("part", "standard"), ("yes", "expanded")),
            ("Saved searches & new-match alerts", "yes", "yes"),
            ("Memo editing", "no", "yes"),
            ("Offline snapshots", "no", "yes"),
            ("Reading stats", "no", "yes"),
            ("Text-to-speech", "no", "yes"),
            ("Bookmark folders & iCloud sync", "no", "yes"),
        ],
    },
    "ja": {
        "title": "無料とプレミアムの違い",
        "col_feature": "機能",
        "col_free": "無料",
        "col_premium": "プレミアム",
        "note": "プレミアムは App Store の自動更新購読として提供されます。利用可能な場合は、リワード広告で購読なしに一時的なプレミアムアクセスを利用できます。",
        "rows": [
            ("すべての検索機能とフィルタ", "yes", "yes"),
            ("書庫ディレクトリとカタログ閲覧", "yes", "yes"),
            ("履歴・ブックマーク・後で読む・評価", "yes", "yes"),
            ("リーダーのテーマ・文字組み・ダークモード", "yes", "yes"),
            ("広告", ("part", "表示"), ("yes", "非表示")),
            ("お気に入り・後で読むの保存上限", ("part", "各20件"), ("yes", "各200件")),
            ("保存検索と新着通知", "yes", "yes"),
            ("メモ編集", "no", "yes"),
            ("オフライン保存", "no", "yes"),
            ("読書統計", "no", "yes"),
            ("読み上げ（TTS）", "no", "yes"),
            ("ブックマークフォルダと iCloud 同期", "no", "yes"),
        ],
    },
    "fr": {
        "title": "Gratuit vs Premium",
        "col_feature": "Fonction",
        "col_free": "Gratuit",
        "col_premium": "Premium",
        "note": "Premium est un abonnement à renouvellement automatique géré via l'App Store. Lorsqu'elle est disponible, une publicité récompensée peut donner un accès Premium temporaire sans abonnement.",
        "rows": [
            ("Tous les outils et filtres de recherche", "yes", "yes"),
            ("Répertoires d'archive et catalogue", "yes", "yes"),
            ("Historique, favoris, à lire plus tard, notes", "yes", "yes"),
            ("Thèmes, typographie et mode sombre", "yes", "yes"),
            ("Publicités", ("part", "affichées"), ("yes", "masquées")),
            ("Limites de sauvegarde", ("part", "standard"), ("yes", "étendues")),
            ("Recherches enregistrées et alertes", "yes", "yes"),
            ("Édition des mémos", "no", "yes"),
            ("Instantanés hors ligne", "no", "yes"),
            ("Statistiques de lecture", "no", "yes"),
            ("Synthèse vocale", "no", "yes"),
            ("Dossiers de favoris et synchronisation iCloud", "no", "yes"),
        ],
    },
    "ru": {
        "title": "Бесплатно и Premium",
        "col_feature": "Возможность",
        "col_free": "Бесплатно",
        "col_premium": "Premium",
        "note": "Premium предоставляется как автопродлеваемая подписка через App Store. Когда доступно, рекламный просмотр может дать временный Premium-доступ без подписки.",
        "rows": [
            ("Все инструменты и фильтры поиска", "yes", "yes"),
            ("Каталоги и списки архива", "yes", "yes"),
            ("История, закладки, «прочитать позже», оценки", "yes", "yes"),
            ("Темы, типографика и тёмный режим", "yes", "yes"),
            ("Реклама", ("part", "показывается"), ("yes", "скрыта")),
            ("Лимиты сохранения", ("part", "стандартные"), ("yes", "расширенные")),
            ("Сохранённые поиски и уведомления", "yes", "yes"),
            ("Редактирование заметок", "no", "yes"),
            ("Офлайн-снимки", "no", "yes"),
            ("Статистика чтения", "no", "yes"),
            ("Озвучивание текста", "no", "yes"),
            ("Папки закладок и синхронизация iCloud", "no", "yes"),
        ],
    },
    "ko": {
        "title": "무료와 프리미엄 비교",
        "col_feature": "기능",
        "col_free": "무료",
        "col_premium": "프리미엄",
        "note": "프리미엄은 App Store의 자동 갱신 구독으로 제공됩니다. 제공되는 경우 리워드 광고로 구독 없이 임시 프리미엄을 이용할 수 있습니다.",
        "rows": [
            ("모든 검색 기능과 필터", "yes", "yes"),
            ("아카이브 디렉터리와 카탈로그 탐색", "yes", "yes"),
            ("기록·북마크·나중에 읽기·평점", "yes", "yes"),
            ("리더 테마·타이포그래피·다크 모드", "yes", "yes"),
            ("광고", ("part", "표시"), ("yes", "제거")),
            ("저장 한도", ("part", "기본"), ("yes", "확장")),
            ("저장 검색과 새 항목 알림", "yes", "yes"),
            ("메모 편집", "no", "yes"),
            ("오프라인 스냅샷", "no", "yes"),
            ("읽기 통계", "no", "yes"),
            ("텍스트 음성 변환", "no", "yes"),
            ("북마크 폴더와 iCloud 동기화", "no", "yes"),
        ],
    },
    "es": {
        "title": "Gratis frente a Premium",
        "col_feature": "Función",
        "col_free": "Gratis",
        "col_premium": "Premium",
        "note": "Premium se ofrece como suscripción con renovación automática a través del App Store. Cuando está disponible, un anuncio con recompensa puede otorgar acceso Premium temporal sin suscripción.",
        "rows": [
            ("Todas las funciones y filtros de búsqueda", "yes", "yes"),
            ("Directorios de archivo y catálogo", "yes", "yes"),
            ("Historial, marcadores, leer más tarde, valoraciones", "yes", "yes"),
            ("Temas, tipografía y modo oscuro", "yes", "yes"),
            ("Anuncios", ("part", "se muestran"), ("yes", "eliminados")),
            ("Límites de guardado", ("part", "estándar"), ("yes", "ampliados")),
            ("Búsquedas guardadas y avisos", "yes", "yes"),
            ("Edición de notas", "no", "yes"),
            ("Instantáneas sin conexión", "no", "yes"),
            ("Estadísticas de lectura", "no", "yes"),
            ("Lectura en voz alta", "no", "yes"),
            ("Carpetas de marcadores y sincronización iCloud", "no", "yes"),
        ],
    },
    "pl": {
        "title": "Wersja bezpłatna i Premium",
        "col_feature": "Funkcja",
        "col_free": "Bezpłatna",
        "col_premium": "Premium",
        "note": "Premium jest automatycznie odnawianą subskrypcją w App Store. Gdy opcja jest dostępna, reklama z nagrodą może przyznać tymczasowy dostęp Premium bez subskrypcji.",
        "rows": [
            ("Wszystkie funkcje i filtry wyszukiwania", "yes", "yes"),
            ("Katalogi archiwum i przeglądanie", "yes", "yes"),
            ("Historia, zakładki, do przeczytania, oceny", "yes", "yes"),
            ("Motywy Readera, typografia i tryb ciemny", "yes", "yes"),
            ("Reklamy", ("part", "wyświetlane"), ("yes", "ukryte")),
            ("Limity zapisu", ("part", "standardowe"), ("yes", "zwiększone")),
            ("Zapisane wyszukiwania i powiadomienia", "yes", "yes"),
            ("Edycja notatek", "no", "yes"),
            ("Kopie offline", "no", "yes"),
            ("Statystyki czytania", "no", "yes"),
            ("Synteza mowy", "no", "yes"),
            ("Foldery zakładek i synchronizacja iCloud", "no", "yes"),
        ],
    },
}

HIGHLIGHT_COMPARISON_LABEL = {
    "en": "Three-color highlights & Library review",
    "ja": "3色ハイライトと書庫からの見返し",
    "fr": "Surlignage en trois couleurs et reprise dans la Bibliothèque",
    "ru": "Трёхцветные выделения и просмотр в Библиотеке",
    "ko": "3색 하이라이트와 라이브러리에서 다시 보기",
    "es": "Resaltados en tres colores y revisión en la Biblioteca",
    "pl": "Trzy kolory zaznaczeń i powrót z Biblioteki",
}


def cmp_cell(value: object) -> str:
    if value == "yes":
        return '<td><span class="yes">✓</span></td>'
    if value == "no":
        return '<td><span class="no">—</span></td>'
    cls, text = value  # type: ignore[misc]
    return f'<td><span class="{cls}">{text}</span></td>'


def cmp_section(lang: str) -> str:
    cmp = FEATURE_CMP[lang]
    comparison_rows = [*cmp["rows"], (HIGHLIGHT_COMPARISON_LABEL[lang], "no", "yes")]
    rows = "\n".join(
        f"              <tr><td>{label}</td>{cmp_cell(free)}{cmp_cell(premium)}</tr>"
        for label, free, premium in comparison_rows
    )
    return f"""      <section aria-labelledby="cmp-title" style="margin-top:38px;">
        <p class="section-label">Access tiers</p>
        <h2 id="cmp-title" class="section-title-lg">{cmp['title']}</h2>
        <div class="table-scroll">
          <table class="cmp-table">
            <thead>
              <tr><th>{cmp['col_feature']}</th><th>{cmp['col_free']}</th><th>{cmp['col_premium']}</th></tr>
            </thead>
            <tbody>
{rows}
            </tbody>
          </table>
        </div>
        <p class="ft-muted" style="margin-top:12px;">{cmp['note']}</p>
      </section>"""


def translated_feature(lang: str) -> dict[str, str]:
    bodies = {
        "en": (
            "Features — SCP Docs",
            "A screenshot-led tour of SCP Docs: archive directories, branch-aware Home, refreshed search, Library organization, reader tools, sharing, saved searches, reading stats, and sync.",
            "Find a report, then actually get back to it",
            "SCP Docs brings archive entry points, search, reader controls, and personal reading state into one native iOS app. It is designed for the full archive loop: find the next file, save what matters, organize it in Library, and resume without rebuilding your trail.",
            [
                ("Branches", "English, Japanese, French, Russian, Korean, Spanish, and Polish archives", "Switching branches changes Home, search, lists, article destinations, and app language so each archive has its own reading context."),
                ("Directories", "Cleaner archive routes before you know the number", "Move through SCP reports, Tales, Canons, Canon series, GoI, Joke SCPs, SCP-EX, collections, recent articles, guides, and related lists from organized entry points. The Library index is organized into four sections: article feeds, canons & collections, ratings & discovery, and guides & reference."),
                ("Catalogs", "Unread filters and a Top rated lens", "Every catalog adds an \"Unread only\" filter and sort by number or official rating. A new \"Top rated\" lens gathers each branch's highest-rated articles in one place."),
                ("Search", "Powerful search, free for everyone", "Open by SCP number or search across titles, tags, Object Classes, document text, and memos. Combine branches and document types, then refine by reading status, official score, length, ratings, and saved state. Recent and saved searches, plus new-match alerts, are free too."),
                ("Reader", "A focused article view", "Typography controls, calmer themes, improved dark mode, scroll-to-top, offline snapshots, and closer rendering for specially formatted source pages."),
                ("Library", "A personal shelf for the archive", "History, read status, ratings, bookmarks, read-later, scroll position, memos, folders, and resume-reading data stay organized on your device. Articles reopen automatically at your last scroll position, and Read Later items are saved for offline reading automatically."),
                ("Share", "Share as cards", "Turn an article or hand-picked list into a styled card for X and other social apps, with templates and optional comments."),
                ("Premium", "Stats, speech, and offline reading", "Reading stats, text-to-speech that now follows each article's own language instead of the app language, memo editing, expanded save limits, ad removal, and offline storage support longer reading sessions."),
                ("Sync", "iCloud-backed personal organization", "When available, reading state, memos, saved searches, and bookmark folders sync through your own iCloud Drive. Saved searches can notify you about new matches on device."),
            ],
            "Source pages, author credits, and license notices on each source site remain authoritative.",
            "Home (light)",
            "Home (dark)",
        ),
        "ja": (
            "機能紹介 — SCP Docs",
            "SCP Docs のホーム、検索、書庫、リーダー、共有カード、保存検索、読書統計、同期機能をスクリーンショット付きで紹介します。",
            "読みたい報告書を見つけ、あとからきちんと戻る",
            "SCP Docs は、書庫の入口、検索、リーダー操作、個人の読書状態をひとつのネイティブ iOS アプリにまとめます。最近のアップデートで、読むだけでなく、見つける、保存する、聴く、共有する、記録するところまで扱える読書ワークスペースになりました。",
            [
                ("Branches", "英語・日本語・フランス語・ロシア語・韓国語・スペイン語・ポーランド語の書庫", "支部を切り替えると、ホーム、検索、一覧、記事リンク先、アプリ言語が切り替わり、それぞれの書庫をその文脈で読めます。"),
                ("Directories", "整理された書庫ルート", "SCP記事、Tales、Canons、Canonシリーズ、GoI、Joke SCP、SCP-EX、コレクション、新着記事、ガイド類へ移動できます。書庫の索引は「記事フィード」「世界観」「評価・発見」「ガイド資料」の4セクションに整理しています。"),
                ("Catalogs", "未読フィルタと評価の高い記事レンズ", "各カタログに「未読のみ」フィルタと番号順・公式評価順の並び替えを追加。新しい「評価の高い記事」レンズは、各支部の評価上位記事をひとつの場所にまとめます。"),
                ("Search", "全ユーザーに開放された高機能検索", "SCP番号で即オープンし、タイトル、タグ、Object Class、本文、メモを横断検索できます。支部と対象文書を組み合わせ、読書状態、公式評価、長さ、好み度、保存状態まで絞り込み可能。最近の検索、保存検索、新着通知もすべて無料です。"),
                ("Reader", "集中できる記事ビュー", "文字設定、落ち着いたテーマ、改善したダークモード、トップへ戻る操作、オフライン保存、特殊レイアウト記事の再現性を備えます。"),
                ("Library", "戻ってくるための場所", "閲覧履歴、読了状態、評価、ブックマーク、後で読む、スクロール位置、メモ、続きから読むデータを端末内で整理します。記事は前回のスクロール位置から自動的に開き、「後で読む」に入れた記事は自動でオフライン保存されます。"),
                ("Share", "カードで共有", "記事や選んだリストを、X などで共有しやすいカード画像にできます。テンプレートとコメントにも対応します。"),
                ("Premium", "統計、読み上げ、オフライン", "お気に入り・後で読むを各200件まで保存できます。読書統計、記事自体の言語に対応した読み上げ、メモ編集、広告非表示、オフライン保存も利用できます。"),
                ("Sync", "iCloudで個人の整理を同期", "利用可能な場合、読書状態、メモ、保存検索、ブックマークフォルダを自分の iCloud Drive 経由で同期できます。保存検索は新着一致を端末上で通知できます。"),
            ],
            "元ページ、著者表示、ライセンス表記は各提供元サイトが正本です。",
            "ホーム（ライト）",
            "ホーム（ダーク）",
        ),
        "fr": (
            "Fonctionnalités — SCP Docs",
            "Visite de SCP Docs avec captures : Accueil par branche, recherche améliorée, Bibliothèque, lecteur, cartes de partage, recherches enregistrées, statistiques et synchronisation.",
            "Trouver un rapport, puis y revenir vraiment",
            "SCP Docs réunit les entrées d'archives, la recherche, les contrôles de lecture et l'état personnel de lecture dans une app iOS native. Les dernières versions en font un espace plus complet pour découvrir, sauvegarder, écouter, partager et suivre vos lectures.",
            [
                ("Branches", "Archives anglaise, japonaise, française, russe, coréenne, espagnole et polonaise", "Changer de branche modifie l'accueil, la recherche, les listes, les destinations d'articles et la langue de l'app."),
                ("Directories", "Itinéraires d'archives plus clairs", "Parcourez SCP, Tales, Canons, séries Canon, GoI, Joke SCP, SCP-EX, collections, articles récents, guides et listes associées. L'index de la Bibliothèque est organisé en quatre sections : flux d'articles, canons & collections, notes & découverte, guides & référence."),
                ("Catalogs", "Filtre « Non lus » et loupe « Les mieux notés »", "Chaque catalogue ajoute un filtre « Non lus » et un tri par numéro ou note officielle. Une nouvelle loupe « Les mieux notés » réunit les articles les mieux notés de chaque branche au même endroit."),
                ("Search", "Une recherche puissante, gratuite pour tous", "Ouvrez par numéro SCP ou cherchez dans les titres, tags, classes d'objet, texte et mémos. Combinez branches et types de documents, puis affinez par état de lecture, score officiel, longueur, note et état sauvegardé. Recherches enregistrées et alertes sont gratuites."),
                ("Reader", "Une vue article concentrée", "Contrôles typographiques, thèmes plus calmes, mode sombre amélioré, retour en haut, instantanés hors ligne et rendu plus fidèle des pages spéciales."),
                ("Library", "Un endroit où revenir", "Historique, état de lecture, notes, favoris, à lire plus tard, position de défilement, mémos et reprise restent organisés sur votre appareil. Les articles se rouvrent automatiquement à votre dernière position de défilement, et les éléments « À lire plus tard » sont sauvegardés automatiquement hors ligne."),
                ("Share", "Partage sous forme de cartes", "Transformez un article ou une liste choisie en carte stylisée pour X et d'autres apps sociales, avec modèles et commentaire facultatif."),
                ("Premium", "Statistiques, lecture audio et hors ligne", "Statistiques de lecture, synthèse vocale qui suit désormais la langue de chaque article plutôt que celle de l'app, édition des mémos, limites étendues, suppression des publicités et stockage hors ligne."),
                ("Sync", "Organisation personnelle via iCloud", "Lorsque disponible, état de lecture, mémos, recherches enregistrées et dossiers de favoris se synchronisent via votre iCloud Drive. Les recherches enregistrées peuvent notifier les nouveaux résultats sur l'appareil."),
            ],
            "Les pages sources, crédits d'auteurs et licences des sites sources font autorité.",
            "Accueil en mode clair",
            "Accueil en mode sombre",
        ),
        "ru": (
            "Возможности — SCP Docs",
            "Обзор SCP Docs со скриншотами: Главная по филиалам, обновлённый поиск, Библиотека, ридер, карточки для публикации, сохранённые поиски, статистика и синхронизация.",
            "Находите отчёт и действительно возвращайтесь к нему",
            "SCP Docs объединяет входы в архивы, поиск, инструменты чтения и личное состояние чтения в одном нативном iOS-приложении. Последние версии превратили его в пространство для поиска, сохранения, прослушивания, публикации и отслеживания прочитанного.",
            [
                ("Branches", "Английский, японский, французский, русский, корейский, испанский и польский архивы", "Смена филиала меняет Главную, поиск, списки, переходы к статьям и язык приложения."),
                ("Directories", "Более понятные маршруты по архиву", "Просматривайте SCP, Tales, Canons, серии Canon, GoI, Joke SCP, SCP-EX, коллекции, недавние статьи, руководства и связанные списки. Индекс Библиотеки теперь состоит из четырёх разделов: ленты статей, каноны и коллекции, рейтинги и открытия, справочные материалы."),
                ("Catalogs", "Фильтр «Непрочитанные» и линза «С высоким рейтингом»", "В каждом каталоге появился фильтр «Только непрочитанные» и сортировка по номеру или официальному рейтингу. Новая линза «С высоким рейтингом» собирает лучшие статьи каждого филиала в одном месте."),
                ("Search", "Мощный поиск, бесплатный для всех", "Открывайте по номеру SCP или ищите по названиям, тегам, классам объектов, тексту и заметкам. Сочетайте филиалы и типы документов, затем уточняйте по статусу чтения, официальному рейтингу, длине, личной оценке и состоянию сохранения. Сохранённые поиски и уведомления бесплатны."),
                ("Reader", "Сосредоточенный вид статьи", "Настройки типографики, спокойные темы, улучшенная тёмная тема, возврат наверх, офлайн-снимки и более точное отображение специальных страниц."),
                ("Library", "Место, куда можно вернуться", "История, статус чтения, оценки, закладки, «прочитать позже», позиция прокрутки, заметки и продолжение чтения остаются организованными на устройстве. Статьи автоматически открываются на последней позиции прокрутки, а материалы «прочитать позже» автоматически сохраняются для чтения офлайн."),
                ("Share", "Поделиться карточками", "Превратите статью или выбранный список в карточку для X и других социальных приложений, с шаблонами и необязательным комментарием."),
                ("Premium", "Статистика, озвучивание и офлайн", "Статистика чтения, синтез речи, который теперь следует языку статьи, а не языку приложения, редактирование заметок, расширенные лимиты, скрытие рекламы и офлайн-хранение."),
                ("Sync", "Личная организация через iCloud", "Когда доступно, состояние чтения, заметки, сохранённые поиски и папки закладок синхронизируются через ваш iCloud Drive. Сохранённые поиски могут уведомлять о новых совпадениях на устройстве."),
            ],
            "Исходные страницы, сведения об авторах и лицензии на исходных сайтах остаются основным источником.",
            "Главная в светлой теме",
            "Главная в тёмной теме",
        ),
        "ko": (
            "기능 — SCP Docs",
            "SCP Docs의 지부별 홈, 새 검색, 라이브러리, 리더 도구, 공유 카드, 저장 검색, 읽기 통계, 동기화 기능을 스크린샷과 함께 소개합니다.",
            "보고서를 찾고, 나중에 제대로 돌아오기",
            "SCP Docs는 아카이브 진입점, 검색, 리더 조작, 개인 읽기 상태를 하나의 네이티브 iOS 앱에 모읍니다. 최근 버전에서는 읽기뿐 아니라 발견, 저장, 듣기, 공유, 기록까지 다루는 작업 공간으로 확장되었습니다.",
            [
                ("Branches", "영어, 일본어, 프랑스어, 러시아어, 한국어, 스페인어, 폴란드어 아카이브", "지부를 바꾸면 홈, 검색, 목록, 글 링크 대상, 앱 언어가 함께 바뀌어 각 아카이브의 문맥으로 읽을 수 있습니다."),
                ("Directories", "더 정리된 아카이브 경로", "SCP 글, Tales, Canons, Canon series, GoI, Joke SCP, SCP-EX, 컬렉션, 최근 글, 가이드와 관련 목록을 탐색합니다. 라이브러리 색인은 '글 피드', '세계관', '평가·발견', '안내 자료'의 4개 섹션으로 구성됩니다."),
                ("Catalogs", "읽지 않음 필터와 높은 평가 기사 렌즈", "모든 카탈로그에 '읽지 않음만' 필터와 번호순·공식 평가순 정렬을 추가했습니다. 새로운 '높은 평가 기사' 렌즈는 각 지부의 평가 상위 기사를 한곳에 모읍니다."),
                ("Search", "모두에게 무료인 강력한 검색", "SCP 번호로 바로 열거나 제목, 태그, Object Class, 본문, 메모를 검색할 수 있습니다. 지부와 문서 종류를 조합한 뒤 읽기 상태, 공식 점수, 길이, 개인 평점, 저장 상태로 좁힐 수 있습니다. 저장 검색과 새 결과 알림도 무료입니다."),
                ("Reader", "집중할 수 있는 글 보기", "타이포그래피 설정, 차분한 테마, 개선된 다크 모드, 맨 위로 이동, 오프라인 스냅샷, 특수 형식 페이지의 더 충실한 표시를 제공합니다."),
                ("Library", "다시 돌아오기 위한 장소", "기록, 읽음 상태, 평가, 북마크, 나중에 읽기, 스크롤 위치, 메모, 이어 읽기 데이터가 기기 안에서 정리됩니다. 글은 마지막 스크롤 위치에서 자동으로 다시 열리고, '나중에 읽기'에 담은 글은 자동으로 오프라인 저장됩니다."),
                ("Share", "카드로 공유", "글 하나 또는 직접 고른 목록을 X 등 소셜 앱에 공유하기 쉬운 카드로 만들 수 있습니다. 템플릿과 선택 코멘트를 지원합니다."),
                ("Premium", "통계, 음성 읽기, 오프라인", "읽기 통계, 앱 언어가 아닌 글 자체의 언어를 따르는 텍스트 음성 변환, 메모 편집, 저장 한도 확장, 광고 제거, 오프라인 저장을 제공합니다."),
                ("Sync", "iCloud 기반 개인 정리", "사용 가능한 경우 읽기 상태, 메모, 저장 검색, 북마크 폴더가 사용자의 iCloud Drive를 통해 동기화됩니다. 저장 검색은 새 일치 항목을 기기 알림으로 알려 줄 수 있습니다."),
            ],
            "원본 페이지, 저자 표시, 라이선스 고지는 각 원본 사이트가 기준입니다.",
            "라이트 모드 홈",
            "다크 모드 홈",
        ),
        "es": (
            "Funciones — SCP Docs",
            "Un recorrido con capturas por SCP Docs: directorios de archivo, Inicio por rama, búsqueda renovada, Biblioteca, herramientas de lectura, tarjetas para compartir, búsquedas guardadas, estadísticas y sincronización.",
            "Encuentra un informe y vuelve a él de verdad",
            "SCP Docs reúne las entradas al archivo, la búsqueda, los controles de lectura y el estado personal de lectura en una sola app iOS nativa. Está diseñada para el ciclo completo: encontrar el siguiente expediente, guardar lo que importa, organizarlo en la Biblioteca y reanudar sin reconstruir tu rastro.",
            [
                ("Branches", "Archivos en inglés, japonés, francés, ruso, coreano, español y polaco", "Cambiar de rama modifica el Inicio, la búsqueda, las listas, los destinos de los artículos y el idioma de la app, para leer cada archivo en su propio contexto."),
                ("Directories", "Rutas de archivo más claras antes de saber el número", "Recorre informes SCP, Tales, Canons, series Canon, GoI, Joke SCP, SCP-EX, colecciones, artículos recientes, guías y listas relacionadas desde entradas organizadas. El índice de la Biblioteca está organizado en cuatro secciones: fuentes de artículos, cánones y colecciones, valoraciones y descubrimiento, y guías y referencia."),
                ("Catalogs", "Filtro «No leídos» y lente «Mejor valorados»", "Cada catálogo suma un filtro «Solo no leídos» y orden por número o puntuación oficial. Una nueva lente «Mejor valorados» reúne los artículos mejor puntuados de cada rama en un solo lugar."),
                ("Search", "Búsqueda potente, gratis para todos", "Abre por número SCP o busca en títulos, etiquetas, Clases de Objeto, texto y notas. Combina ramas y tipos de documento, y filtra por estado de lectura, puntuación oficial, longitud, valoración personal y estado guardado. Las búsquedas guardadas y los avisos también son gratis."),
                ("Reader", "Una vista de artículo para concentrarse", "Controles tipográficos, temas tranquilos, modo oscuro mejorado, volver arriba, instantáneas sin conexión y un renderizado más fiel de las páginas con formato especial."),
                ("Library", "Una estantería personal para el archivo", "Historial, estado de lectura, valoraciones, marcadores, leer más tarde, posición de desplazamiento, notas, carpetas y datos de reanudación quedan organizados en tu dispositivo. Los artículos se reabren automáticamente en tu última posición de desplazamiento, y los artículos de «Leer más tarde» se guardan automáticamente para leer sin conexión."),
                ("Share", "Compartir como tarjetas", "Convierte un artículo o una lista elegida en una tarjeta con estilo para X y otras apps sociales, con plantillas y comentario opcional."),
                ("Premium", "Estadísticas, voz y lectura sin conexión", "Estadísticas de lectura, lectura en voz alta que ahora sigue el idioma de cada artículo en lugar del idioma de la app, edición de notas, límites ampliados, sin anuncios y almacenamiento sin conexión para sesiones de lectura largas."),
                ("Sync", "Organización personal respaldada por iCloud", "Cuando está disponible, el estado de lectura, las notas, las búsquedas guardadas y las carpetas de marcadores se sincronizan a través de tu propio iCloud Drive. Las búsquedas guardadas pueden avisarte de nuevas coincidencias en el dispositivo."),
            ],
            "Las páginas de origen, los créditos de autor y los avisos de licencia de cada sitio de origen son la referencia autorizada.",
            "Inicio (claro)",
            "Inicio (oscuro)",
        ),
        "pl": (
            "Funkcje — SCP Docs",
            "Przewodnik po SCP Docs ze zrzutami ekranu: katalogi, ekran Start zależny od oddziału, wyszukiwanie, Biblioteka, Reader, karty udostępniania, zapisane wyszukiwania, statystyki i synchronizacja.",
            "Znajdź raport i naprawdę do niego wróć",
            "SCP Docs łączy wejścia do archiwum, wyszukiwanie, ustawienia czytania i osobisty stan lektury w jednej natywnej aplikacji na iOS. Obsługuje cały cykl pracy z archiwum: znajdź kolejne akta, zapisz to, co ważne, uporządkuj w Bibliotece i wznów czytanie bez odtwarzania swojej ścieżki.",
            [
                ("Oddziały", "Archiwa angielskie, japońskie, francuskie, rosyjskie, koreańskie, hiszpańskie i polskie", "Zmiana oddziału przełącza ekran Start, wyszukiwanie, listy, docelowe strony artykułów i język aplikacji, dzięki czemu każde archiwum zachowuje własny kontekst."),
                ("Katalogi", "Czytelne trasy archiwum, zanim poznasz numer", "Przeglądaj raporty SCP, Opowieści, Kanony, serie kanonów, GoI, Joke SCP, SCP-EX, kolekcje, nowe artykuły, poradniki i powiązane listy. Indeks Biblioteki dzieli się na cztery sekcje: strumienie artykułów, kanony i kolekcje, oceny i odkrywanie oraz poradniki i materiały."),
                ("Listy", "Filtr nieprzeczytanych i widok najwyżej ocenianych", "Każdy katalog ma filtr „Tylko nieprzeczytane” oraz sortowanie po numerze lub oficjalnej ocenie. Widok „Najwyżej oceniane” gromadzi najlepsze artykuły każdego oddziału."),
                ("Wyszukiwanie", "Potężne wyszukiwanie bezpłatne dla wszystkich", "Otwieraj po numerze SCP lub szukaj w tytułach, tagach, Klasach Obiektu, tekście i notatkach. Łącz oddziały i typy dokumentów, a potem filtruj po stanie czytania, oficjalnej ocenie, długości, własnej ocenie i stanie zapisu. Zapisane wyszukiwania i alerty też są bezpłatne."),
                ("Reader", "Skupiony widok artykułu", "Ustawienia typografii, spokojne motywy, lepszy tryb ciemny, powrót na początek, kopie offline i wierniejsze wyświetlanie stron o specjalnym formatowaniu."),
                ("Biblioteka", "Osobista półka archiwum", "Historia, stan przeczytania, oceny, zakładki, lista do przeczytania, pozycja przewijania, notatki, foldery i dane kontynuacji pozostają uporządkowane na urządzeniu. Artykuły wracają do ostatniej pozycji, a wpisy z listy „Do przeczytania” są automatycznie zapisywane offline."),
                ("Udostępnianie", "Udostępniaj jako karty", "Zamień artykuł lub własną listę w stylizowaną kartę do X i innych aplikacji społecznościowych, korzystając z szablonów i opcjonalnego komentarza."),
                ("Premium", "Statystyki, synteza mowy i tryb offline", "Statystyki czytania, synteza mowy zgodna z językiem artykułu, edycja notatek, wyższe limity, brak reklam i zapis offline wspierają dłuższe sesje czytania."),
                ("Synchronizacja", "Osobista organizacja przez iCloud", "Gdy funkcja jest dostępna, stan czytania, notatki, zapisane wyszukiwania i foldery zakładek synchronizują się przez własny iCloud Drive. Zapisane wyszukiwania mogą powiadamiać na urządzeniu o nowych wynikach."),
            ],
            "Rozstrzygające pozostają strony źródłowe, informacje o autorach i licencjach.",
            "Start (tryb jasny)",
            "Start (tryb ciemny)",
        ),
    }
    title, description, h2, lede, cards, legal, _light_caption, _dark_caption = bodies[lang]
    cards = [*cards]
    branch_label = cards[0][0]
    cards[0] = (branch_label, INDEX_STRINGS[lang]["scope_title"], INDEX_STRINGS[lang]["scope_p"])
    feature_copy = {
        "en": {
            "overview_label": "Feature overview",
            "screens_label": "Screenshots",
            "screens_title": "Screens that match the workflow",
            "workflow_label": "Archive & Library workflow",
            "workflow_title": "From archive lists to a personal reading shelf",
            "guide_label": "Practical guide",
            "guide_title": "What to use when",
            "points_label": "What it does",
            "points_title": "Core features",
            "hero_alt": "English SCP Docs home screen showing continue reading, archive routes, and search filters",
            "pills": ["Home", "Archive routes", "Library", "Search", "Stats", "Share cards"],
            "screens": [
                ("home", "Home screen with branch selection, continue reading, archive routes, and quick filters", "Home: branch, archive routes, and continue reading"),
                ("catalog", "SCP catalog list with article rows, series filters, and block filters", "Catalog: browse articles before you know the number"),
                ("library", "Library history screen with read status, ratings, bookmarks, quick actions, and sort controls", "Library: history, ratings, bookmarks, and saved state"),
                ("search", "Search screen with number, keyword, tag, site, type, Object Class, and advanced filters", "Search: number, keyword, tag, and advanced filters"),
            ],
            "workflow_cards": [
                (
                    "Use Home as the archive map",
                    [
                        ("Pick a branch", "Choose English, Japanese, French, Russian, Korean, Spanish, or Polish. Home, search, lists, article links, and the app language follow that branch context."),
                        ("Start from directories", "Browse SCP reports, Tales, Canons, Canon series, GoI, Joke SCPs, SCP-EX, collections, recent articles, guides, and related lists without needing the exact article number first. Every catalog adds an \"Unread only\" filter, sort by number or rating, and a \"Top rated\" lens for each branch's highest-rated articles."),
                        ("Jump when you know the target", "Every search tool is free. Open by number, search titles, tags, Object Class, document text, and memos, or combine branch and document filters with reading status, official score, length, ratings, and saved state. Recent and saved searches reappear for quick reuse."),
                    ],
                ),
                (
                    "Turn browsing into Library state",
                    [
                        ("Save the article", "Bookmark it, mark it read-later, rate it, or keep a memo so the report is no longer just another page in the archive."),
                        ("Resume from context", "History, continue-reading, read status, ratings, memos, and scroll position help you return to the same file or series after a break. Articles now reopen automatically at your last scroll position, and Read Later items are saved for offline reading automatically."),
                        ("Organize for longer projects", "Premium expands save limits, adds bookmark folders, supports memo editing, can sync Library state through your own iCloud Drive, and can store eligible articles for offline reading."),
                    ],
                ),
            ],
            "guide_items": [
                ("I want to browse without a specific article in mind", "Start on Home, choose the branch, then open Archive routes such as SCP, SCP-INT, Stories, or Others. The catalog screen lets you move by series and block, with article rows showing titles, Object Class, tags, scores, and thumbnail previews where available."),
                ("I know the number, title, tag, or Object Class", "Use Search. Every filter is free, including document group, branch, tags, official score, length, Object Class, reading state, and memos."),
                ("I found something I want to keep", "Save it from the reader or Library as a bookmark, read-later item, rating, memo, or folder entry. Those signals make the article visible later from Library instead of relying on memory or browser history."),
                ("I stopped halfway through a series", "Use Continue reading, Library history, stored scroll position, and read status to return to the same report or track what has already been handled."),
            ],
        },
        "ja": {
            "overview_label": "機能概要",
            "screens_label": "スクリーンショット",
            "screens_title": "ワークフローに対応した画面",
            "workflow_label": "書庫とライブラリの流れ",
            "workflow_title": "書庫リストから自分の読書棚へ",
            "guide_label": "使い分けガイド",
            "guide_title": "目的別に使う場所",
            "points_label": "できること",
            "points_title": "主な機能",
            "hero_alt": "続きから読む、書庫ルート、検索フィルタを表示した日本語UIのホーム画面",
            "pills": ["ホーム", "書庫ルート", "ライブラリ", "検索", "統計", "共有カード"],
            "screens": [
                ("home", "支部選択、続きから読む、書庫ルート、クイックフィルタを表示したホーム画面", "ホーム: 支部、書庫ルート、続きから読む"),
                ("catalog", "シリーズと番号ブロックで記事を探せるSCPカタログ画面", "カタログ: 番号を知らなくても一覧から探す"),
                ("library", "読書状態、評価、ブックマーク、保存状態を表示したライブラリ画面", "ライブラリ: 履歴、評価、ブックマーク、保存状態"),
                ("search", "番号、キーワード、タグ、支部、種別、Object Class、高度な絞り込みを表示した検索画面", "検索: 番号、キーワード、タグ、高度な絞り込み"),
            ],
            "workflow_cards": [
                (
                    "ホームを書庫の地図として使う",
                    [
                        ("支部を選ぶ", "英語、日本語、フランス語、ロシア語、韓国語、スペイン語、ポーランド語を選択できます。ホーム、検索、一覧、記事リンク、アプリ言語がその支部の文脈に揃います。"),
                        ("ディレクトリから始める", "SCP記事、Tales、Canons、Canonシリーズ、GoI、Joke SCP、SCP-EX、コレクション、新着記事、ガイド類を、番号を知らない状態から探せます。各カタログには「未読のみ」フィルタ、番号順・公式評価順の並び替え、各支部の評価上位記事をまとめた「評価の高い記事」レンズを備えます。"),
                        ("分かっている時は検索へ", "検索機能はすべて無料です。番号、タイトル、タグ、Object Class、本文、メモを探し、支部・対象文書・読書状態・公式評価・長さ・好み度・保存状態を組み合わせられます。最近の検索と保存検索もすぐ再利用できます。"),
                    ],
                ),
                (
                    "閲覧をライブラリ状態に変える",
                    [
                        ("記事を保存する", "ブックマーク、後で読む、評価、メモを使うと、記事がただのページではなく自分の読書棚に残ります。"),
                        ("文脈ごと再開する", "履歴、続きから読む、読了状態、評価、メモ、スクロール位置から、同じ報告書やシリーズに戻れます。記事は前回のスクロール位置から自動的に開き、「後で読む」に入れた記事は自動でオフライン保存されます。"),
                        ("長い読書を整理する", "無料ではお気に入り・後で読むを各20件、プレミアムでは各200件まで保存できます。プレミアムではブックマークフォルダ、メモ編集、iCloud Drive同期、対象記事のオフライン保存も利用できます。"),
                    ],
                ),
            ],
            "guide_items": [
                ("特定の記事を決めずに探したい", "ホームで支部を選び、SCP、SCP-INT、Stories、Others などの書庫ルートを開きます。カタログ画面ではシリーズや番号ブロックで移動でき、タイトル、Object Class、タグ、スコア、サムネイルを見ながら探せます。"),
                ("番号、タイトル、タグ、Object Class が分かっている", "検索を使います。文書種別、支部、タグ、公式評価、長さ、Object Class、読書状態、メモまで、すべて無料で絞り込めます。"),
                ("あとで読み返したい記事を見つけた", "リーダーやライブラリからブックマーク、後で読む、評価、メモ、フォルダに保存します。後から記憶やブラウザ履歴に頼らずライブラリで見つけられます。"),
                ("シリーズを途中で止めた", "続きから読む、ライブラリ履歴、保存済みスクロール位置、読了状態を使うと、同じ報告書や進捗に戻れます。"),
            ],
        },
        "fr": {
            "overview_label": "Aperçu",
            "screens_label": "Captures",
            "screens_title": "Écrans alignés sur le flux",
            "workflow_label": "Flux archive et bibliothèque",
            "workflow_title": "Des listes d'archives à votre étagère de lecture",
            "guide_label": "Guide pratique",
            "guide_title": "Quel écran utiliser",
            "points_label": "Ce que fait l'app",
            "points_title": "Fonctions principales",
            "hero_alt": "Écran d'accueil SCP Docs en français avec reprise de lecture, routes d'archive et filtres de recherche",
            "pills": ["Accueil", "Routes d'archive", "Bibliothèque", "Recherche", "Stats", "Cartes"],
            "screens": [
                ("home", "Accueil avec sélection de branche, reprise de lecture, routes d'archive et filtres rapides", "Accueil : branche, routes d'archive et reprise"),
                ("catalog", "Liste de catalogue SCP avec séries, blocs et lignes d'articles", "Catalogue : parcourir avant de connaître le numéro"),
                ("library", "Bibliothèque avec historique, état de lecture, notes, favoris et actions rapides", "Bibliothèque : historique, notes, favoris et état sauvegardé"),
                ("search", "Recherche avec numéro, mot-clé, tag, branche, type, classe d'objet et filtres avancés", "Recherche : numéro, mot-clé, tag et filtres avancés"),
            ],
            "workflow_cards": [
                (
                    "Utiliser l'accueil comme carte d'archive",
                    [
                        ("Choisir une branche", "Sélectionnez l'anglais, le japonais, le français, le russe, le coréen, l'espagnol ou le polonais. L'accueil, la recherche, les listes, les liens d'articles et la langue de l'app suivent ce contexte."),
                        ("Commencer par les répertoires", "Parcourez SCP, Tales, Canons, séries Canon, GoI, Joke SCP, SCP-EX, collections, articles récents et guides sans connaître le numéro exact. Chaque catalogue ajoute un filtre « Non lus », un tri par numéro ou note, et une loupe « Les mieux notés » pour les articles les mieux notés de chaque branche."),
                        ("Aller vite quand vous savez quoi chercher", "Tous les outils de recherche sont gratuits. Cherchez par numéro, titre, tag, classe d'objet, texte et mémo, puis combinez branche, type de document, état de lecture, score officiel, longueur, note et état sauvegardé. Les recherches récentes et enregistrées sont réutilisables rapidement."),
                    ],
                ),
                (
                    "Transformer la lecture en état de bibliothèque",
                    [
                        ("Sauvegarder l'article", "Ajoutez un favori, marquez à lire plus tard, notez ou gardez un mémo pour que le rapport ne soit plus une simple page dans l'archive."),
                        ("Reprendre avec le contexte", "Historique, reprise de lecture, état lu/non lu, notes, mémos et position de défilement aident à revenir au même fichier ou à la même série. Les articles se rouvrent désormais automatiquement à votre dernière position de défilement, et les éléments « À lire plus tard » sont sauvegardés automatiquement hors ligne."),
                        ("Organiser les longues lectures", "Premium étend les limites, ajoute des dossiers de favoris, l'édition des mémos, la synchronisation iCloud Drive et les instantanés hors ligne éligibles."),
                    ],
                ),
            ],
            "guide_items": [
                ("Je veux explorer sans article précis", "Commencez sur Accueil, choisissez la branche, puis ouvrez des routes comme SCP, SCP-INT, Stories ou Others. Le catalogue permet de naviguer par série et bloc, avec titres, classe d'objet, tags, scores et vignettes si disponibles."),
                ("Je connais le numéro, le titre, le tag ou la classe", "Utilisez Recherche. Tous les filtres sont gratuits : groupe de documents, branche, tags, score officiel, longueur, classe d'objet, état de lecture et mémos."),
                ("J'ai trouvé quelque chose à garder", "Depuis le lecteur ou la Bibliothèque, ajoutez favori, à lire plus tard, note, mémo ou dossier. Ces signaux rendent l'article visible ensuite sans dépendre de la mémoire ou de l'historique du navigateur."),
                ("J'ai interrompu une série", "Utilisez Reprise de lecture, historique de Bibliothèque, position de défilement sauvegardée et état de lecture pour revenir au même rapport ou suivre ce qui est déjà traité."),
            ],
        },
        "ru": {
            "overview_label": "Обзор",
            "screens_label": "Скриншоты",
            "screens_title": "Экраны, соответствующие сценарию",
            "workflow_label": "Архив и библиотека",
            "workflow_title": "От списков архива к личной полке чтения",
            "guide_label": "Практический гид",
            "guide_title": "Что использовать когда",
            "points_label": "Возможности",
            "points_title": "Основные возможности",
            "hero_alt": "Главный экран SCP Docs на русском с продолжением чтения, маршрутами архива и поисковыми фильтрами",
            "pills": ["Главная", "Маршруты архива", "Библиотека", "Поиск", "Статистика", "Карточки"],
            "screens": [
                ("home", "Главная с выбором филиала, продолжением чтения, маршрутами архива и быстрыми фильтрами", "Главная: филиал, маршруты архива и продолжение чтения"),
                ("catalog", "Каталог SCP со списком статей, сериями и блоками номеров", "Каталог: просматривайте статьи до того, как знаете номер"),
                ("library", "Библиотека с историей, статусом чтения, оценками, закладками и быстрыми действиями", "Библиотека: история, оценки, закладки и сохранённое состояние"),
                ("search", "Поиск по номеру, ключевым словам, тегам, филиалу, типу, классу объекта и расширенным фильтрам", "Поиск: номер, ключевое слово, тег и расширенные фильтры"),
            ],
            "workflow_cards": [
                (
                    "Используйте Главную как карту архива",
                    [
                        ("Выберите филиал", "Доступны английский, японский, французский, русский, корейский, испанский и польский. Главная, поиск, списки, ссылки на статьи и язык приложения следуют выбранному контексту."),
                        ("Начинайте с каталогов", "Открывайте SCP, Tales, Canons, серии Canon, GoI, Joke SCP, SCP-EX, коллекции, недавние статьи и руководства без точного номера статьи. В каждом каталоге есть фильтр «Только непрочитанные», сортировка по номеру или рейтингу и линза «С высоким рейтингом» с лучшими статьями каждого филиала."),
                        ("Переходите к поиску, когда цель известна", "Все инструменты поиска бесплатны. Ищите по номеру, названию, тегу, классу объекта, тексту и заметкам, сочетайте филиал, тип документа, статус чтения, официальный рейтинг, длину, личную оценку и сохранённое состояние. Недавние и сохранённые поиски легко использовать снова."),
                    ],
                ),
                (
                    "Превратите просмотр в состояние Библиотеки",
                    [
                        ("Сохраните статью", "Добавьте закладку, отметьте «прочитать позже», оцените или оставьте заметку, чтобы отчёт не был просто ещё одной страницей архива."),
                        ("Возвращайтесь с контекстом", "История, продолжение чтения, статус, оценки, заметки и позиция прокрутки помогают вернуться к тому же файлу или серии. Статьи теперь автоматически открываются на последней позиции прокрутки, а материалы «прочитать позже» автоматически сохраняются для чтения офлайн."),
                        ("Организуйте длинное чтение", "Premium расширяет лимиты, добавляет папки закладок, редактирование заметок, синхронизацию через iCloud Drive и офлайн-снимки подходящих статей."),
                    ],
                ),
            ],
            "guide_items": [
                ("Хочу просматривать без конкретной статьи", "Начните с Главной, выберите филиал и откройте маршруты архива, например SCP, SCP-INT, Stories или Others. Каталог позволяет двигаться по сериям и блокам, видя названия, классы объектов, теги, оценки и миниатюры, если они есть."),
                ("Я знаю номер, название, тег или класс объекта", "Используйте Поиск. Все фильтры бесплатны: группа документов, филиал, теги, официальный рейтинг, длина, класс объекта, статус чтения и заметки."),
                ("Я нашёл материал, который хочу сохранить", "Сохраните его из ридера или Библиотеки как закладку, «прочитать позже», оценку, заметку или запись в папке. Так статья будет видна позже в Библиотеке без опоры на память или историю браузера."),
                ("Я остановился на середине серии", "Используйте продолжение чтения, историю Библиотеки, сохранённую позицию прокрутки и статус чтения, чтобы вернуться к тому же отчёту или отслеживать прогресс."),
            ],
        },
        "ko": {
            "overview_label": "기능 개요",
            "screens_label": "스크린샷",
            "screens_title": "흐름에 맞춘 화면",
            "workflow_label": "아카이브와 라이브러리 흐름",
            "workflow_title": "아카이브 목록에서 개인 읽기 선반으로",
            "guide_label": "사용 가이드",
            "guide_title": "상황별로 사용할 곳",
            "points_label": "기능",
            "points_title": "주요 기능",
            "hero_alt": "이어 읽기, 아카이브 경로, 검색 필터가 보이는 한국어 UI의 홈 화면",
            "pills": ["홈", "아카이브 경로", "라이브러리", "검색", "통계", "공유 카드"],
            "screens": [
                ("home", "지부 선택, 이어 읽기, 아카이브 경로, 빠른 필터가 보이는 홈 화면", "홈: 지부, 아카이브 경로, 이어 읽기"),
                ("catalog", "시리즈와 번호 블록으로 글을 찾는 SCP 카탈로그 화면", "카탈로그: 번호를 몰라도 목록에서 탐색"),
                ("library", "읽기 상태, 평점, 북마크, 저장 상태를 보여 주는 라이브러리 화면", "라이브러리: 기록, 평점, 북마크, 저장 상태"),
                ("search", "번호, 키워드, 태그, 지부, 종류, Object Class, 고급 필터가 보이는 검색 화면", "검색: 번호, 키워드, 태그, 고급 필터"),
            ],
            "workflow_cards": [
                (
                    "홈을 아카이브 지도로 사용하기",
                    [
                        ("지부 선택", "영어, 일본어, 프랑스어, 러시아어, 한국어, 스페인어, 폴란드어를 선택할 수 있습니다. 홈, 검색, 목록, 글 링크, 앱 언어가 선택한 지부의 문맥에 맞춰집니다."),
                        ("디렉터리에서 시작", "SCP 글, Tales, Canons, Canon series, GoI, Joke SCP, SCP-EX, 컬렉션, 최근 글, 가이드류를 정확한 번호를 몰라도 탐색할 수 있습니다. 모든 카탈로그에는 '읽지 않음만' 필터, 번호순·평점순 정렬, 각 지부의 평가 상위 기사를 모은 '높은 평가 기사' 렌즈가 있습니다."),
                        ("목표를 알 때는 검색", "모든 검색 기능은 무료입니다. 번호, 제목, 태그, Object Class, 본문, 메모를 찾고 지부, 문서 종류, 읽기 상태, 공식 점수, 길이, 개인 평점, 저장 상태를 조합할 수 있습니다. 최근 검색과 저장 검색도 빠르게 다시 사용할 수 있습니다."),
                    ],
                ),
                (
                    "탐색을 라이브러리 상태로 바꾸기",
                    [
                        ("글 저장", "북마크, 나중에 읽기, 평점, 메모를 사용하면 글이 단순한 페이지가 아니라 개인 읽기 선반에 남습니다."),
                        ("문맥과 함께 이어 읽기", "기록, 이어 읽기, 읽음 상태, 평점, 메모, 스크롤 위치로 같은 보고서나 시리즈에 다시 돌아갈 수 있습니다. 글은 이제 마지막 스크롤 위치에서 자동으로 다시 열리고, '나중에 읽기'에 담은 글은 자동으로 오프라인 저장됩니다."),
                        ("긴 읽기 정리", "프리미엄에서는 저장 한도 확장, 북마크 폴더, 메모 편집, iCloud Drive 동기화, 대상 글 오프라인 저장을 사용할 수 있습니다."),
                    ],
                ),
            ],
            "guide_items": [
                ("특정 글을 정하지 않고 탐색하고 싶을 때", "홈에서 지부를 선택하고 SCP, SCP-INT, Stories, Others 같은 아카이브 경로를 엽니다. 카탈로그 화면에서는 시리즈와 번호 블록으로 이동하면서 제목, Object Class, 태그, 점수, 썸네일을 보고 찾을 수 있습니다."),
                ("번호, 제목, 태그, Object Class를 알고 있을 때", "검색을 사용합니다. 문서 종류, 지부, 태그, 공식 점수, 길이, Object Class, 읽기 상태, 메모까지 모두 무료로 좁힐 수 있습니다."),
                ("나중에 다시 읽고 싶은 글을 찾았을 때", "리더나 라이브러리에서 북마크, 나중에 읽기, 평점, 메모, 폴더로 저장합니다. 나중에는 기억이나 브라우저 기록에 의존하지 않고 라이브러리에서 찾을 수 있습니다."),
                ("시리즈를 중간에 멈췄을 때", "이어 읽기, 라이브러리 기록, 저장된 스크롤 위치, 읽음 상태를 사용해 같은 보고서나 진행 상황으로 돌아갈 수 있습니다."),
            ],
        },
        "es": {
            "overview_label": "Resumen de funciones",
            "screens_label": "Capturas",
            "screens_title": "Pantallas alineadas con el flujo de lectura",
            "workflow_label": "Flujo de archivo y Biblioteca",
            "workflow_title": "De las listas del archivo a tu estantería de lectura",
            "guide_label": "Guía práctica",
            "guide_title": "Qué usar en cada momento",
            "points_label": "Qué hace",
            "points_title": "Funciones principales",
            "hero_alt": "Pantalla de inicio de SCP Docs con continuar leyendo, rutas de archivo y filtros de búsqueda",
            "pills": ["Inicio", "Rutas de archivo", "Biblioteca", "Búsqueda", "Estadísticas", "Tarjetas"],
            "screens": [
                ("home", "Pantalla de inicio con selección de rama, continuar leyendo, rutas de archivo y filtros rápidos", "Inicio: rama, rutas de archivo y continuar leyendo"),
                ("catalog", "Catálogo SCP con filas de artículos, filtros por serie y por bloque", "Catálogo: explora artículos antes de saber el número"),
                ("library", "Biblioteca con historial, estado de lectura, valoraciones, marcadores y acciones rápidas", "Biblioteca: historial, valoraciones, marcadores y estado guardado"),
                ("search", "Búsqueda por número, palabra clave, etiqueta, rama, tipo, Clase de Objeto y filtros avanzados", "Búsqueda: número, palabra clave, etiqueta y filtros avanzados"),
            ],
            "workflow_cards": [
                (
                    "Usa el Inicio como mapa del archivo",
                    [
                        ("Elige una rama", "Selecciona inglés, japonés, francés, ruso, coreano, español o polaco. El Inicio, la búsqueda, las listas, los enlaces a artículos y el idioma de la app siguen ese contexto de rama."),
                        ("Empieza por los directorios", "Recorre informes SCP, Tales, Canons, series Canon, GoI, Joke SCP, SCP-EX, colecciones, artículos recientes y guías sin necesitar primero el número exacto. Cada catálogo suma un filtro «Solo no leídos», orden por número o puntuación, y una lente «Mejor valorados» con los artículos mejor puntuados de cada rama."),
                        ("Salta cuando conoces el objetivo", "Todas las herramientas de búsqueda son gratuitas. Busca por número, título, etiqueta, Clase de Objeto, texto y nota, y combina rama, tipo de documento, estado de lectura, puntuación oficial, longitud, valoración y estado guardado. Las búsquedas recientes y guardadas se reutilizan rápidamente."),
                    ],
                ),
                (
                    "Convierte la navegación en estado de Biblioteca",
                    [
                        ("Guarda el artículo", "Márcalo como favorito, ponlo en leer más tarde, valóralo o deja una nota para que el informe deje de ser una página más del archivo."),
                        ("Reanuda con contexto", "El historial, continuar leyendo, el estado de lectura, las valoraciones, las notas y la posición de desplazamiento te ayudan a volver al mismo expediente o serie tras una pausa. Los artículos ahora se reabren automáticamente en tu última posición de desplazamiento, y los artículos de «Leer más tarde» se guardan automáticamente para leer sin conexión."),
                        ("Organiza proyectos largos", "Premium amplía los límites de guardado, añade carpetas de marcadores, permite editar notas, puede sincronizar la Biblioteca a través de tu propio iCloud Drive y guardar artículos aptos para leer sin conexión."),
                    ],
                ),
            ],
            "guide_items": [
                ("Quiero explorar sin un artículo concreto en mente", "Empieza en Inicio, elige la rama y abre rutas de archivo como SCP, SCP-INT, Stories u Others. La pantalla de catálogo permite moverse por series y bloques, con filas que muestran títulos, Clase de Objeto, etiquetas, puntuaciones y miniaturas cuando existen."),
                ("Conozco el número, el título, la etiqueta o la Clase de Objeto", "Usa Búsqueda. Puedes filtrar gratis por grupo de documentos, rama, etiquetas, puntuación oficial, longitud, Clase de Objeto, estado de lectura y notas."),
                ("Encontré algo que quiero conservar", "Guárdalo desde el lector o la Biblioteca como marcador, leer más tarde, valoración, nota o entrada de carpeta. Esas señales hacen visible el artículo más adelante desde la Biblioteca, sin depender de la memoria ni del historial del navegador."),
                ("Dejé una serie a medias", "Usa Continuar leyendo, el historial de la Biblioteca, la posición de desplazamiento guardada y el estado de lectura para volver al mismo informe o repasar lo que ya está atendido."),
            ],
        },
        "pl": {
            "overview_label": "Przegląd funkcji",
            "screens_label": "Zrzuty ekranu",
            "screens_title": "Ekrany dopasowane do sposobu czytania",
            "workflow_label": "Praca z archiwum i Biblioteką",
            "workflow_title": "Od list archiwum do osobistej półki",
            "guide_label": "Praktyczny przewodnik",
            "guide_title": "Czego użyć w danej sytuacji",
            "points_label": "Możliwości",
            "points_title": "Najważniejsze funkcje",
            "hero_alt": "Ekran główny SCP Docs z kontynuacją czytania, trasami archiwum i filtrami wyszukiwania",
            "pills": ["Start", "Trasy archiwum", "Biblioteka", "Wyszukiwanie", "Statystyki", "Karty"],
            "screens": [
                ("home", "Ekran główny z wyborem oddziału, kontynuacją czytania, trasami archiwum i szybkimi filtrami", "Start: oddział, trasy archiwum i kontynuacja czytania"),
                ("catalog", "Katalog SCP z listą artykułów oraz filtrami serii i bloków numerów", "Katalog: przeglądaj artykuły, zanim poznasz numer"),
                ("library", "Biblioteka z historią, stanem czytania, ocenami, zakładkami i szybkimi akcjami", "Biblioteka: historia, oceny, zakładki i zapisany stan"),
                ("search", "Wyszukiwanie po numerze, słowie kluczowym, tagu, oddziale, typie, Klasie Obiektu i filtrach zaawansowanych", "Wyszukiwanie: numer, słowo kluczowe, tag i filtry zaawansowane"),
            ],
            "workflow_cards": [
                (
                    "Używaj ekranu Start jako mapy archiwum",
                    [
                        ("Wybierz oddział", "Wybierz archiwum angielskie, japońskie, francuskie, rosyjskie, koreańskie, hiszpańskie lub polskie. Start, wyszukiwanie, listy, odnośniki i język aplikacji podążają za wybranym kontekstem."),
                        ("Zacznij od katalogów", "Przeglądaj raporty SCP, Opowieści, Kanony, serie kanonów, GoI, Joke SCP, SCP-EX, kolekcje, nowe artykuły i poradniki bez znajomości dokładnego numeru. Każdy katalog ma filtr „Tylko nieprzeczytane”, sortowanie po numerze lub ocenie oraz widok „Najwyżej oceniane”."),
                        ("Gdy znasz cel, przejdź do wyszukiwania", "Wszystkie narzędzia wyszukiwania są bezpłatne. Szukaj po numerze, tytule, tagu, Klasie Obiektu, tekście i notatce, a następnie łącz oddział, typ dokumentu, stan czytania, oficjalną ocenę, długość, własną ocenę i stan zapisu. Ostatnie i zapisane wyszukiwania można szybko ponowić."),
                    ],
                ),
                (
                    "Zamień przeglądanie w stan Biblioteki",
                    [
                        ("Zapisz artykuł", "Dodaj zakładkę, oznacz jako do przeczytania, oceń lub dopisz notatkę, aby raport pozostał na osobistej półce."),
                        ("Wznów z kontekstem", "Historia, kontynuacja czytania, stan przeczytania, oceny, notatki i pozycja przewijania pomagają wrócić do tych samych akt lub serii. Artykuły otwierają się w ostatniej pozycji, a pozycje „Do przeczytania” są automatycznie zapisywane offline."),
                        ("Porządkuj dłuższe projekty", "Premium zwiększa limity, dodaje foldery zakładek i edycję notatek, synchronizuje stan Biblioteki przez własny iCloud Drive oraz zapisuje odpowiednie artykuły offline."),
                    ],
                ),
            ],
            "guide_items": [
                ("Chcę przeglądać bez konkretnego artykułu", "Na ekranie Start wybierz oddział i otwórz trasę archiwum, np. SCP, SCP-INT, Stories lub Others. W katalogu można poruszać się po seriach i blokach, widząc tytuły, Klasy Obiektu, tagi, oceny i miniatury."),
                ("Znam numer, tytuł, tag lub Klasę Obiektu", "Użyj Wyszukiwania. Wszystkie filtry są bezpłatne: grupa dokumentów, oddział, tagi, oficjalna ocena, długość, Klasa Obiektu, stan czytania i notatki."),
                ("Znalazłem coś, co chcę zachować", "Zapisz artykuł w Readerze lub Bibliotece jako zakładkę, pozycję do przeczytania, ocenę, notatkę lub element folderu. Dzięki temu później odnajdziesz go bez polegania na pamięci czy historii przeglądarki."),
                ("Przerwałem serię w połowie", "Użyj Kontynuacji czytania, historii Biblioteki, zapisanej pozycji przewijania i stanu przeczytania, aby wrócić do tego samego raportu lub sprawdzić postęp."),
            ],
        },
    }
    ui = feature_copy[lang]
    spotlight = FEATURE_SPOTLIGHT_COPY[lang]
    cards[3] = (cards[3][0], spotlight["search_title"], spotlight["search_body"])
    cards[5] = (
        cards[5][0],
        spotlight["organize_title"],
        f'{spotlight["organize_body"]} {spotlight["highlight_body"]}',
    )

    workflow_cards = [(heading, [*items]) for heading, items in ui["workflow_cards"]]
    workflow_cards[0][1][0] = (
        workflow_cards[0][1][0][0],
        INDEX_STRINGS[lang]["scope_p"],
    )
    workflow_cards[0][1][2] = (
        workflow_cards[0][1][2][0],
        spotlight["search_body"],
    )
    workflow_cards[1][1][2] = (
        workflow_cards[1][1][2][0],
        f'{spotlight["organize_body"]} {spotlight["highlight_body"]}',
    )

    guide_items = [*ui["guide_items"]]
    guide_items[1] = (guide_items[1][0], spotlight["search_body"])
    guide_items[2] = (
        guide_items[2][0],
        f'{spotlight["organize_body"]} {spotlight["highlight_body"]}',
    )
    card_html = "\n".join(
        f"""          <div class="feature-card">
            <p class="section-label">{label}</p>
            <h3>{heading}</h3>
            <p>{text}</p>
          </div>"""
        for label, heading, text in cards
    )
    pill_html = "\n".join(f'              <span class="code-chip">{pill}</span>' for pill in ui["pills"])
    screen_html = "\n".join(
        f"""          <figure class="screen-frame">
            <img src="{screenshot_path(lang, kind)}" alt="{alt}" />
            <figcaption>{caption}</figcaption>
          </figure>"""
        for kind, alt, caption in ui["screens"]
    )
    workflow_html = "\n".join(
        f"""          <div class="card">
            <h3>{heading}</h3>
            <dl class="dl-flat">
{chr(10).join(f'              <dt>{term}</dt>{chr(10)}              <dd>{definition}</dd>' for term, definition in items)}
            </dl>
          </div>"""
        for heading, items in workflow_cards
    )
    guide_html = "\n".join(
        f"""            <dt>{term}</dt>
            <dd>{definition}</dd>"""
        for term, definition in guide_items
    )
    body = f"""
    <main class="main-pad">
      <section aria-labelledby="feature-title">
        <p class="section-label">{ui['overview_label']}</p>
        <h1 id="feature-title" class="section-title-lg">{h2}</h1>
        <div class="feature-hero">
          <div>
            <p class="lede">{lede}</p>
            <div class="pill-row">
{pill_html}
            </div>
          </div>
          <figure class="screen-frame screen-frame-compact">
            <img src="{screenshot_path(lang, 'home')}" alt="{ui['hero_alt']}" />
          </figure>
        </div>
      </section>

{capability_showcase(lang)}

      <section aria-labelledby="screens-title" style="margin-top:38px;">
        <p class="section-label">{ui['screens_label']}</p>
        <h2 id="screens-title" class="section-title-lg">{ui['screens_title']}</h2>
        <div class="feature-shot-grid">
{screen_html}
        </div>
      </section>

      <section aria-labelledby="archive-workflow-title" style="margin-top:38px;">
        <p class="section-label">{ui['workflow_label']}</p>
        <h2 id="archive-workflow-title" class="section-title-lg">{ui['workflow_title']}</h2>
        <div class="grid-2">
{workflow_html}
        </div>
      </section>

      <section aria-labelledby="use-cases-title" style="margin-top:38px;">
        <p class="section-label">{ui['guide_label']}</p>
        <h2 id="use-cases-title" class="section-title-lg">{ui['guide_title']}</h2>
        <div class="card">
          <dl class="dl-flat">
{guide_html}
          </dl>
        </div>
      </section>

      <section aria-labelledby="points-title" style="margin-top:38px;">
        <p class="section-label">{ui['points_label']}</p>
        <h2 id="points-title" class="section-title-lg">{ui['points_title']}</h2>
        <div class="feature-grid">
{card_html}
        </div>
      </section>

{cmp_section(lang)}

      <section style="margin-top:40px;">
        <div class="card-flat">
          <p style="margin-top:0;">{legal}</p>
          <div class="pill-row">
            <a class="pill" href="{APP_STORE_URL}" target="_blank"
              rel="noopener noreferrer">App Store</a>
            <a class="pill" href="{page_file('support', lang)}">{LANGS[lang].nav['support']}</a>
            <a class="pill" href="{page_file('privacy', lang)}">{LANGS[lang].nav['privacy']}</a>
          </div>
        </div>
      </section>
    </main>"""
    return {"title": title, "description": description, "body": body}


for code in FULL_PAGE_LANGS:
    FEATURES[code] = translated_feature(code)
for code, meta in ADDED_FEATURES_META.items():
    FEATURES[code] = dict(meta)


PRIVACY_TEXT = {
    "en": {
        "title": "Privacy Policy — SCP Docs",
        "description": "SCP Docs Privacy Policy covering on-device data, iCloud Drive sync, saved searches, notifications, ads, subscriptions, and third-party source sites.",
        "heading": "Privacy Policy",
        "updated": "Last updated: June 24, 2026",
        "sections": [
            ("1. Introduction", "This Privacy Policy describes how information is handled in the mobile application “SCP Docs” (the “App”). Please read this Policy before using the App. If you do not agree with it, please do not use the App."),
            ("2. Operator and contact", f'For privacy-related inquiries about the App, contact:<br /><a href="mailto:{CONTACT_EMAIL}">{CONTACT_EMAIL}</a><br /><a href="{X_URL}" target="_blank" rel="noopener noreferrer">X: @SCPdocs</a>'),
            ("3. Overview of information we handle", "The App retains on-device state so you can browse, organize, resume, and review articles. It also performs network communications where needed for catalogs, source pages, purchases, ads, and app links. You are not required to create an account to use the App."),
            ("4. Information stored on your device", "The App may store article URLs or normalized keys, browsing history, read status, ratings, favorites, bookmarks, read-later entries, bookmark folders, scroll progress, cached titles or thumbnails, memos, saved search conditions, saved-search match state, reading-session records, reading-stat inputs, offline article HTML snapshots, subscription state, and rewarded-ad premium expiry. This data supports history, resume reading, library views, advanced search, memos, saved searches, reading stats, offline reading, and Premium status."),
            ("5. iCloud Drive sync", "If you are signed in to iCloud Drive and the feature is available, reading state, memos, saved searches, and bookmark folders may sync through your own iCloud storage. The App operator does not operate a separate server to collect these reading records or memos."),
            ("6. Network activity and notifications", "Network activity occurs when the App downloads catalog, tag, and list data, displays article bodies from Wikidot or other external sites, checks App Store subscription status, opens external links, or loads Google AdMob ads. Saved-search notifications are generated on device after catalog data is checked; notification delivery depends on iOS notification permission."),
            ("7. Advertising (Google AdMob)", 'The App uses the Google Mobile Ads SDK (AdMob), provided by Google LLC, and may display banner, inline, native, interstitial, rewarded, and similar ads. In the course of delivering ads, identifiers and device or impression information may be transmitted to Google and advertising partners for delivery, measurement, fraud prevention, and related purposes. See <a href="https://policies.google.com/privacy" rel="noopener noreferrer">Google’s Privacy Policy</a> and <a href="https://developers.google.com/admob/ios/privacy/play-data-disclosure" rel="noopener noreferrer">Ads &amp; privacy</a>. Depending on iOS settings and your choices, personalization may be limited.'),
            ("8. Third-party sites", "Much of what you access through the App is hosted on websites operated by third parties. Their logging, cookies, analytics scripts, site rules, and privacy policies apply. We do not control how third-party sites handle information."),
            ("9. Disclosure to third parties and legal requests", "In addition to disclosures described above, such as advertising, payments, content delivery infrastructure, and diagnostics offered by OS or App Store mechanisms, we may disclose information where required by law or in response to lawful requests by courts or public authorities."),
            ("10. Security", "We endeavor to implement reasonable safeguards for the environments in which the App is built and distributed. However, security cannot be guaranteed absolutely on the Internet or mobile devices."),
            ("11. Retention", "Data stored on device or in your iCloud Drive may persist until you uninstall the App, delete data using in-app controls, remove related iCloud files, or reset the device or OS, as applicable."),
            ("12. Children", "The App is intended for general readers. If you allow a minor to use the App, please do so with appropriate parental supervision."),
            ("13. Changes to this Policy", "We may change this Policy to reflect legal requirements, App changes, or business needs. Updates will be posted on this page and, where appropriate, surfaced in the App."),
            ("14. Questions", f'Questions about this Policy: <a href="mailto:{CONTACT_EMAIL}">{CONTACT_EMAIL}</a> or <a href="{X_URL}" target="_blank" rel="noopener noreferrer">X: @SCPdocs</a>.'),
        ],
    },
    "ja": {
        "title": "プライバシーポリシー — SCP Docs",
        "description": "SCP Docs のプライバシーポリシー。端末内データ、iCloud Drive 同期、保存検索、通知、広告、購読、外部サイトについて説明します。",
        "heading": "プライバシーポリシー",
        "updated": "最終更新日: 2026年6月24日",
        "sections": [
            ("1. はじめに", "本プライバシーポリシーは、モバイルアプリ「SCP Docs」（以下「本アプリ」）における情報の取扱いを説明するものです。本アプリを利用する前に本ポリシーをご確認ください。同意できない場合は、本アプリを利用しないでください。"),
            ("2. 運営者と連絡先", f'本アプリのプライバシーに関するお問い合わせは、<br /><a href="mailto:{CONTACT_EMAIL}">{CONTACT_EMAIL}</a><br /><a href="{X_URL}" target="_blank" rel="noopener noreferrer">X: @SCPdocs</a> までご連絡ください。'),
            ("3. 取り扱う情報の概要", "本アプリは、記事を閲覧、整理、再開、振り返るために端末内の状態を保持します。また、カタログ、元サイトのページ、購入、広告、外部リンクに必要な範囲で通信を行います。利用にあたりアカウント作成は不要です。"),
            ("4. 端末に保存される情報", "本アプリは、記事URLまたは正規化キー、閲覧履歴、読了状態、評価、ブックマーク、お気に入り、後で読む、ブックマークフォルダ、スクロール位置、キャッシュされたタイトルやサムネイル、メモ、保存検索条件、保存検索の一致状態、読書セッション記録、読書統計の入力データ、オフライン保存HTML、購読状態、リワード広告による一時プレミアム期限などを保存することがあります。これらは履歴、続きから読む、書庫、高度な検索、メモ、保存検索、読書統計、オフライン読書、プレミアム状態のために利用されます。"),
            ("5. iCloud Drive 同期", "iCloud Drive にサインインしており機能が利用可能な場合、読書状態、メモ、保存検索、ブックマークフォルダは利用者自身の iCloud 領域を通じて同期されることがあります。アプリ運営者が、読書記録やメモを収集する専用サーバーを運用する設計ではありません。"),
            ("6. 通信と通知", "通信は、カタログ、タグ、一覧データの取得、Wikidot など外部サイトの記事本文表示、App Store 購読状態の確認、外部リンクの表示、Google AdMob 広告の読み込み時に発生します。保存検索の通知は、カタログデータ確認後に端末上で生成されます。通知の表示には iOS の通知許可が必要です。"),
            ("7. 広告（Google AdMob）", '本アプリは Google LLC が提供する Google Mobile Ads SDK（AdMob）を使用し、バナー、記事内、ネイティブ、インタースティシャル、リワード広告等を表示することがあります。広告配信の過程で、広告識別子、端末・表示環境に関する情報等が Google および広告パートナーに送信され、広告配信、測定、不正対策等に利用されることがあります。詳細は <a href="https://policies.google.com/privacy" rel="noopener noreferrer">Google のプライバシーポリシー</a> および <a href="https://developers.google.com/admob/ios/privacy/play-data-disclosure?hl=ja" rel="noopener noreferrer">広告におけるデータ取扱いの説明</a> を参照してください。iOS 設定や利用者の選択により、パーソナライズが制限されることがあります。'),
            ("8. 第三者サイト", "本アプリを通じてアクセスする多くのコンテンツは第三者が運営するウェブサイト上にあります。ログ、Cookie、解析スクリプト、サイト規則、プライバシーポリシーは各運営者のものが適用されます。本アプリ運営者は、第三者サイトでの情報取扱いを管理しません。"),
            ("9. 第三者提供と法令上の開示", "上記の広告、決済、コンテンツ配信基盤、OS や App Store が提供する診断等に加え、法令に基づく請求または裁判所・行政機関等の適法な要請に応じて情報を開示する場合があります。"),
            ("10. セキュリティ", "本アプリの開発・配布環境について合理的な保護措置を講じるよう努めます。ただし、インターネットやモバイル端末上の安全性を完全に保証するものではありません。"),
            ("11. 保存期間", "端末または利用者の iCloud Drive に保存されたデータは、アプリの削除、アプリ内操作による削除、関連する iCloud ファイルの削除、端末や OS のリセット等が行われるまで残る場合があります。"),
            ("12. 未成年者", "本アプリは一般読者向けです。未成年者に利用させる場合は、保護者の適切な監督のもとで利用してください。"),
            ("13. 本ポリシーの変更", "法令、アプリの変更、事業上の必要に応じて本ポリシーを変更することがあります。変更後の内容は本ページに掲載し、必要に応じてアプリ内でも案内します。"),
            ("14. お問い合わせ", f'本ポリシーに関するご質問は <a href="mailto:{CONTACT_EMAIL}">{CONTACT_EMAIL}</a> または <a href="{X_URL}" target="_blank" rel="noopener noreferrer">X: @SCPdocs</a> までご連絡ください。'),
        ],
    },
}


def translated_legal(kind: str, lang: str) -> dict[str, str]:
    if kind == "privacy" and lang in PRIVACY_TEXT:
        return PRIVACY_TEXT[lang]
    privacy = {
        "fr": {
            "title": "Politique de confidentialité — SCP Docs",
            "description": "Politique de confidentialité de SCP Docs : données sur l'appareil, synchronisation iCloud Drive, recherches enregistrées, notifications, publicités, abonnements et sites sources.",
            "heading": "Politique de confidentialité",
            "updated": "Dernière mise à jour : 24 juin 2026",
            "sections": [
                ("1. Introduction", "Cette politique explique comment les informations sont traitées dans l'application mobile « SCP Docs » (l'« App »). Veuillez la lire avant d'utiliser l'App. Si vous n'êtes pas d'accord, n'utilisez pas l'App."),
                ("2. Opérateur et contact", f'Pour toute question relative à la confidentialité :<br /><a href="mailto:{CONTACT_EMAIL}">{CONTACT_EMAIL}</a><br /><a href="{X_URL}" target="_blank" rel="noopener noreferrer">X: @SCPdocs</a>'),
                ("3. Vue d'ensemble", "L'App conserve un état sur l'appareil pour parcourir, organiser, reprendre et revoir les articles. Elle communique aussi avec le réseau lorsque c'est nécessaire pour les catalogues, pages sources, achats, publicités et liens. Aucun compte n'est requis."),
                ("4. Informations stockées sur votre appareil", "L'App peut stocker des URL ou clés normalisées d'articles, historique, état de lecture, notes, favoris, éléments à lire plus tard, dossiers de favoris, position de défilement, titres ou vignettes en cache, mémos, critères de recherche enregistrée, état des résultats, sessions de lecture, données de statistiques, HTML hors ligne, état d'abonnement et expiration Premium liée à une publicité récompensée. Ces données servent à l'historique, la reprise, la bibliothèque, la recherche avancée, les mémos, les recherches enregistrées, les statistiques, la lecture hors ligne et l'état Premium."),
                ("5. Synchronisation iCloud Drive", "Si vous êtes connecté à iCloud Drive et que la fonction est disponible, l'état de lecture, les mémos, recherches enregistrées et dossiers de favoris peuvent se synchroniser via votre propre stockage iCloud. L'opérateur de l'App n'exploite pas de serveur séparé pour collecter ces données de lecture ou mémos."),
                ("6. Réseau et notifications", "Des communications ont lieu lorsque l'App télécharge les catalogues, tags et listes, affiche des articles depuis Wikidot ou d'autres sites, vérifie l'abonnement App Store, ouvre des liens externes ou charge les publicités Google AdMob. Les notifications de recherches enregistrées sont générées sur l'appareil après vérification du catalogue et dépendent de l'autorisation iOS."),
                ("7. Publicité (Google AdMob)", "L'App utilise Google Mobile Ads SDK (AdMob), fourni par Google LLC, et peut afficher bannières, publicités intégrées, natives, interstitielles, récompensées et formats similaires. Des identifiants et informations d'appareil ou d'impression peuvent être transmis à Google et ses partenaires pour diffusion, mesure et prévention de la fraude. Voir la <a href=\"https://policies.google.com/privacy\" rel=\"noopener noreferrer\">Politique de confidentialité de Google</a> et <a href=\"https://developers.google.com/admob/ios/privacy/play-data-disclosure\" rel=\"noopener noreferrer\">Ads &amp; privacy</a>. La personnalisation peut être limitée selon les réglages iOS et vos choix."),
                ("8. Sites tiers", "Une grande partie du contenu consulté via l'App est hébergée par des sites tiers. Leurs journaux, cookies, scripts d'analyse, règles et politiques de confidentialité s'appliquent. Nous ne contrôlons pas leur traitement des informations."),
                ("9. Divulgation et demandes légales", "Outre les divulgations décrites ci-dessus, publicités, paiements, infrastructure de diffusion et diagnostics OS ou App Store, nous pouvons divulguer des informations lorsque la loi l'exige ou en réponse à une demande légale d'une autorité compétente."),
                ("10. Sécurité", "Nous nous efforçons d'appliquer des mesures raisonnables aux environnements de développement et distribution de l'App. La sécurité ne peut toutefois pas être garantie absolument sur Internet ou sur appareil mobile."),
                ("11. Conservation", "Les données stockées sur appareil ou dans votre iCloud Drive peuvent rester jusqu'à désinstallation, suppression via l'App, suppression des fichiers iCloud liés, ou réinitialisation de l'appareil ou du système."),
                ("12. Mineurs", "L'App est destinée au grand public. Si vous autorisez un mineur à l'utiliser, faites-le avec une supervision parentale appropriée."),
                ("13. Modifications", "Cette politique peut changer pour refléter la loi, les changements de l'App ou des besoins opérationnels. Les mises à jour seront publiées sur cette page et, si nécessaire, signalées dans l'App."),
                ("14. Questions", f'Questions : <a href="mailto:{CONTACT_EMAIL}">{CONTACT_EMAIL}</a> ou <a href="{X_URL}" target="_blank" rel="noopener noreferrer">X: @SCPdocs</a>.'),
            ],
        },
        "ru": {
            "title": "Политика конфиденциальности — SCP Docs",
            "description": "Политика конфиденциальности SCP Docs: данные на устройстве, синхронизация iCloud Drive, сохранённые поиски, уведомления, реклама, подписки и сторонние сайты.",
            "heading": "Политика конфиденциальности",
            "updated": "Последнее обновление: 24 июня 2026 г.",
            "sections": [
                ("1. Введение", "Эта политика описывает, как обрабатывается информация в мобильном приложении «SCP Docs» («Приложение»). Ознакомьтесь с ней перед использованием. Если вы не согласны, не используйте Приложение."),
                ("2. Оператор и контакт", f'По вопросам конфиденциальности:<br /><a href="mailto:{CONTACT_EMAIL}">{CONTACT_EMAIL}</a><br /><a href="{X_URL}" target="_blank" rel="noopener noreferrer">X: @SCPdocs</a>'),
                ("3. Обзор", "Приложение хранит состояние на устройстве, чтобы вы могли просматривать, упорядочивать, продолжать и анализировать статьи. Оно также использует сеть для каталогов, исходных страниц, покупок, рекламы и ссылок. Создание аккаунта не требуется."),
                ("4. Информация на устройстве", "Приложение может хранить URL или нормализованные ключи статей, историю, статус чтения, оценки, избранное, список «прочитать позже», папки закладок, позицию прокрутки, кэшированные названия или миниатюры, заметки, условия сохранённых поисков, состояние совпадений, записи сессий чтения, данные статистики, офлайн-HTML, состояние подписки и срок временного Premium после рекламы. Эти данные нужны для истории, продолжения чтения, библиотеки, расширенного поиска, заметок, сохранённых поисков, статистики, офлайн-чтения и Premium."),
                ("5. Синхронизация iCloud Drive", "Если вы вошли в iCloud Drive и функция доступна, состояние чтения, заметки, сохранённые поиски и папки закладок могут синхронизироваться через ваше собственное хранилище iCloud. Оператор Приложения не использует отдельный сервер для сбора этих записей или заметок."),
                ("6. Сеть и уведомления", "Сеть используется для загрузки каталогов, тегов и списков, отображения статей с Wikidot или других сайтов, проверки подписки App Store, открытия внешних ссылок и загрузки рекламы Google AdMob. Уведомления сохранённых поисков создаются на устройстве после проверки каталога и зависят от разрешения iOS."),
                ("7. Реклама (Google AdMob)", 'Приложение использует Google Mobile Ads SDK (AdMob), предоставляемый Google LLC, и может показывать баннеры, встроенную, нативную, межстраничную, вознаграждаемую рекламу и подобные форматы. Идентификаторы и сведения об устройстве или показах могут передаваться Google и рекламным партнёрам для показа, измерения и предотвращения мошенничества. См. <a href="https://policies.google.com/privacy" rel="noopener noreferrer">Политику конфиденциальности Google</a> и <a href="https://developers.google.com/admob/ios/privacy/play-data-disclosure" rel="noopener noreferrer">Ads &amp; privacy</a>. Персонализация может быть ограничена настройками iOS и вашим выбором.'),
                ("8. Сторонние сайты", "Многие материалы открываются с сайтов третьих лиц. Их журналы, cookies, аналитика, правила и политики конфиденциальности применяются независимо. Мы не контролируем их обработку данных."),
                ("9. Раскрытие и законные запросы", "Помимо описанных выше случаев, реклама, платежи, инфраструктура доставки и механизмы диагностики ОС или App Store, мы можем раскрывать информацию, если это требуется законом или законным запросом суда или государственного органа."),
                ("10. Безопасность", "Мы стараемся применять разумные меры защиты к средам разработки и распространения Приложения. Однако абсолютная безопасность в Интернете и на мобильных устройствах невозможна."),
                ("11. Хранение", "Данные на устройстве или в вашем iCloud Drive могут сохраняться до удаления Приложения, удаления через настройки Приложения, удаления связанных файлов iCloud или сброса устройства или ОС."),
                ("12. Дети", "Приложение предназначено для широкой аудитории. Если несовершеннолетний использует его, обеспечьте надлежащий родительский контроль."),
                ("13. Изменения", "Мы можем изменять эту политику из-за требований закона, изменений Приложения или операционных нужд. Обновления публикуются на этой странице и, при необходимости, отображаются в Приложении."),
                ("14. Вопросы", f'Вопросы: <a href="mailto:{CONTACT_EMAIL}">{CONTACT_EMAIL}</a> или <a href="{X_URL}" target="_blank" rel="noopener noreferrer">X: @SCPdocs</a>.'),
            ],
        },
        "ko": {
            "title": "개인정보 처리방침 — SCP Docs",
            "description": "SCP Docs 개인정보 처리방침: 기기 내 데이터, iCloud Drive 동기화, 저장 검색, 알림, 광고, 구독, 제3자 원본 사이트에 대한 설명.",
            "heading": "개인정보 처리방침",
            "updated": "최종 업데이트: 2026년 6월 24일",
            "sections": [
                ("1. 소개", "이 개인정보 처리방침은 모바일 애플리케이션 “SCP Docs”(이하 “앱”)에서 정보가 어떻게 처리되는지 설명합니다. 앱을 사용하기 전에 이 방침을 읽어 주세요. 동의하지 않는 경우 앱을 사용하지 마세요."),
                ("2. 운영자 및 연락처", f'앱의 개인정보 관련 문의:<br /><a href="mailto:{CONTACT_EMAIL}">{CONTACT_EMAIL}</a><br /><a href="{X_URL}" target="_blank" rel="noopener noreferrer">X: @SCPdocs</a>'),
                ("3. 처리하는 정보의 개요", "앱은 글을 탐색, 정리, 이어 읽기, 되돌아보기 위해 기기 내 상태를 저장합니다. 또한 카탈로그, 원본 페이지, 구매, 광고, 외부 링크에 필요한 경우 네트워크 통신을 수행합니다. 앱 사용에 계정 생성은 필요하지 않습니다."),
                ("4. 기기에 저장되는 정보", "앱은 글 URL 또는 정규화된 키, 열람 기록, 읽음 상태, 평가, 즐겨찾기, 북마크, 나중에 읽기, 북마크 폴더, 스크롤 위치, 캐시된 제목 또는 썸네일, 메모, 저장 검색 조건, 저장 검색 일치 상태, 읽기 세션 기록, 읽기 통계 입력 데이터, 오프라인 글 HTML, 구독 상태, 리워드 광고 임시 프리미엄 만료 정보를 저장할 수 있습니다. 이 데이터는 기록, 이어 읽기, 라이브러리, 고급 검색, 메모, 저장 검색, 읽기 통계, 오프라인 읽기, 프리미엄 상태에 사용됩니다."),
                ("5. iCloud Drive 동기화", "iCloud Drive에 로그인되어 있고 기능을 사용할 수 있는 경우 읽기 상태, 메모, 저장 검색, 북마크 폴더가 사용자의 iCloud 저장 공간을 통해 동기화될 수 있습니다. 앱 운영자는 이러한 읽기 기록이나 메모를 수집하기 위한 별도 서버를 운영하지 않습니다."),
                ("6. 네트워크 활동 및 알림", "앱은 카탈로그, 태그, 목록 데이터를 다운로드할 때, Wikidot 등 외부 사이트의 글 본문을 표시할 때, App Store 구독 상태를 확인할 때, 외부 링크를 열 때, Google AdMob 광고를 로드할 때 네트워크를 사용합니다. 저장 검색 알림은 카탈로그 확인 후 기기에서 생성되며, iOS 알림 권한에 따라 표시됩니다."),
                ("7. 광고(Google AdMob)", '앱은 Google LLC가 제공하는 Google Mobile Ads SDK(AdMob)를 사용하며 배너, 인라인, 네이티브, 전면, 리워드 및 유사한 광고 형식을 표시할 수 있습니다. 광고 제공 과정에서 식별자와 기기 또는 노출 관련 정보가 Google 및 광고 파트너에게 전송되어 광고 제공, 측정, 부정행위 방지 등에 사용될 수 있습니다. 자세한 내용은 <a href="https://policies.google.com/privacy" rel="noopener noreferrer">Google 개인정보처리방침</a> 및 <a href="https://developers.google.com/admob/ios/privacy/play-data-disclosure" rel="noopener noreferrer">Ads &amp; privacy</a>를 참조하세요. iOS 설정과 사용자의 선택에 따라 개인화가 제한될 수 있습니다.'),
                ("8. 제3자 사이트", "앱을 통해 접근하는 많은 콘텐츠는 제3자가 운영하는 웹사이트에 호스팅됩니다. 해당 사이트의 로그, 쿠키, 분석 스크립트, 사이트 규칙, 개인정보 처리방침이 적용됩니다. 우리는 제3자 사이트의 정보 처리를 통제하지 않습니다."),
                ("9. 제3자 제공 및 법적 요청", "위에서 설명한 광고, 결제, 콘텐츠 제공 인프라, OS 또는 App Store 진단 메커니즘 외에도, 법률상 요구되거나 법원 또는 공공기관의 적법한 요청이 있는 경우 정보를 공개할 수 있습니다."),
                ("10. 보안", "앱이 개발 및 배포되는 환경에 합리적인 보호 조치를 적용하기 위해 노력합니다. 다만 인터넷 또는 모바일 기기에서의 보안을 절대적으로 보장할 수는 없습니다."),
                ("11. 보관", "기기 또는 사용자의 iCloud Drive에 저장된 데이터는 앱 삭제, 앱 내 삭제 기능 사용, 관련 iCloud 파일 삭제, 기기 또는 OS 재설정 전까지 남아 있을 수 있습니다."),
                ("12. 아동", "앱은 일반 독자를 대상으로 합니다. 미성년자가 앱을 사용하는 경우 보호자의 적절한 감독하에 사용하도록 해 주세요."),
                ("13. 방침 변경", "법적 요구, 앱 변경, 운영상 필요에 따라 이 방침을 변경할 수 있습니다. 변경 사항은 이 페이지에 게시되며 필요한 경우 앱 내에서도 안내됩니다."),
                ("14. 문의", f'이 방침에 관한 문의: <a href="mailto:{CONTACT_EMAIL}">{CONTACT_EMAIL}</a> 또는 <a href="{X_URL}" target="_blank" rel="noopener noreferrer">X: @SCPdocs</a>.'),
            ],
        },
        "es": {
            "title": "Política de privacidad — SCP Docs",
            "description": "Política de privacidad de SCP Docs: datos en el dispositivo, sincronización con iCloud Drive, búsquedas guardadas, notificaciones, anuncios, suscripciones y sitios de origen de terceros.",
            "heading": "Política de privacidad",
            "updated": "Última actualización: 24 de junio de 2026",
            "sections": [
                ("1. Introducción", "Esta Política de privacidad describe cómo se trata la información en la aplicación móvil «SCP Docs» (la «App»). Lee esta Política antes de usar la App. Si no estás de acuerdo con ella, no utilices la App."),
                ("2. Operador y contacto", f'Para consultas de privacidad sobre la App:<br /><a href="mailto:{CONTACT_EMAIL}">{CONTACT_EMAIL}</a><br /><a href="{X_URL}" target="_blank" rel="noopener noreferrer">X: @SCPdocs</a>'),
                ("3. Resumen de la información que tratamos", "La App conserva un estado en el dispositivo para que puedas explorar, organizar, reanudar y repasar artículos. También realiza comunicaciones de red cuando es necesario para catálogos, páginas de origen, compras, anuncios y enlaces. No es necesario crear una cuenta para usar la App."),
                ("4. Información almacenada en tu dispositivo", "La App puede almacenar URL o claves normalizadas de artículos, historial de navegación, estado de lectura, valoraciones, favoritos, marcadores, entradas de leer más tarde, carpetas de marcadores, posición de desplazamiento, títulos o miniaturas en caché, notas, condiciones de búsqueda guardadas, estado de coincidencias, registros de sesiones de lectura, datos de estadísticas de lectura, instantáneas HTML sin conexión, estado de suscripción y caducidad del Premium temporal por anuncio con recompensa. Estos datos sirven para el historial, la reanudación, la biblioteca, la búsqueda avanzada, las notas, las búsquedas guardadas, las estadísticas, la lectura sin conexión y el estado Premium."),
                ("5. Sincronización con iCloud Drive", "Si has iniciado sesión en iCloud Drive y la función está disponible, el estado de lectura, las notas, las búsquedas guardadas y las carpetas de marcadores pueden sincronizarse a través de tu propio almacenamiento de iCloud. El operador de la App no gestiona un servidor separado para recopilar estos registros de lectura o notas."),
                ("6. Actividad de red y notificaciones", "La actividad de red se produce cuando la App descarga datos de catálogo, etiquetas y listas, muestra el cuerpo de artículos desde Wikidot u otros sitios externos, comprueba el estado de la suscripción del App Store, abre enlaces externos o carga anuncios de Google AdMob. Las notificaciones de búsquedas guardadas se generan en el dispositivo tras comprobar los datos del catálogo; su entrega depende del permiso de notificaciones de iOS."),
                ("7. Publicidad (Google AdMob)", 'La App utiliza el Google Mobile Ads SDK (AdMob), proporcionado por Google LLC, y puede mostrar anuncios de tipo banner, integrados, nativos, intersticiales, con recompensa y formatos similares. Durante la entrega de anuncios, pueden transmitirse identificadores e información del dispositivo o de impresiones a Google y a socios publicitarios con fines de entrega, medición, prevención del fraude y similares. Consulta la <a href="https://policies.google.com/privacy" rel="noopener noreferrer">Política de privacidad de Google</a> y <a href="https://developers.google.com/admob/ios/privacy/play-data-disclosure" rel="noopener noreferrer">Ads &amp; privacy</a>. Según los ajustes de iOS y tus decisiones, la personalización puede estar limitada.'),
                ("8. Sitios de terceros", "Gran parte del contenido al que accedes a través de la App está alojado en sitios web operados por terceros. Se aplican sus registros, cookies, scripts de análisis, reglas del sitio y políticas de privacidad. No controlamos cómo los sitios de terceros tratan la información."),
                ("9. Divulgación a terceros y requerimientos legales", "Además de las divulgaciones descritas anteriormente, como publicidad, pagos, infraestructura de entrega de contenido y diagnósticos ofrecidos por el sistema operativo o el App Store, podemos divulgar información cuando lo exija la ley o en respuesta a requerimientos legítimos de tribunales o autoridades públicas."),
                ("10. Seguridad", "Nos esforzamos por aplicar salvaguardas razonables a los entornos en los que se desarrolla y distribuye la App. Sin embargo, la seguridad no puede garantizarse de forma absoluta en Internet ni en dispositivos móviles."),
                ("11. Conservación", "Los datos almacenados en el dispositivo o en tu iCloud Drive pueden conservarse hasta que desinstales la App, elimines datos con los controles de la App, elimines los archivos de iCloud relacionados o restablezcas el dispositivo o el sistema, según corresponda."),
                ("12. Menores", "La App está destinada a lectores en general. Si permites que un menor use la App, hazlo con la supervisión parental adecuada."),
                ("13. Cambios en esta Política", "Podemos modificar esta Política para reflejar requisitos legales, cambios en la App o necesidades operativas. Las actualizaciones se publicarán en esta página y, cuando proceda, se mostrarán en la App."),
                ("14. Preguntas", f'Preguntas sobre esta Política: <a href="mailto:{CONTACT_EMAIL}">{CONTACT_EMAIL}</a> o <a href="{X_URL}" target="_blank" rel="noopener noreferrer">X: @SCPdocs</a>.'),
            ],
        },
    }
    return privacy[lang]


for code in ["fr", "ru", "ko", "es"]:
    PRIVACY_TEXT[code] = translated_legal("privacy", code)


PRIVACY_TEXT["pl"] = {
    "title": "Polityka prywatności — SCP Docs",
    "description": "Polityka prywatności SCP Docs dotycząca danych na urządzeniu, synchronizacji iCloud Drive, zapisanych wyszukiwań, powiadomień, reklam, subskrypcji i zewnętrznych stron źródłowych.",
    "heading": "Polityka prywatności",
    "updated": "Ostatnia aktualizacja: 14 lipca 2026 r.",
    "sections": [
        ("1. Wprowadzenie", "Niniejsza Polityka prywatności opisuje sposób przetwarzania informacji w aplikacji mobilnej „SCP Docs” („Aplikacja”). Przeczytaj ją przed rozpoczęciem korzystania z Aplikacji. Jeśli nie zgadzasz się z jej treścią, nie korzystaj z Aplikacji."),
        ("2. Operator i kontakt", f'W sprawach dotyczących prywatności w Aplikacji skontaktuj się przez:<br /><a href="mailto:{CONTACT_EMAIL}">{CONTACT_EMAIL}</a><br /><a href="{X_URL}" target="_blank" rel="noopener noreferrer">X: @SCPdocs</a>'),
        ("3. Zakres przetwarzanych informacji", "Aplikacja przechowuje na urządzeniu stan potrzebny do przeglądania, porządkowania, wznawiania i analizowania artykułów. Łączy się również z siecią, gdy jest to potrzebne do obsługi katalogów, stron źródłowych, zakupów, reklam i odnośników. Korzystanie z Aplikacji nie wymaga tworzenia konta."),
        ("4. Informacje przechowywane na urządzeniu", "Aplikacja może przechowywać adresy URL lub znormalizowane klucze artykułów, historię przeglądania, stan przeczytania, oceny, ulubione, zakładki, listę do przeczytania, foldery zakładek, pozycję przewijania, tytuły lub miniatury w pamięci podręcznej, notatki, warunki zapisanych wyszukiwań, stan ich wyników, rejestry sesji czytania, dane do statystyk, kopie HTML offline, stan subskrypcji oraz termin ważności tymczasowego Premium przyznanego za reklamę. Dane te obsługują historię, kontynuację czytania, Bibliotekę, wyszukiwanie zaawansowane, notatki, zapisane wyszukiwania, statystyki, czytanie offline i stan Premium."),
        ("5. Synchronizacja z iCloud Drive", "Jeśli użytkownik jest zalogowany do iCloud Drive i funkcja jest dostępna, stan czytania, notatki, zapisane wyszukiwania i foldery zakładek mogą synchronizować się przez jego własną przestrzeń iCloud. Operator Aplikacji nie prowadzi odrębnego serwera zbierającego te informacje o czytaniu ani notatki."),
        ("6. Aktywność sieciowa i powiadomienia", "Aplikacja korzysta z sieci podczas pobierania katalogów, tagów i list, wyświetlania treści z Wikidot lub innych stron zewnętrznych, sprawdzania stanu subskrypcji w App Store, otwierania odnośników oraz ładowania reklam Google AdMob. Powiadomienia zapisanych wyszukiwań są tworzone na urządzeniu po sprawdzeniu danych katalogowych; ich wyświetlanie zależy od zgody na powiadomienia w iOS."),
        ("7. Reklamy (Google AdMob)", 'Aplikacja korzysta z Google Mobile Ads SDK (AdMob) dostarczanego przez Google LLC i może wyświetlać banery, reklamy w treści, natywne, pełnoekranowe, z nagrodą oraz podobne formaty. Przy dostarczaniu reklam identyfikatory oraz informacje o urządzeniu lub wyświetleniach mogą być przekazywane Google i partnerom reklamowym w celu emisji, pomiaru, zapobiegania nadużyciom i w celach powiązanych. Zobacz <a href="https://policies.google.com/privacy" rel="noopener noreferrer">Politykę prywatności Google</a> oraz <a href="https://developers.google.com/admob/ios/privacy/play-data-disclosure" rel="noopener noreferrer">Ads &amp; privacy</a>. Personalizacja może być ograniczona przez ustawienia iOS i wybory użytkownika.'),
        ("8. Strony podmiotów trzecich", "Duża część treści dostępnych przez Aplikację znajduje się na stronach prowadzonych przez podmioty trzecie. Obowiązują ich rejestry, pliki cookie, skrypty analityczne, zasady i polityki prywatności. Nie kontrolujemy sposobu przetwarzania informacji przez te strony."),
        ("9. Udostępnianie podmiotom trzecim i żądania prawne", "Poza przypadkami opisanymi powyżej, takimi jak reklamy, płatności, infrastruktura dostarczania treści i diagnostyka oferowana przez system operacyjny lub App Store, informacje mogą zostać ujawnione, jeśli wymaga tego prawo lub zgodne z prawem żądanie sądu albo organu publicznego."),
        ("10. Bezpieczeństwo", "Staramy się stosować rozsądne zabezpieczenia w środowiskach, w których Aplikacja jest tworzona i dystrybuowana. Nie można jednak zagwarantować pełnego bezpieczeństwa w Internecie ani na urządzeniach mobilnych."),
        ("11. Okres przechowywania", "Dane zapisane na urządzeniu lub w iCloud Drive użytkownika mogą pozostać do czasu odinstalowania Aplikacji, usunięcia ich za pomocą funkcji Aplikacji, usunięcia odpowiednich plików iCloud albo zresetowania urządzenia lub systemu."),
        ("12. Osoby małoletnie", "Aplikacja jest przeznaczona dla ogółu czytelników. Jeśli z Aplikacji korzysta osoba małoletnia, powinna robić to pod odpowiednim nadzorem rodzica lub opiekuna."),
        ("13. Zmiany Polityki", "Polityka może być zmieniana w celu uwzględnienia wymogów prawa, zmian w Aplikacji lub potrzeb operacyjnych. Aktualizacje zostaną opublikowane na tej stronie i, w stosownych przypadkach, przedstawione w Aplikacji."),
        ("14. Pytania", f'Pytania dotyczące tej Polityki można wysłać na <a href="mailto:{CONTACT_EMAIL}">{CONTACT_EMAIL}</a> lub przez <a href="{X_URL}" target="_blank" rel="noopener noreferrer">X: @SCPdocs</a>.'),
    ],
}

PRIVACY_TEXT.update(ADDED_PRIVACY_TEXT)


ANALYTICS_PRIVACY = {
    "en": (
        "Website analytics (Google Analytics)",
        'This website loads Google Analytics 4, provided by Google LLC, only after you choose “Allow analytics.” It measures page views, approximate country or region, device and browser category, referral source, and interactions such as search, theme selection, article links, opening SCP Docs, and App Store links. Search terms are length-limited, and text resembling an email address, URL, or phone number is not sent. Search parameters are removed from recorded page URLs. Google may receive cookies, online identifiers, and device or usage information. SCP Docs does not send app reading history, Library contents, folders, markers, or memos to website analytics. You can decline analytics or change your choice from the footer. The analytics choice is stored in your browser; if allowed, the analytics cookie is configured to expire within one year. See <a href="https://policies.google.com/privacy" rel="noopener noreferrer">Google’s Privacy Policy</a> and <a href="https://support.google.com/analytics/answer/6004245" rel="noopener noreferrer">Google Analytics data safeguards</a>.',
        "Last updated: August 31, 2026",
    ),
    "ja": (
        "ウェブサイトのアクセス解析（Google Analytics）",
        '本ウェブサイトは、利用者が「アクセス解析を許可」を選んだ場合に限り、Google LLC が提供する Google Analytics 4 を読み込みます。ページ閲覧、国・地域（概算）、端末・ブラウザの種類、参照元、検索、テーマ選択、記事リンク、SCP Docsで開く操作、App Storeリンクなどの利用状況を計測します。検索語は長さを制限し、メールアドレス、URL、電話番号とみられる入力は送信しません。計測するページURLから検索条件を除外します。GoogleにはCookie、オンライン識別子、端末・利用状況に関する情報が送信される場合があります。アプリ内の閲覧履歴、書庫、フォルダ、マーカー、メモはウェブサイトのアクセス解析へ送信しません。アクセス解析は拒否でき、フッターの「アクセス解析の設定」から選択を変更できます。選択内容はブラウザに保存され、許可した場合の解析Cookieは1年以内に期限が切れる設定です。詳細は <a href="https://policies.google.com/privacy?hl=ja" rel="noopener noreferrer">Googleのプライバシーポリシー</a> および <a href="https://support.google.com/analytics/answer/6004245?hl=ja" rel="noopener noreferrer">Google Analyticsのデータ保護</a> を参照してください。',
        "最終更新日: 2026年8月31日",
    ),
    "fr": (
        "Analyse du site (Google Analytics)",
        'Ce site charge Google Analytics 4, fourni par Google LLC, uniquement après votre accord. Il mesure les pages vues, le pays ou la région approximative, le type d’appareil et de navigateur, la provenance et les interactions avec la recherche, les thèmes, les liens d’articles, l’ouverture de SCP Docs et l’App Store. Les termes de recherche sont limités et les saisies ressemblant à une adresse e-mail, une URL ou un numéro de téléphone ne sont pas envoyées; les paramètres de recherche sont retirés des URL mesurées. L’historique de lecture, la Bibliothèque, les dossiers, les marqueurs et les notes de l’App ne sont pas transmis. Vous pouvez refuser ou modifier votre choix dans le pied de page. Le choix est stocké dans le navigateur et le cookie d’analyse autorisé expire au plus tard après un an. Voir la <a href="https://policies.google.com/privacy" rel="noopener noreferrer">Politique de confidentialité de Google</a>.',
        "Dernière mise à jour : 31 août 2026",
    ),
    "ru": (
        "Аналитика сайта (Google Analytics)",
        'Этот сайт загружает Google Analytics 4 от Google LLC только после вашего согласия. Измеряются просмотры страниц, приблизительная страна или регион, тип устройства и браузера, источник перехода, поиск, выбор тем, ссылки на статьи, открытие SCP Docs и App Store. Поисковые запросы ограничиваются по длине; данные, похожие на адрес электронной почты, URL или номер телефона, не отправляются, а параметры поиска удаляются из измеряемого URL. История чтения, Библиотека, папки, маркеры и заметки из приложения не передаются. Вы можете отказаться или изменить выбор в нижней части страницы. Выбор хранится в браузере, а разрешённый аналитический cookie действует не более одного года. См. <a href="https://policies.google.com/privacy" rel="noopener noreferrer">Политику конфиденциальности Google</a>.',
        "Последнее обновление: 31 августа 2026 г.",
    ),
    "ko": (
        "웹사이트 분석(Google Analytics)",
        '이 웹사이트는 사용자가 동의한 경우에만 Google LLC의 Google Analytics 4를 불러옵니다. 페이지 조회, 대략적인 국가·지역, 기기·브라우저 종류, 유입 경로, 검색, 테마 선택, 문서 링크, SCP Docs 열기 및 App Store 링크 사용을 측정합니다. 검색어는 길이를 제한하며 이메일 주소, URL, 전화번호로 보이는 입력은 전송하지 않고 측정 URL에서 검색 조건을 제거합니다. 앱의 읽기 기록, 라이브러리, 폴더, 마커 및 메모는 전송하지 않습니다. 거부하거나 바닥글에서 선택을 변경할 수 있습니다. 선택은 브라우저에 저장되며 허용된 분석 쿠키는 1년 이내에 만료됩니다. <a href="https://policies.google.com/privacy" rel="noopener noreferrer">Google 개인정보처리방침</a>을 확인하세요.',
        "최종 업데이트: 2026년 8월 31일",
    ),
    "es": (
        "Analítica del sitio (Google Analytics)",
        'Este sitio carga Google Analytics 4, de Google LLC, solo después de que lo permitas. Mide páginas vistas, país o región aproximados, tipo de dispositivo y navegador, procedencia e interacciones con búsquedas, temas, enlaces a artículos, apertura de SCP Docs y App Store. Los términos de búsqueda se limitan y no se envían entradas que parezcan correos electrónicos, URL o teléfonos; los parámetros de búsqueda se eliminan de las URL medidas. No se envían el historial de lectura, la Biblioteca, las carpetas, los marcadores ni las notas de la App. Puedes rechazarlo o cambiar tu elección en el pie de página. La elección se guarda en el navegador y la cookie analítica permitida caduca en un año como máximo. Consulta la <a href="https://policies.google.com/privacy" rel="noopener noreferrer">Política de privacidad de Google</a>.',
        "Última actualización: 31 de agosto de 2026",
    ),
    "pl": (
        "Analityka witryny (Google Analytics)",
        'Ta witryna ładuje Google Analytics 4 firmy Google LLC dopiero po wyrażeniu zgody. Mierzone są odsłony, przybliżony kraj lub region, typ urządzenia i przeglądarki, źródło wizyty oraz użycie wyszukiwania, motywów, odnośników do artykułów, otwierania SCP Docs i App Store. Wyszukiwane teksty są skracane; wpisy przypominające adres e-mail, URL lub numer telefonu nie są wysyłane, a parametry wyszukiwania są usuwane z mierzonych adresów. Historia czytania, Biblioteka, foldery, znaczniki i notatki z Aplikacji nie są przekazywane. Zgodę można odrzucić lub zmienić w stopce. Wybór jest zapisany w przeglądarce, a dozwolony plik cookie wygasa najpóźniej po roku. Zobacz <a href="https://policies.google.com/privacy" rel="noopener noreferrer">Politykę prywatności Google</a>.',
        "Ostatnia aktualizacja: 31 sierpnia 2026 r.",
    ),
    "cs": (
        "Analýza webu (Google Analytics)",
        'Tento web načte Google Analytics 4 od společnosti Google LLC až po vašem souhlasu. Měří zobrazení stránek, přibližnou zemi či oblast, typ zařízení a prohlížeče, zdroj návštěvy a použití vyhledávání, témat, odkazů na články, otevření SCP Docs a App Store. Hledané výrazy jsou omezeny délkou; údaje připomínající e-mail, URL nebo telefon se neodesílají a parametry vyhledávání se z měřených URL odstraňují. Historie čtení, Knihovna, složky, značky ani poznámky z aplikace se neposílají. Souhlas lze odmítnout nebo změnit v zápatí. Volba se ukládá v prohlížeči a povolený analytický soubor cookie vyprší nejpozději za rok. Viz <a href="https://policies.google.com/privacy" rel="noopener noreferrer">Zásady ochrany soukromí Google</a>.',
        "Poslední aktualizace: 31. srpna 2026",
    ),
    "de": (
        "Website-Analyse (Google Analytics)",
        'Diese Website lädt Google Analytics 4 von Google LLC erst nach deiner Zustimmung. Erfasst werden Seitenaufrufe, ungefähres Land oder Region, Geräte- und Browsertyp, Verweisquelle sowie die Nutzung von Suche, Themen, Artikellinks, „In SCP Docs öffnen“ und App-Store-Links. Suchbegriffe werden gekürzt; Eingaben, die wie E-Mail-Adresse, URL oder Telefonnummer aussehen, werden nicht gesendet, und Suchparameter werden aus der erfassten Seiten-URL entfernt. Leseverlauf, Bibliothek, Ordner, Markierungen und Notizen der App werden nicht übertragen. Du kannst ablehnen oder deine Wahl im Footer ändern. Die Wahl wird im Browser gespeichert; ein erlaubtes Analyse-Cookie läuft spätestens nach einem Jahr ab. Siehe <a href="https://policies.google.com/privacy" rel="noopener noreferrer">Datenschutzerklärung von Google</a>.',
        "Zuletzt aktualisiert: 31. August 2026",
    ),
    "id": (
        "Analitik situs (Google Analytics)",
        'Situs ini memuat Google Analytics 4 dari Google LLC hanya setelah Anda menyetujuinya. Data yang diukur mencakup tampilan halaman, perkiraan negara atau wilayah, jenis perangkat dan browser, sumber rujukan, serta penggunaan pencarian, tema, tautan artikel, buka di SCP Docs, dan App Store. Istilah pencarian dibatasi panjangnya; input yang menyerupai alamat email, URL, atau nomor telepon tidak dikirim, dan parameter pencarian dihapus dari URL yang diukur. Riwayat baca, Perpustakaan, folder, penanda, dan memo di aplikasi tidak dikirim. Anda dapat menolak atau mengubah pilihan di footer. Pilihan disimpan di browser dan cookie analitik yang diizinkan kedaluwarsa paling lama satu tahun. Lihat <a href="https://policies.google.com/privacy" rel="noopener noreferrer">Kebijakan Privasi Google</a>.',
        "Terakhir diperbarui: 31 Agustus 2026",
    ),
    "it": (
        "Analisi del sito (Google Analytics)",
        'Questo sito carica Google Analytics 4 di Google LLC solo dopo il tuo consenso. Misura visualizzazioni, paese o area approssimativa, tipo di dispositivo e browser, provenienza e uso di ricerca, temi, link agli articoli, apertura in SCP Docs e App Store. I termini di ricerca sono limitati; gli input simili a e-mail, URL o numeri di telefono non vengono inviati e i parametri di ricerca sono rimossi dagli URL misurati. Cronologia di lettura, Libreria, cartelle, marcatori e note dell’App non vengono trasmessi. Puoi rifiutare o cambiare scelta nel piè di pagina. La scelta è salvata nel browser e il cookie analitico consentito scade entro un anno. Consulta le <a href="https://policies.google.com/privacy" rel="noopener noreferrer">Norme sulla privacy di Google</a>.',
        "Ultimo aggiornamento: 31 agosto 2026",
    ),
    "pt-BR": (
        "Análise do site (Google Analytics)",
        'Este site carrega o Google Analytics 4, do Google LLC, somente após sua permissão. Ele mede visualizações, país ou região aproximados, tipo de dispositivo e navegador, origem da visita e uso da pesquisa, temas, links de artigos, abertura no SCP Docs e App Store. Os termos de busca têm tamanho limitado; entradas semelhantes a e-mail, URL ou telefone não são enviadas, e os parâmetros de pesquisa são removidos das URLs medidas. O histórico de leitura, a Biblioteca, as pastas, os marcadores e as notas do App não são enviados. Você pode recusar ou alterar sua escolha no rodapé. A escolha fica armazenada no navegador e o cookie analítico permitido expira em até um ano. Consulte a <a href="https://policies.google.com/privacy" rel="noopener noreferrer">Política de Privacidade do Google</a>.',
        "Última atualização: 31 de agosto de 2026",
    ),
    "th": (
        "การวิเคราะห์เว็บไซต์ (Google Analytics)",
        'เว็บไซต์นี้จะโหลด Google Analytics 4 ของ Google LLC หลังจากที่คุณอนุญาตเท่านั้น โดยวัดการเข้าชมหน้า ประเทศหรือภูมิภาคโดยประมาณ ประเภทอุปกรณ์และเบราว์เซอร์ แหล่งที่มา ตลอดจนการใช้การค้นหา ธีม ลิงก์บทความ การเปิด SCP Docs และ App Store คำค้นจะถูกจำกัดความยาว ข้อความที่คล้ายอีเมล URL หรือหมายเลขโทรศัพท์จะไม่ถูกส่ง และพารามิเตอร์การค้นหาจะถูกลบจาก URL ที่วัด ประวัติการอ่าน คลัง โฟลเดอร์ มาร์กเกอร์ และบันทึกในแอปจะไม่ถูกส่ง คุณปฏิเสธหรือเปลี่ยนตัวเลือกได้จากส่วนท้าย ตัวเลือกจะถูกเก็บในเบราว์เซอร์ และคุกกี้การวิเคราะห์ที่อนุญาตจะหมดอายุภายในหนึ่งปี ดู <a href="https://policies.google.com/privacy" rel="noopener noreferrer">นโยบายความเป็นส่วนตัวของ Google</a>',
        "อัปเดตล่าสุด: 31 สิงหาคม 2026",
    ),
    "tr": (
        "Site analitiği (Google Analytics)",
        'Bu site, Google LLC tarafından sağlanan Google Analytics 4’ü yalnızca izninizden sonra yükler. Sayfa görüntülemeleri, yaklaşık ülke veya bölge, cihaz ve tarayıcı türü, yönlendirme kaynağı ile arama, tema, makale bağlantıları, SCP Docs’ta açma ve App Store kullanımı ölçülür. Arama terimleri kısaltılır; e-posta, URL veya telefon numarasına benzeyen girişler gönderilmez ve arama parametreleri ölçülen URL’den çıkarılır. Uygulamadaki okuma geçmişi, Kütüphane, klasörler, işaretler ve notlar gönderilmez. Reddedebilir veya altbilgiden seçiminizi değiştirebilirsiniz. Seçim tarayıcıda saklanır ve izin verilen analiz çerezi en geç bir yıl içinde sona erer. <a href="https://policies.google.com/privacy" rel="noopener noreferrer">Google Gizlilik Politikası</a>na bakın.',
        "Son güncelleme: 31 Ağustos 2026",
    ),
    "vi": (
        "Phân tích trang web (Google Analytics)",
        'Trang web này chỉ tải Google Analytics 4 của Google LLC sau khi bạn đồng ý. Dữ liệu đo lường gồm lượt xem trang, quốc gia hoặc khu vực gần đúng, loại thiết bị và trình duyệt, nguồn truy cập, cùng việc dùng tìm kiếm, chủ đề, liên kết bài viết, mở SCP Docs và App Store. Cụm từ tìm kiếm bị giới hạn độ dài; nội dung giống địa chỉ email, URL hoặc số điện thoại sẽ không được gửi, và tham số tìm kiếm bị loại khỏi URL đo lường. Lịch sử đọc, Thư viện, thư mục, dấu và ghi chú trong ứng dụng không được gửi. Bạn có thể từ chối hoặc đổi lựa chọn ở chân trang. Lựa chọn được lưu trong trình duyệt và cookie phân tích được cho phép sẽ hết hạn trong vòng một năm. Xem <a href="https://policies.google.com/privacy" rel="noopener noreferrer">Chính sách quyền riêng tư của Google</a>.',
        "Cập nhật lần cuối: 31 tháng 8, 2026",
    ),
    "zh-Hans": (
        "网站分析（Google Analytics）",
        '本网站仅在您同意后加载 Google LLC 提供的 Google Analytics 4。分析内容包括页面浏览量、大致国家或地区、设备和浏览器类型、访问来源，以及搜索、主题选择、文章链接、在 SCP Docs 中打开和 App Store 链接的使用情况。搜索词会限制长度；类似电子邮件地址、URL 或电话号码的输入不会发送，测量的页面 URL 也会移除搜索参数。应用内的阅读记录、资料库、文件夹、标记和备忘录不会发送。您可以拒绝，并可在页脚更改选择。选择保存在浏览器中，获准使用的分析 Cookie 最迟在一年后过期。请参阅 <a href="https://policies.google.com/privacy" rel="noopener noreferrer">Google 隐私权政策</a>。',
        "最后更新：2026年8月31日",
    ),
    "zh-Hant": (
        "網站分析（Google Analytics）",
        '本網站只會在您同意後載入 Google LLC 提供的 Google Analytics 4。分析內容包括頁面瀏覽量、大致國家或地區、裝置和瀏覽器類型、造訪來源，以及搜尋、主題選擇、文章連結、在 SCP Docs 中開啟與 App Store 連結的使用情況。搜尋詞會限制長度；類似電子郵件地址、URL 或電話號碼的輸入不會傳送，測量的頁面 URL 也會移除搜尋參數。應用程式內的閱讀記錄、資料庫、資料夾、標記和備忘錄不會傳送。您可以拒絕，並可在頁尾變更選擇。選擇儲存在瀏覽器中，獲准使用的分析 Cookie 最遲於一年後到期。請參閱 <a href="https://policies.google.com/privacy" rel="noopener noreferrer">Google 隱私權政策</a>。',
        "最後更新：2026年8月31日",
    ),
}

for code, (section_title, section_text, updated) in ANALYTICS_PRIVACY.items():
    privacy = PRIVACY_TEXT[code]
    PRIVACY_TEXT[code] = {
        **privacy,
        "updated": updated,
        "sections": [*privacy["sections"], (section_title, section_text)],
    }


TERMS_TEXT = {
    "en": {
        "title": "Terms of Use — SCP Docs",
        "description": "SCP Docs Terms of Use covering source content licensing, Premium subscriptions, rewarded unlocks, third-party services, and disclaimers.",
        "heading": "Terms of Use",
        "updated": "Last updated: September 15, 2026",
        "sections": [
            ("1. Scope and acceptance", "These Terms of Use (the “Terms”) govern your use of the mobile application “SCP Docs” (the “App”). By downloading or using the App, you agree to be bound by these Terms."),
            ("2. Nature of the service", "The App provides tools for browsing and reading public creative works published on SCP Wiki and related source sites. References to names or fictional universes identify the works being accessed. Source attribution, copyright notices, and applicable license terms are provided by the referenced source pages."),
            ("3. Content and licensing", 'Much of the text and imagery accessible through the App is published by individual contributors under licenses such as Creative Commons Attribution-ShareAlike 3.0 Unported (<strong>CC BY-SA 3.0</strong>). The full <a href="https://creativecommons.org/licenses/by-sa/3.0/" rel="noopener noreferrer">license text</a> is available from Creative Commons. If you reproduce, redistribute, or modify articles or other materials, you must comply with the applicable license and each source site\'s rules. The App itself is not the licensor of third-party content.'),
            ("4. App features and personal data", "The App provides archive browsing, branch-aware search, reading state, bookmarks, read-later, ratings, memos, share cards, saved searches, reading stats, text-to-speech, offline snapshots, and related reader tools. Data handling is described in the Privacy Policy."),
            ("5. Purchases, subscriptions, and rewarded unlocks", "Premium features may be provided through auto-renewing subscriptions, other in-app purchases, or temporary rewarded-ad unlocks where available. Apple Inc. handles subscription purchase processing, billing, cancellation, refunds, and related matters through the App Store. A rewarded ad unlock, when offered, grants only temporary access and does not replace a subscription. Feature availability and limits may change with App updates or App Store review requirements."),
            ("6. Third-party services and external sites", "The App relies on App Store payment infrastructure, advertising platforms, iCloud Drive where enabled, and websites operated by third parties. Each such service is governed by its own terms and privacy policy. Source sites remain authoritative for article text, authorship, licenses, warnings, and site rules."),
            ("7. Prohibited uses", "You agree not to violate applicable law or public policy, infringe third-party rights, place an undue load on the App or related infrastructure, attempt unauthorized redistribution or decompilation, bypass purchase or advertising mechanisms, or engage in conduct the operator reasonably determines inappropriate."),
            ("8. Disclaimers and limitation of liability", "The App is provided “AS IS.” The operator makes no warranty that the App will meet your particular requirements or be available, accurate, uninterrupted, or error-free. To the maximum extent permitted by applicable law, the operator shall not be liable for damages arising from the App, except in cases of willful misconduct or gross negligence."),
            ("9. Changes to the Terms", "The operator may revise these Terms as needed. Revised Terms take effect when posted on this page or surfaced through the App, where appropriate."),
            ("10. Governing law and venue", "These Terms apply in light of applicable law and agreements with platform providers such as Apple. Disputes shall be resolved under the relevant governing law. If a specific governing law or venue must be stated, this section may be updated or supplemented."),
            ("11. Contact", f'<a href="mailto:{CONTACT_EMAIL}">{CONTACT_EMAIL}</a><br /><a href="{X_URL}" target="_blank" rel="noopener noreferrer">X: @SCPdocs</a>'),
        ],
    },
}


def make_terms(lang: str) -> dict[str, str]:
    if lang == "en":
        return TERMS_TEXT["en"]
    data = {
        "ja": (
            "利用規約 — SCP Docs",
            "SCP Docs の利用規約。元コンテンツのライセンス、プレミアム購読、リワード解放、第三者サービス、免責事項を説明します。",
            "利用規約",
            "最終更新日: 2026年9月15日",
            [
                ("1. 適用範囲と同意", "本利用規約（以下「本規約」）は、モバイルアプリ「SCP Docs」（以下「本アプリ」）の利用に適用されます。本アプリをダウンロードまたは利用することで、本規約に同意したものとみなされます。"),
                ("2. サービスの性質", "本アプリは、SCP Wikiと各提供元サイトで公開される創作作品を閲覧・読書するためのツールを提供します。名称や架空世界への言及は、アクセス対象の作品を識別するために使用します。出典、著者表示、著作権表示、適用されるライセンス条件は、参照先の各ページで確認できます。"),
                ("3. コンテンツとライセンス", '本アプリを通じてアクセスできる多くのテキストや画像は、Creative Commons Attribution-ShareAlike 3.0 Unported（<strong>CC BY-SA 3.0</strong>）等のライセンスの下で各投稿者により公開されています。<a href="https://creativecommons.org/licenses/by-sa/3.0/" rel="noopener noreferrer">ライセンス全文</a>は Creative Commons にて確認できます。記事や素材を転載、再配布、改変する場合は、該当ライセンスと各提供元サイトの規則に従う必要があります。本アプリ自体は第三者コンテンツの許諾主体ではありません。'),
                ("4. アプリ機能と個人データ", "本アプリは、書庫閲覧、支部対応検索、読書状態、ブックマーク、後で読む、評価、メモ、共有カード、保存検索、読書統計、読み上げ、オフライン保存などの読書ツールを提供します。データの取扱いはプライバシーポリシーに記載します。"),
                ("5. 購入、購読、リワード解放", "プレミアム機能は、自動更新購読、その他のアプリ内購入、または利用可能な場合のリワード広告による一時解放として提供されることがあります。購読の購入処理、請求、キャンセル、返金等は Apple Inc. が App Store を通じて取り扱います。リワード広告による解放は一時的なアクセスであり、購読の代替ではありません。機能の内容や上限は、アプリ更新や App Store 審査要件により変更される場合があります。"),
                ("6. 第三者サービスと外部サイト", "本アプリは App Store の決済基盤、広告プラットフォーム、有効な場合の iCloud Drive、第三者が運営するウェブサイトに依存します。各サービスにはそれぞれの利用規約とプライバシーポリシーが適用されます。記事本文、著者、ライセンス、警告、サイト規則については提供元サイトが正本です。"),
                ("7. 禁止事項", "利用者は、法令または公序良俗に反する行為、第三者の権利侵害、本アプリまたは関連インフラへの過度な負荷、無断再配布や逆コンパイル、購入・広告機構の回避、その他運営者が合理的に不適切と判断する行為を行ってはなりません。"),
                ("8. 免責と責任制限", "本アプリは現状有姿で提供されます。運営者は、本アプリが利用者の特定の要求を満たすこと、利用可能であること、正確であること、中断やエラーがないことを保証しません。適用法で認められる最大限の範囲で、運営者は本アプリに起因する損害について責任を負いません。ただし、運営者の故意または重過失による場合を除きます。"),
                ("9. 規約の変更", "運営者は必要に応じて本規約を改定できます。改定後の規約は、本ページに掲載された時点、または必要に応じてアプリ内で案内された時点で効力を生じます。"),
                ("10. 準拠法と管轄", "本規約は、適用法および Apple 等のプラットフォーム提供者との契約を踏まえて適用されます。紛争は関連する準拠法に従って解決されます。特定の準拠法または管轄を明示する必要がある場合、本節を更新または補足することがあります。"),
                ("11. 連絡先", f'<a href="mailto:{CONTACT_EMAIL}">{CONTACT_EMAIL}</a><br /><a href="{X_URL}" target="_blank" rel="noopener noreferrer">X: @SCPdocs</a>'),
            ],
        ),
        "fr": (
            "Conditions d'utilisation — SCP Docs",
            "Conditions d'utilisation de SCP Docs : licences des contenus sources, abonnements Premium, déverrouillages récompensés, services tiers et exclusions.",
            "Conditions d'utilisation",
            "Dernière mise à jour : 15 septembre 2026",
            [
                ("1. Portée et acceptation", "Ces Conditions régissent votre utilisation de l'application mobile « SCP Docs » (l'« App »). En téléchargeant ou utilisant l'App, vous acceptez ces Conditions."),
                ("2. Nature du service", "L'App fournit des outils pour parcourir et lire les œuvres créatives publiques publiées sur le SCP Wiki et les sites sources associés. Les noms et univers fictifs identifient les œuvres consultées. Les sources, auteurs, mentions de copyright et licences applicables sont indiqués sur les pages sources."),
                ("3. Contenu et licences", "Une grande partie des textes et images accessibles via l'App est publiée par des contributeurs sous des licences comme Creative Commons Attribution-ShareAlike 3.0 Unported (<strong>CC BY-SA 3.0</strong>). Le <a href=\"https://creativecommons.org/licenses/by-sa/3.0/\" rel=\"noopener noreferrer\">texte complet de la licence</a> est disponible chez Creative Commons. Toute reproduction, redistribution ou modification doit respecter la licence applicable et les règles du site source. L'App elle-même n'est pas le concédant des contenus tiers."),
                ("4. Fonctions de l'App et données personnelles", "L'App propose navigation d'archives, recherche par branche, état de lecture, favoris, à lire plus tard, notes, mémos, cartes de partage, recherches enregistrées, statistiques, synthèse vocale, instantanés hors ligne et outils associés. Le traitement des données est décrit dans la Politique de confidentialité."),
                ("5. Achats, abonnements et déverrouillages récompensés", "Les fonctions Premium peuvent être fournies par abonnement renouvelable, autre achat intégré ou déverrouillage temporaire via publicité récompensée lorsque disponible. Apple Inc. traite les achats, facturation, annulations, remboursements et sujets liés via l'App Store. Un déverrouillage récompensé donne seulement un accès temporaire et ne remplace pas un abonnement. Les fonctions et limites peuvent changer avec les mises à jour ou exigences de revue App Store."),
                ("6. Services tiers et sites externes", "L'App dépend de l'infrastructure de paiement App Store, de plateformes publicitaires, d'iCloud Drive lorsque activé et de sites web tiers. Chaque service est régi par ses propres conditions et politiques. Les sites sources font autorité pour texte, auteurs, licences, avertissements et règles."),
                ("7. Usages interdits", "Vous acceptez de ne pas violer la loi ou l'ordre public, porter atteinte aux droits de tiers, surcharger l'App ou l'infrastructure, redistribuer ou décompiler sans autorisation, contourner les achats ou publicités, ou adopter une conduite jugée raisonnablement inappropriée par l'opérateur."),
                ("8. Exclusions et responsabilité", "L'App est fournie « en l'état ». L'opérateur ne garantit pas qu'elle répondra à vos besoins, sera disponible, exacte, ininterrompue ou sans erreur. Dans la mesure permise par la loi, l'opérateur n'est pas responsable des dommages liés à l'App, sauf faute intentionnelle ou négligence grave."),
                ("9. Modifications", "L'opérateur peut réviser ces Conditions si nécessaire. Les Conditions révisées prennent effet lorsqu'elles sont publiées sur cette page ou signalées dans l'App lorsque approprié."),
                ("10. Loi applicable et juridiction", "Ces Conditions s'appliquent selon la loi applicable et les accords avec les plateformes comme Apple. Les litiges seront résolus selon la loi pertinente. Cette section peut être mise à jour si une loi ou juridiction précise doit être indiquée."),
                ("11. Contact", f'<a href="mailto:{CONTACT_EMAIL}">{CONTACT_EMAIL}</a><br /><a href="{X_URL}" target="_blank" rel="noopener noreferrer">X: @SCPdocs</a>'),
            ],
        ),
        "ru": (
            "Условия использования — SCP Docs",
            "Условия использования SCP Docs: лицензии исходного контента, Premium-подписки, временные рекламные разблокировки, сторонние сервисы и отказ от гарантий.",
            "Условия использования",
            "Последнее обновление: 15 сентября 2026 г.",
            [
                ("1. Область и согласие", "Эти Условия регулируют использование мобильного приложения «SCP Docs» («Приложение»). Скачивая или используя Приложение, вы соглашаетесь соблюдать эти Условия."),
                ("2. Характер сервиса", "Приложение предоставляет инструменты для просмотра и чтения общедоступных творческих работ, опубликованных в SCP Wiki и на связанных исходных сайтах. Названия и вымышленные миры используются для обозначения открываемых произведений. Источник, авторство, уведомления об авторских правах и применимые лицензии указаны на исходных страницах."),
                ("3. Контент и лицензии", 'Многие тексты и изображения, доступные через Приложение, опубликованы авторами по лицензиям вроде Creative Commons Attribution-ShareAlike 3.0 Unported (<strong>CC BY-SA 3.0</strong>). Полный <a href="https://creativecommons.org/licenses/by-sa/3.0/" rel="noopener noreferrer">текст лицензии</a> доступен у Creative Commons. При воспроизведении, распространении или изменении материалов необходимо соблюдать применимую лицензию и правила исходного сайта. Само Приложение не является лицензиаром стороннего контента.'),
                ("4. Функции и персональные данные", "Приложение предоставляет просмотр архивов, поиск по филиалам, состояние чтения, закладки, «прочитать позже», оценки, заметки, карточки для публикации, сохранённые поиски, статистику чтения, синтез речи, офлайн-снимки и связанные инструменты. Обработка данных описана в Политике конфиденциальности."),
                ("5. Покупки, подписки и рекламные разблокировки", "Premium-функции могут предоставляться через автопродлеваемые подписки, другие встроенные покупки или временные разблокировки за рекламный просмотр, если они доступны. Apple Inc. обрабатывает покупки, оплату, отмену, возвраты и связанные вопросы через App Store. Рекламная разблокировка даёт только временный доступ и не заменяет подписку. Доступность функций и лимиты могут меняться с обновлениями или требованиями проверки App Store."),
                ("6. Сторонние сервисы и сайты", "Приложение зависит от платёжной инфраструктуры App Store, рекламных платформ, iCloud Drive при включении и сайтов третьих лиц. Каждый сервис регулируется своими условиями и политиками. Исходные сайты остаются основным источником для текста статей, авторства, лицензий, предупреждений и правил."),
                ("7. Запрещённое использование", "Вы соглашаетесь не нарушать закон или общественный порядок, не нарушать права третьих лиц, не создавать чрезмерную нагрузку, не распространять и не декомпилировать без разрешения, не обходить покупки или рекламу и не совершать действия, которые оператор обоснованно считает неприемлемыми."),
                ("8. Отказ от гарантий и ответственность", "Приложение предоставляется «как есть». Оператор не гарантирует, что оно удовлетворит ваши требования, будет доступным, точным, непрерывным или безошибочным. В максимальной степени, допустимой законом, оператор не отвечает за ущерб, связанный с Приложением, кроме случаев умысла или грубой неосторожности."),
                ("9. Изменения", "Оператор может изменять эти Условия при необходимости. Обновлённые Условия вступают в силу после публикации на этой странице или уведомления в Приложении, где это уместно."),
                ("10. Применимое право и подсудность", "Эти Условия применяются с учётом применимого права и соглашений с платформами, такими как Apple. Споры решаются по соответствующему праву. Раздел может быть обновлён, если нужно указать конкретное право или место рассмотрения."),
                ("11. Контакт", f'<a href="mailto:{CONTACT_EMAIL}">{CONTACT_EMAIL}</a><br /><a href="{X_URL}" target="_blank" rel="noopener noreferrer">X: @SCPdocs</a>'),
            ],
        ),
        "ko": (
            "이용약관 — SCP Docs",
            "SCP Docs 이용약관: 원본 콘텐츠 라이선스, 프리미엄 구독, 리워드 임시 해제, 제3자 서비스, 면책 사항.",
            "이용약관",
            "최종 업데이트: 2026년 9월 15일",
            [
                ("1. 적용 범위 및 동의", "본 이용약관(이하 “약관”)은 모바일 애플리케이션 “SCP Docs”(이하 “앱”)의 사용에 적용됩니다. 앱을 다운로드하거나 사용하는 경우 본 약관에 동의한 것으로 간주됩니다."),
                ("2. 서비스의 성격", "앱은 SCP Wiki와 관련 원본 사이트에 공개된 창작 작품을 탐색하고 읽는 도구를 제공합니다. 명칭과 가상 세계는 열람하는 작품을 식별하기 위해 사용합니다. 출처, 저자, 저작권 고지 및 적용 라이선스는 참조하는 원본 페이지에서 확인할 수 있습니다."),
                ("3. 콘텐츠와 라이선스", '앱을 통해 접근할 수 있는 많은 텍스트와 이미지는 각 기여자가 Creative Commons Attribution-ShareAlike 3.0 Unported(<strong>CC BY-SA 3.0</strong>) 등의 라이선스로 공개한 것입니다. 전체 <a href="https://creativecommons.org/licenses/by-sa/3.0/" rel="noopener noreferrer">라이선스 문서</a>는 Creative Commons에서 확인할 수 있습니다. 글이나 자료를 복제, 재배포, 수정하는 경우 적용 라이선스와 각 원본 사이트의 규칙을 따라야 합니다. 앱 자체는 제3자 콘텐츠의 라이선스 제공자가 아닙니다.'),
                ("4. 앱 기능과 개인 데이터", "앱은 아카이브 탐색, 지부별 검색, 읽기 상태, 북마크, 나중에 읽기, 평가, 메모, 공유 카드, 저장 검색, 읽기 통계, 텍스트 음성 변환, 오프라인 스냅샷 및 관련 리더 도구를 제공합니다. 데이터 처리는 개인정보 처리방침에 설명되어 있습니다."),
                ("5. 구매, 구독, 리워드 해제", "프리미엄 기능은 자동 갱신 구독, 기타 앱 내 구매 또는 제공되는 경우 리워드 광고를 통한 임시 해제로 제공될 수 있습니다. Apple Inc.는 App Store를 통해 구독 구매 처리, 청구, 취소, 환불 및 관련 사항을 처리합니다. 리워드 광고 해제는 일시적 접근이며 구독을 대체하지 않습니다. 기능 제공 여부와 한도는 앱 업데이트 또는 App Store 심사 요구에 따라 변경될 수 있습니다."),
                ("6. 제3자 서비스 및 외부 사이트", "앱은 App Store 결제 인프라, 광고 플랫폼, 활성화된 경우 iCloud Drive, 제3자가 운영하는 웹사이트에 의존합니다. 각 서비스에는 자체 약관과 개인정보 처리방침이 적용됩니다. 글 본문, 저자, 라이선스, 경고, 사이트 규칙은 원본 사이트가 기준입니다."),
                ("7. 금지 행위", "사용자는 적용 법률 또는 공공질서를 위반하거나, 제3자의 권리를 침해하거나, 앱 또는 관련 인프라에 과도한 부하를 주거나, 무단 재배포 또는 디컴파일을 시도하거나, 구매 또는 광고 메커니즘을 우회하거나, 운영자가 합리적으로 부적절하다고 판단하는 행위를 해서는 안 됩니다."),
                ("8. 면책 및 책임 제한", "앱은 “있는 그대로” 제공됩니다. 운영자는 앱이 사용자의 특정 요구를 충족하거나, 사용 가능하거나, 정확하거나, 중단 없이 제공되거나, 오류가 없음을 보증하지 않습니다. 적용 법률이 허용하는 최대 범위에서 운영자는 앱으로 인해 발생한 손해에 대해 책임지지 않습니다. 다만 운영자의 고의 또는 중대한 과실이 있는 경우는 제외됩니다."),
                ("9. 약관 변경", "운영자는 필요에 따라 본 약관을 개정할 수 있습니다. 개정 약관은 이 페이지에 게시되거나 필요한 경우 앱 내에 표시된 때 효력이 발생합니다."),
                ("10. 준거법 및 관할", "본 약관은 적용 법률 및 Apple 등 플랫폼 제공자와의 계약을 고려하여 적용됩니다. 분쟁은 관련 준거법에 따라 해결됩니다. 특정 준거법 또는 관할을 명시해야 하는 경우 이 조항을 업데이트하거나 보완할 수 있습니다."),
                ("11. 연락처", f'<a href="mailto:{CONTACT_EMAIL}">{CONTACT_EMAIL}</a><br /><a href="{X_URL}" target="_blank" rel="noopener noreferrer">X: @SCPdocs</a>'),
            ],
        ),
        "es": (
            "Términos de uso — SCP Docs",
            "Términos de uso de SCP Docs: licencias del contenido de origen, suscripciones Premium, desbloqueos con recompensa, servicios de terceros y exenciones de responsabilidad.",
            "Términos de uso",
            "Última actualización: 15 de septiembre de 2026",
            [
                ("1. Alcance y aceptación", "Estos Términos de uso (los «Términos») rigen tu uso de la aplicación móvil «SCP Docs» (la «App»). Al descargar o usar la App, aceptas quedar vinculado por estos Términos."),
                ("2. Naturaleza del servicio", "La App ofrece herramientas para explorar y leer obras creativas públicas publicadas en SCP Wiki y los sitios de origen relacionados. Los nombres y universos ficticios identifican las obras consultadas. Las fuentes, autorías, avisos de copyright y licencias aplicables se indican en las páginas de origen."),
                ("3. Contenido y licencias", 'Gran parte del texto y las imágenes accesibles a través de la App se publica por colaboradores individuales bajo licencias como Creative Commons Attribution-ShareAlike 3.0 Unported (<strong>CC BY-SA 3.0</strong>). El <a href="https://creativecommons.org/licenses/by-sa/3.0/" rel="noopener noreferrer">texto completo de la licencia</a> está disponible en Creative Commons. Si reproduces, redistribuyes o modificas artículos u otros materiales, debes cumplir la licencia aplicable y las reglas de cada sitio de origen. La App en sí no es el licenciante del contenido de terceros.'),
                ("4. Funciones de la App y datos personales", "La App ofrece navegación por archivos, búsqueda por rama, estado de lectura, marcadores, leer más tarde, valoraciones, notas, tarjetas para compartir, búsquedas guardadas, estadísticas de lectura, lectura en voz alta, instantáneas sin conexión y herramientas de lectura relacionadas. El tratamiento de datos se describe en la Política de privacidad."),
                ("5. Compras, suscripciones y desbloqueos con recompensa", "Las funciones Premium pueden ofrecerse mediante suscripciones con renovación automática, otras compras dentro de la app o desbloqueos temporales por anuncios con recompensa cuando estén disponibles. Apple Inc. gestiona el procesamiento de compras de suscripciones, la facturación, la cancelación, los reembolsos y asuntos relacionados a través del App Store. Un desbloqueo por anuncio con recompensa, cuando se ofrece, solo otorga acceso temporal y no sustituye a una suscripción. La disponibilidad de funciones y los límites pueden cambiar con las actualizaciones de la App o los requisitos de revisión del App Store."),
                ("6. Servicios de terceros y sitios externos", "La App depende de la infraestructura de pago del App Store, plataformas publicitarias, iCloud Drive cuando está activado y sitios web operados por terceros. Cada servicio se rige por sus propios términos y su política de privacidad. Los sitios de origen siguen siendo la referencia autorizada para el texto de los artículos, la autoría, las licencias, las advertencias y las reglas del sitio."),
                ("7. Usos prohibidos", "Te comprometes a no infringir la ley aplicable ni el orden público, no vulnerar derechos de terceros, no imponer una carga indebida a la App o a la infraestructura relacionada, no intentar redistribuciones o descompilaciones no autorizadas, no eludir los mecanismos de compra o publicidad, ni realizar conductas que el operador determine razonablemente inapropiadas."),
                ("8. Exenciones y limitación de responsabilidad", "La App se proporciona «TAL CUAL». El operador no garantiza que la App satisfaga tus requisitos particulares ni que esté disponible, sea precisa, ininterrumpida o libre de errores. En la máxima medida permitida por la ley aplicable, el operador no será responsable de los daños derivados de la App, salvo en casos de dolo o negligencia grave."),
                ("9. Cambios en los Términos", "El operador puede revisar estos Términos cuando sea necesario. Los Términos revisados entran en vigor cuando se publican en esta página o se muestran a través de la App, según proceda."),
                ("10. Ley aplicable y jurisdicción", "Estos Términos se aplican a la luz de la ley aplicable y de los acuerdos con proveedores de plataforma como Apple. Las disputas se resolverán conforme a la ley aplicable correspondiente. Si es necesario indicar una ley o jurisdicción concreta, esta sección podrá actualizarse o complementarse."),
                ("11. Contacto", f'<a href="mailto:{CONTACT_EMAIL}">{CONTACT_EMAIL}</a><br /><a href="{X_URL}" target="_blank" rel="noopener noreferrer">X: @SCPdocs</a>'),
            ],
        ),
    }
    title, description, heading, updated, sections = data[lang]
    return {"title": title, "description": description, "heading": heading, "updated": updated, "sections": sections}


for code in ["ja", "fr", "ru", "ko", "es"]:
    TERMS_TEXT[code] = make_terms(code)


TERMS_TEXT["pl"] = {
    "title": "Warunki użytkowania — SCP Docs",
    "description": "Warunki użytkowania SCP Docs dotyczące licencji treści źródłowych, subskrypcji Premium, odblokowań za reklamy, usług zewnętrznych i wyłączeń odpowiedzialności.",
    "heading": "Warunki użytkowania",
    "updated": "Ostatnia aktualizacja: 15 września 2026 r.",
    "sections": [
        ("1. Zakres i akceptacja", "Niniejsze Warunki użytkowania („Warunki”) regulują korzystanie z aplikacji mobilnej „SCP Docs” („Aplikacja”). Pobierając lub używając Aplikacji, użytkownik zgadza się przestrzegać niniejszych Warunków."),
        ("2. Charakter usługi", "Aplikacja udostępnia narzędzia do przeglądania i czytania publicznych utworów publikowanych w SCP Wiki oraz powiązanych witrynach źródłowych. Nazwy i fikcyjne uniwersa identyfikują otwierane utwory. Źródło, autorstwo, informacje o prawach autorskich i właściwe licencje są podane na stronach źródłowych."),
        ("3. Treści i licencje", 'Znaczna część tekstów i obrazów dostępnych przez Aplikację jest publikowana przez poszczególnych twórców na licencjach takich jak Creative Commons Attribution-ShareAlike 3.0 Unported (<strong>CC BY-SA 3.0</strong>). Pełny <a href="https://creativecommons.org/licenses/by-sa/3.0/" rel="noopener noreferrer">tekst licencji</a> jest dostępny w Creative Commons. Powielanie, rozpowszechnianie lub modyfikowanie artykułów i innych materiałów wymaga przestrzegania właściwej licencji oraz zasad strony źródłowej. Sama Aplikacja nie jest licencjodawcą treści podmiotów trzecich.'),
        ("4. Funkcje Aplikacji i dane osobowe", "Aplikacja oferuje przeglądanie archiwów, wyszukiwanie zależne od oddziału, stan czytania, zakładki, listę do przeczytania, oceny, notatki, karty udostępniania, zapisane wyszukiwania, statystyki czytania, syntezę mowy, kopie offline i powiązane narzędzia. Sposób przetwarzania danych opisuje Polityka prywatności."),
        ("5. Zakupy, subskrypcje i odblokowania za reklamę", "Funkcje Premium mogą być udostępniane w ramach automatycznie odnawianych subskrypcji, innych zakupów w aplikacji lub tymczasowego dostępu za reklamę z nagrodą, gdy jest on dostępny. Apple Inc. obsługuje zakup subskrypcji, rozliczenia, anulowanie, zwroty i sprawy powiązane za pośrednictwem App Store. Odblokowanie za reklamę daje wyłącznie dostęp tymczasowy i nie zastępuje subskrypcji. Dostępność funkcji i limity mogą zmieniać się wraz z aktualizacjami Aplikacji lub wymogami weryfikacji App Store."),
        ("6. Usługi zewnętrzne i strony internetowe", "Aplikacja korzysta z infrastruktury płatniczej App Store, platform reklamowych, iCloud Drive, gdy jest włączony, oraz stron prowadzonych przez podmioty trzecie. Każda z tych usług podlega własnym warunkom i polityce prywatności. Strony źródłowe pozostają rozstrzygające w sprawach tekstu artykułów, autorstwa, licencji, ostrzeżeń i zasad."),
        ("7. Zabronione sposoby użycia", "Użytkownik zobowiązuje się nie naruszać prawa ani porządku publicznego, praw podmiotów trzecich, nie obciążać nadmiernie Aplikacji lub powiązanej infrastruktury, nie podejmować nieautoryzowanego rozpowszechniania ani dekompilacji, nie omijać mechanizmów zakupów lub reklam oraz nie podejmować działań, które operator zasadnie uzna za niewłaściwe."),
        ("8. Wyłączenia i ograniczenie odpowiedzialności", "Aplikacja jest dostarczana „W STANIE, W JAKIM JEST”. Operator nie gwarantuje, że spełni ona szczególne wymagania użytkownika ani że będzie dostępna, dokładna, nieprzerwana lub wolna od błędów. W maksymalnym zakresie dozwolonym przez obowiązujące prawo operator nie odpowiada za szkody wynikające z korzystania z Aplikacji, z wyjątkiem działania umyślnego lub rażącego niedbalstwa."),
        ("9. Zmiany Warunków", "Operator może w razie potrzeby zmieniać niniejsze Warunki. Zmienione Warunki wchodzą w życie po opublikowaniu na tej stronie lub przedstawieniu ich w Aplikacji, gdy jest to właściwe."),
        ("10. Prawo właściwe i jurysdykcja", "Warunki stosuje się z uwzględnieniem obowiązującego prawa oraz umów z dostawcami platform, takimi jak Apple. Spory będą rozstrzygane zgodnie z odpowiednim prawem właściwym. Jeśli konieczne będzie wskazanie konkretnego prawa lub jurysdykcji, niniejsza sekcja może zostać uzupełniona lub zmieniona."),
        ("11. Kontakt", f'<a href="mailto:{CONTACT_EMAIL}">{CONTACT_EMAIL}</a><br /><a href="{X_URL}" target="_blank" rel="noopener noreferrer">X: @SCPdocs</a>'),
    ],
}


SUPPORT_TEXT = {
    "en": {
        "title": "Support — SCP Docs",
        "description": "SCP Docs support: contact, requirements, archive and Library workflow, supported branches, Premium features, offline reading, ads, iCloud sync, notifications, and source-site notes.",
        "heading": "Support",
        "contact_title": "Contact",
        "contact_copy": "Feature requests, display issues, catalog problems, and feedback are accepted by email when possible. Replies may take several days.",
        "include": "Please include your iOS version, SCP Docs app version, selected branch, and the screen or action where the issue occurred.",
        "requirements": "Requirements",
        "requirements_items": [
            ("Platform", "iPhone / iPod touch. iPad behavior depends on device and OS support."),
            ("OS", "Current App Store builds target iOS 17 and later."),
            ("Network", "Required for list refreshes, online article viewing, source-site content, purchases, ads, and saved-search checks. Offline reading only works for saved snapshots."),
            ("Source sites", "Wikidot and other source-site layout changes or maintenance may cause temporary display issues or slower loading."),
        ],
        "faq_title": "Frequently asked questions",
        "faqs": [
            ("Do I need an account or login?", "No. SCP Docs is designed for browsing without a Wikidot account. Editing articles or posting comments follows each official source site's rules."),
            ("Which branches and languages are supported?", "The app currently supports the English main archive and the Japanese, French, Russian, Korean, Spanish, and Polish branches. The app UI currently supports English, Japanese, French, Russian, Korean, Spanish, and Polish."),
            ("How should I use the archive and Library?", "Start from Home, choose a branch, then browse directory routes such as SCP reports, Tales, Canons, GoI, Joke SCPs, SCP-EX, collections, recent articles, and guides. Use Search when you know a number, title, tag, or Object Class. When you find something useful, bookmark it, mark it read-later, rate it, add a memo, or place it in a folder so it stays available from Library and continue-reading."),
            ("Lists or titles look old / cannot be fetched", "Catalog data is downloaded online and cached on your device. Check your connection, then refresh catalogs from Settings or restart the app. Some source-site changes can require a later catalog update."),
            ("What is free, and what is Premium?", "Number and title search, reading, basic library features, history, ratings, bookmarks, and read-later are available for normal use. Premium adds ad removal, advanced search, memo editing, higher save limits, offline storage, reading stats, text-to-speech, saved-search alerts, and bookmark folders with iCloud sync."),
            ("I want to read offline", "Offline saving is a Premium feature. While Premium is active, eligible saved articles can keep a local HTML snapshot. If you are offline, only articles with saved copies can be displayed; images, external resources, unsaved articles, and catalog updates still require a network connection."),
            ("I want to remove ads / I see a banner", "Ads are shown during free use, including banner, inline, native feed, interstitial, rewarded, and similar formats. While monthly Premium is active, ads are hidden. If you are not subscribed, a rewarded ad may grant temporary Premium access when available."),
            ("How do saved searches and notifications work?", "Saved searches are Premium. The app checks catalog data on device after sync and can notify you when new matching entries appear. iOS notification permission is required, and notifications are not generated by an operator-run server."),
            ("Where is my data sent?", "Reading history, progress, ratings, bookmarks, read-later, memos, reading time, folders, saved searches, offline snapshots, and rewarded-ad expiry are primarily stored on your device. If iCloud Drive is available, reading state, memos, saved searches, and bookmark folders may sync through your own iCloud storage. See the Privacy Policy for details."),
        ],
        "reference_title": "Source content remains authoritative",
        "reference_copy": "Rights, official text, author credits, warnings, and license notices are governed by each source site. SCP Docs is a reader layer that helps with navigation and personal reading state; it does not replace source-site rules.",
    },
}


for code, entry in ADDED_TERMS_TEXT.items():
    TERMS_TEXT[code] = entry


def make_support(lang: str) -> dict[str, object]:
    if lang == "en":
        return SUPPORT_TEXT["en"]
    data = {
        "ja": (
            "サポート — SCP Docs",
            "SCP Docs のサポート。連絡先、動作環境、対応支部、プレミアム機能、オフライン読書、広告、iCloud同期、通知、元サイトに関する注意。",
            "サポート",
            "連絡先",
            "機能要望、表示の問題、カタログの問題、フィードバックは、可能な範囲でメールにて受け付けています。返信には数日かかる場合があります。",
            "iOS バージョン、SCP Docs のアプリバージョン、選択中の支部、問題が発生した画面や操作を記載してください。",
            "動作環境",
            [("プラットフォーム", "iPhone / iPod touch。iPad での挙動は端末と OS の対応状況に依存します。"), ("OS", "現在の App Store 版は iOS 17 以降を対象としています。"), ("通信", "一覧更新、オンライン記事表示、元サイトコンテンツ、購入、広告、保存検索チェックに必要です。オフライン読書は保存済みスナップショットがある記事のみ利用できます。"), ("元サイト", "Wikidot など提供元サイトのレイアウト変更やメンテナンスにより、一時的に表示問題や読み込み遅延が起きる場合があります。")],
            "よくある質問",
            [("アカウントやログインは必要ですか？", "不要です。SCP Docs は Wikidot アカウントなしで閲覧できるよう設計しています。記事編集やコメント投稿は、各公式サイトの規則に従います。"), ("どの支部と言語に対応していますか？", "アプリは現在、英語本家アーカイブと日本・フランス・ロシア・韓国・スペイン・ポーランド支部に対応しています。アプリUIは英語・日本語・フランス語・ロシア語・韓国語・スペイン語・ポーランド語に対応しています。"), ("一覧やタイトルが古い、取得できない", "カタログデータはオンラインで取得し、端末にキャッシュされます。通信状態を確認し、設定からカタログを更新するか、アプリを再起動してください。元サイトの変更には後続のカタログ更新が必要な場合があります。"), ("無料機能とプレミアム機能は何が違いますか？", "番号・タイトル検索、読書、基本的な書庫機能、履歴、評価、ブックマーク、後で読むは通常利用できます。プレミアムでは広告非表示、高度な検索、メモ編集、保存上限拡張、オフライン保存、読書統計、読み上げ、保存検索通知、iCloud 同期対応のブックマークフォルダが利用できます。"), ("オフラインで読みたい", "オフライン保存はプレミアム機能です。プレミアム有効中は、対象の保存済み記事にローカル HTML スナップショットを保持できます。オフライン時に表示できるのは保存済みコピーのある記事のみで、画像、外部リソース、未保存記事、カタログ更新には通信が必要です。"), ("広告を消したい / バナーが出る", "無料利用中は、バナー、記事内、ネイティブフィード、インタースティシャル、リワード広告等が表示されます。月額プレミアム有効中は広告が非表示になります。未購読の場合でも、利用可能なときはリワード広告で一時的にプレミアムを解放できます。"), ("保存検索と通知はどう動きますか？", "保存検索はプレミアム機能です。アプリはカタログ同期後に端末上で一致を確認し、新しい該当項目がある場合に通知できます。iOS の通知許可が必要で、運営者サーバーから通知を生成する仕組みではありません。"), ("自分のデータはどこへ送られますか？", "閲覧履歴、進捗、評価、ブックマーク、後で読む、メモ、読書時間、フォルダ、保存検索、オフラインスナップショット、リワード期限は基本的に端末内に保存されます。iCloud Drive が利用可能な場合、読書状態、メモ、保存検索、ブックマークフォルダは自分の iCloud 領域を通じて同期されることがあります。詳しくはプライバシーポリシーをご覧ください。")],
            "元コンテンツが正本です",
            "権利、公式本文、著者表示、警告、ライセンス表記は各提供元サイトが正本です。SCP Docs はナビゲーションと個人の読書状態を補助するリーダー層であり、元サイトの規則を置き換えるものではありません。",
        ),
        "fr": (
            "Assistance — SCP Docs",
            "Assistance SCP Docs : contact, configuration, branches prises en charge, Premium, lecture hors ligne, publicités, iCloud, notifications et sites sources.",
            "Assistance",
            "Contact",
            "Les demandes de fonctionnalités, problèmes d'affichage, soucis de catalogue et retours sont acceptés par e-mail lorsque possible. Une réponse peut prendre plusieurs jours.",
            "Indiquez votre version iOS, la version de SCP Docs, la branche sélectionnée et l'écran ou l'action concernée.",
            "Configuration requise",
            [("Plateforme", "iPhone / iPod touch. Le comportement sur iPad dépend de l'appareil et de l'OS."), ("OS", "Les versions App Store actuelles ciblent iOS 17 et ultérieur."), ("Réseau", "Requis pour actualiser les listes, lire en ligne, charger les sites sources, achats, publicités et vérifications de recherches enregistrées. Le hors ligne fonctionne uniquement avec les instantanés sauvegardés."), ("Sites sources", "Les changements de mise en page ou maintenances de Wikidot et autres sites peuvent provoquer des problèmes temporaires ou des chargements plus lents.")],
            "Questions fréquentes",
            [("Faut-il un compte ou une connexion ?", "Non. SCP Docs est conçu pour lire sans compte Wikidot. Modifier des articles ou publier des commentaires suit les règles de chaque site source."), ("Quelles branches et langues sont prises en charge ?", "L'app prend actuellement en charge l'archive principale anglaise ainsi que les branches japonaise, française, russe, coréenne, espagnole et polonaise. L'interface de l'app prend en charge l'anglais, le japonais, le français, le russe, le coréen, l'espagnol et le polonais."), ("Les listes ou titres semblent anciens / impossible de récupérer", "Les catalogues sont téléchargés en ligne et mis en cache sur l'appareil. Vérifiez la connexion, actualisez les catalogues dans Réglages ou redémarrez l'app. Certains changements de sites sources nécessitent une mise à jour de catalogue ultérieure."), ("Qu'est-ce qui est gratuit ou Premium ?", "La recherche par numéro/titre, la lecture, les fonctions de bibliothèque de base, l'historique, les notes, favoris et éléments à lire plus tard sont utilisables normalement. Premium ajoute suppression des publicités, recherche avancée, édition des mémos, limites étendues, hors ligne, statistiques, synthèse vocale, alertes de recherches enregistrées et dossiers de favoris synchronisés via iCloud."), ("Je veux lire hors ligne", "La sauvegarde hors ligne est Premium. Pendant que Premium est actif, les articles éligibles sauvegardés peuvent conserver un instantané HTML local. Hors ligne, seuls les articles avec copie sauvegardée s'affichent ; images, ressources externes, articles non sauvegardés et mises à jour de catalogues nécessitent le réseau."), ("Je veux supprimer les publicités / je vois une bannière", "Des publicités apparaissent en usage gratuit : bannières, intégrées, natives, interstitielles, récompensées et formats similaires. Premium mensuel actif les masque. Sans abonnement, une publicité récompensée peut donner un accès Premium temporaire lorsqu'elle est disponible."), ("Comment fonctionnent recherches enregistrées et notifications ?", "Les recherches enregistrées sont Premium. L'app vérifie le catalogue sur l'appareil après synchronisation et peut notifier les nouvelles entrées correspondantes. L'autorisation iOS est requise et les notifications ne viennent pas d'un serveur de l'opérateur."), ("Où mes données sont-elles envoyées ?", "Historique, progression, notes, favoris, à lire plus tard, mémos, temps de lecture, dossiers, recherches enregistrées, instantanés hors ligne et expiration récompensée sont principalement stockés sur votre appareil. Si iCloud Drive est disponible, l'état de lecture, mémos, recherches enregistrées et dossiers peuvent se synchroniser via votre iCloud. Voir la Politique de confidentialité.")],
            "Le contenu source fait autorité",
            "Droits, texte officiel, crédits, avertissements et licences sont régis par chaque site source. SCP Docs est une couche de lecture pour la navigation et l'état personnel, sans remplacer les règles des sites sources.",
        ),
        "ru": (
            "Поддержка — SCP Docs",
            "Поддержка SCP Docs: контакты, требования, филиалы, Premium, офлайн-чтение, реклама, iCloud, уведомления и исходные сайты.",
            "Поддержка",
            "Контакт",
            "Запросы функций, проблемы отображения, каталога и отзывы по возможности принимаются по e-mail. Ответ может занять несколько дней.",
            "Укажите версию iOS, версию SCP Docs, выбранный филиал и экран или действие, где возникла проблема.",
            "Требования",
            [("Платформа", "iPhone / iPod touch. Поведение на iPad зависит от устройства и ОС."), ("OS", "Текущие сборки App Store рассчитаны на iOS 17 и новее."), ("Сеть", "Нужна для обновления списков, онлайн-чтения, исходных сайтов, покупок, рекламы и проверок сохранённых поисков. Офлайн работает только для сохранённых снимков."), ("Исходные сайты", "Изменения верстки или обслуживание Wikidot и других сайтов могут временно вызывать проблемы отображения или медленную загрузку.")],
            "Частые вопросы",
            [("Нужен ли аккаунт или вход?", "Нет. SCP Docs рассчитан на чтение без аккаунта Wikidot. Редактирование статей или комментарии подчиняются правилам исходных сайтов."), ("Какие филиалы и языки поддерживаются?", "Приложение сейчас поддерживает основной английский архив, а также японский, французский, русский, корейский, испанский и польский филиалы. Интерфейс приложения поддерживает английский, японский, французский, русский, корейский, испанский и польский языки."), ("Списки или названия старые / не загружаются", "Каталоги скачиваются онлайн и кэшируются на устройстве. Проверьте соединение, обновите каталоги в Настройках или перезапустите приложение. Изменения исходных сайтов могут требовать последующего обновления каталога."), ("Что бесплатно, а что Premium?", "Поиск по номеру и названию, чтение, базовая библиотека, история, оценки, закладки и «прочитать позже» доступны в обычном режиме. Premium добавляет скрытие рекламы, расширенный поиск, редактирование заметок, большие лимиты, офлайн, статистику, озвучивание, уведомления сохранённых поисков и папки закладок с iCloud."), ("Хочу читать офлайн", "Офлайн-сохранение — функция Premium. Пока Premium активен, подходящие сохранённые статьи могут хранить локальный HTML-снимок. Без сети отображаются только статьи с сохранёнными копиями; изображения, внешние ресурсы, несохранённые статьи и обновления каталогов требуют сеть."), ("Хочу убрать рекламу / вижу баннер", "В бесплатном режиме могут показываться баннеры, встроенная, нативная, межстраничная, вознаграждаемая и похожая реклама. Активный месячный Premium скрывает рекламу. Без подписки рекламный просмотр может временно открыть Premium, если доступен."), ("Как работают сохранённые поиски и уведомления?", "Сохранённые поиски — Premium. Приложение проверяет каталог на устройстве после синхронизации и может уведомлять о новых совпадениях. Требуется разрешение iOS; уведомления не генерируются сервером оператора."), ("Куда отправляются мои данные?", "История, прогресс, оценки, закладки, «прочитать позже», заметки, время чтения, папки, сохранённые поиски, офлайн-снимки и срок рекламного Premium в основном хранятся на устройстве. Если доступен iCloud Drive, состояние чтения, заметки, сохранённые поиски и папки могут синхронизироваться через ваш iCloud. См. Политику конфиденциальности.")],
            "Исходный контент остаётся основным источником",
            "Права, официальный текст, авторство, предупреждения и лицензии регулируются каждым исходным сайтом. SCP Docs помогает с навигацией и личным состоянием чтения, но не заменяет правила исходных сайтов.",
        ),
        "ko": (
            "지원 — SCP Docs",
            "SCP Docs 지원: 문의, 요구 사항, 지원 지부, 프리미엄 기능, 오프라인 읽기, 광고, iCloud 동기화, 알림, 원본 사이트 안내.",
            "지원",
            "문의",
            "기능 요청, 표시 문제, 카탈로그 문제, 피드백은 가능한 경우 이메일로 받습니다. 답변까지 며칠이 걸릴 수 있습니다.",
            "iOS 버전, SCP Docs 앱 버전, 선택한 지부, 문제가 발생한 화면 또는 동작을 함께 적어 주세요.",
            "요구 사항",
            [("플랫폼", "iPhone / iPod touch. iPad 동작은 기기와 OS 지원 상태에 따라 달라집니다."), ("OS", "현재 App Store 빌드는 iOS 17 이상을 대상으로 합니다."), ("네트워크", "목록 새로고침, 온라인 글 보기, 원본 사이트 콘텐츠, 구매, 광고, 저장 검색 확인에 필요합니다. 오프라인 읽기는 저장된 스냅샷이 있는 글에만 적용됩니다."), ("원본 사이트", "Wikidot 등 원본 사이트의 레이아웃 변경이나 점검으로 일시적인 표시 문제 또는 느린 로딩이 발생할 수 있습니다.")],
            "자주 묻는 질문",
            [("계정이나 로그인이 필요한가요?", "아니요. SCP Docs는 Wikidot 계정 없이 읽을 수 있도록 설계되었습니다. 글 편집이나 댓글 작성은 각 원본 사이트의 규칙을 따릅니다."), ("어떤 지부와 언어를 지원하나요?", "앱은 현재 영어 본가 아카이브와 일본어, 프랑스어, 러시아어, 한국어, 스페인어, 폴란드어 지부를 지원합니다. 앱 UI는 영어, 일본어, 프랑스어, 러시아어, 한국어, 스페인어, 폴란드어를 지원합니다."), ("목록이나 제목이 오래되었거나 가져올 수 없어요", "카탈로그 데이터는 온라인에서 다운로드되어 기기에 캐시됩니다. 연결을 확인한 뒤 설정에서 카탈로그를 새로고침하거나 앱을 다시 시작하세요. 원본 사이트 변경에는 이후 카탈로그 업데이트가 필요할 수 있습니다."), ("무료와 프리미엄은 무엇이 다른가요?", "번호·제목 검색, 읽기, 기본 라이브러리, 기록, 평가, 북마크, 나중에 읽기는 일반적으로 사용할 수 있습니다. 프리미엄은 광고 제거, 고급 검색, 메모 편집, 저장 한도 확장, 오프라인 저장, 읽기 통계, 텍스트 음성 변환, 저장 검색 알림, iCloud 동기화 북마크 폴더를 추가합니다."), ("오프라인으로 읽고 싶어요", "오프라인 저장은 프리미엄 기능입니다. 프리미엄이 활성화되어 있는 동안 저장 가능한 글은 로컬 HTML 스냅샷을 유지할 수 있습니다. 오프라인에서는 저장된 사본이 있는 글만 표시되며, 이미지, 외부 리소스, 저장하지 않은 글, 카탈로그 업데이트에는 네트워크가 필요합니다."), ("광고를 없애고 싶어요 / 배너가 보여요", "무료 사용 중에는 배너, 인라인, 네이티브 피드, 전면, 리워드 등 광고가 표시될 수 있습니다. 월간 프리미엄이 활성화되어 있으면 광고가 숨겨집니다. 구독하지 않은 경우 제공되는 리워드 광고로 임시 프리미엄을 받을 수 있습니다."), ("저장 검색과 알림은 어떻게 동작하나요?", "저장 검색은 프리미엄 기능입니다. 앱은 카탈로그 동기화 후 기기에서 일치 항목을 확인하고 새 결과가 있으면 알림을 표시할 수 있습니다. iOS 알림 권한이 필요하며, 운영자 서버가 알림을 생성하는 방식은 아닙니다."), ("내 데이터는 어디로 전송되나요?", "열람 기록, 진행률, 평가, 북마크, 나중에 읽기, 메모, 읽기 시간, 폴더, 저장 검색, 오프라인 스냅샷, 리워드 만료 정보는 주로 기기에 저장됩니다. iCloud Drive를 사용할 수 있으면 읽기 상태, 메모, 저장 검색, 북마크 폴더가 사용자의 iCloud 저장 공간을 통해 동기화될 수 있습니다. 자세한 내용은 개인정보 처리방침을 참조하세요.")],
            "원본 콘텐츠가 기준입니다",
            "권리, 공식 본문, 저자 표시, 경고, 라이선스 고지는 각 원본 사이트가 기준입니다. SCP Docs는 탐색과 개인 읽기 상태를 돕는 리더 계층이며, 원본 사이트 규칙을 대체하지 않습니다.",
        ),
        "es": (
            "Soporte — SCP Docs",
            "Soporte de SCP Docs: contacto, requisitos, ramas compatibles, funciones Premium, lectura sin conexión, anuncios, sincronización con iCloud, notificaciones y sitios de origen.",
            "Soporte",
            "Contacto",
            "Las solicitudes de funciones, los problemas de visualización, los problemas de catálogo y los comentarios se aceptan por correo electrónico cuando es posible. La respuesta puede tardar varios días.",
            "Incluye tu versión de iOS, la versión de la app SCP Docs, la rama seleccionada y la pantalla o acción donde ocurrió el problema.",
            "Requisitos",
            [("Plataforma", "iPhone / iPod touch. El comportamiento en iPad depende del dispositivo y de la compatibilidad del sistema."), ("OS", "Las versiones actuales del App Store están dirigidas a iOS 17 y posteriores."), ("Red", "Necesaria para actualizar listas, leer en línea, cargar contenido de los sitios de origen, compras, anuncios y comprobaciones de búsquedas guardadas. La lectura sin conexión solo funciona con instantáneas guardadas."), ("Sitios de origen", "Los cambios de diseño o el mantenimiento de Wikidot y otros sitios de origen pueden causar problemas de visualización temporales o cargas más lentas.")],
            "Preguntas frecuentes",
            [("¿Necesito una cuenta o iniciar sesión?", "No. SCP Docs está diseñada para leer sin cuenta de Wikidot. Editar artículos o publicar comentarios sigue las reglas de cada sitio oficial de origen."), ("¿Qué ramas e idiomas son compatibles?", "La app admite actualmente el archivo principal en inglés y las ramas japonesa, francesa, rusa, coreana, española y polaca. La interfaz de la app está disponible en inglés, japonés, francés, ruso, coreano, español y polaco."), ("Las listas o los títulos parecen antiguos / no se pueden obtener", "Los datos de catálogo se descargan en línea y se guardan en caché en tu dispositivo. Comprueba la conexión, actualiza los catálogos desde Ajustes o reinicia la app. Algunos cambios de los sitios de origen pueden requerir una actualización de catálogo posterior."), ("¿Qué es gratis y qué es Premium?", "La búsqueda por número y título, la lectura, las funciones básicas de biblioteca, el historial, las valoraciones, los marcadores y leer más tarde están disponibles en el uso normal. Premium añade eliminación de anuncios, búsqueda avanzada, edición de notas, límites de guardado más altos, almacenamiento sin conexión, estadísticas de lectura, lectura en voz alta, avisos de búsquedas guardadas y carpetas de marcadores con sincronización iCloud."), ("Quiero leer sin conexión", "El guardado sin conexión es una función Premium. Mientras Premium está activo, los artículos guardados aptos pueden conservar una instantánea HTML local. Si estás sin conexión, solo pueden mostrarse los artículos con copia guardada; las imágenes, los recursos externos, los artículos no guardados y las actualizaciones de catálogo siguen requiriendo conexión."), ("Quiero quitar los anuncios / veo un banner", "Durante el uso gratuito se muestran anuncios de tipo banner, integrados, nativos, intersticiales, con recompensa y formatos similares. Mientras el Premium mensual está activo, los anuncios se ocultan. Si no estás suscrito, un anuncio con recompensa puede otorgar acceso Premium temporal cuando esté disponible."), ("¿Cómo funcionan las búsquedas guardadas y las notificaciones?", "Las búsquedas guardadas son Premium. La app comprueba los datos de catálogo en el dispositivo tras la sincronización y puede avisarte cuando aparecen nuevas entradas coincidentes. Se requiere el permiso de notificaciones de iOS, y las notificaciones no se generan en un servidor del operador."), ("¿Adónde se envían mis datos?", "El historial de lectura, el progreso, las valoraciones, los marcadores, leer más tarde, las notas, el tiempo de lectura, las carpetas, las búsquedas guardadas, las instantáneas sin conexión y la caducidad del Premium por recompensa se almacenan principalmente en tu dispositivo. Si iCloud Drive está disponible, el estado de lectura, las notas, las búsquedas guardadas y las carpetas de marcadores pueden sincronizarse a través de tu propio almacenamiento de iCloud. Consulta la Política de privacidad para más detalles.")],
            "El contenido de origen es la referencia autorizada",
            "Los derechos, el texto oficial, los créditos de autor, las advertencias y los avisos de licencia se rigen por cada sitio de origen. SCP Docs es una capa de lectura que ayuda con la navegación y el estado personal de lectura; no sustituye las reglas de los sitios de origen.",
        ),
    }
    (
        title,
        description,
        heading,
        contact_title,
        contact_copy,
        include,
        requirements,
        requirements_items,
        faq_title,
        faqs,
        reference_title,
        reference_copy,
    ) = data[lang]
    support_descriptions = {
        "ja": "SCP Docs のサポート。連絡先、動作環境、書庫とライブラリの使い方、対応支部、プレミアム機能、オフライン読書、広告、iCloud同期、通知、元サイトに関する注意。",
        "fr": "Assistance SCP Docs : contact, configuration, flux archive et bibliothèque, branches prises en charge, Premium, lecture hors ligne, publicités, iCloud, notifications et sites sources.",
        "ru": "Поддержка SCP Docs: контакты, требования, архив и Библиотека, филиалы, Premium, офлайн-чтение, реклама, iCloud, уведомления и исходные сайты.",
        "ko": "SCP Docs 지원: 문의, 요구 사항, 아카이브와 라이브러리 사용법, 지원 지부, 프리미엄 기능, 오프라인 읽기, 광고, iCloud 동기화, 알림, 원본 사이트 안내.",
        "es": "Soporte de SCP Docs: contacto, requisitos, flujo de archivo y Biblioteca, ramas compatibles, funciones Premium, lectura sin conexión, anuncios, sincronización con iCloud, notificaciones y sitios de origen.",
    }
    archive_faq = {
        "ja": ("書庫とライブラリはどう使い分けますか？", "まずホームで支部を選び、SCP記事、Tales、Canons、GoI、Joke SCP、SCP-EX、コレクション、新着記事、ガイドなどの書庫ルートから探します。目的の記事が分かっている場合は検索を使います。見つけた記事はブックマーク、後で読む、評価、メモ、フォルダに保存すると、あとからライブラリや続きから読むで戻れます。"),
        "fr": ("Comment utiliser les archives et la Bibliothèque ?", "Commencez sur Accueil, choisissez une branche, puis parcourez les routes d'archive : SCP, Tales, Canons, GoI, Joke SCP, SCP-EX, collections, articles récents et guides. Si vous savez quoi chercher, utilisez Recherche. Quand un article compte, ajoutez favori, à lire plus tard, note, mémo ou dossier pour le retrouver dans la Bibliothèque et la reprise de lecture."),
        "ru": ("Как использовать архив и Библиотеку?", "Начните с Главной, выберите филиал и просматривайте маршруты архива: SCP, Tales, Canons, GoI, Joke SCP, SCP-EX, коллекции, недавние статьи и руководства. Если цель известна, используйте Поиск. Когда материал важен, сохраните его как закладку, «прочитать позже», оценку, заметку или запись в папке, чтобы вернуться через Библиотеку и продолжение чтения."),
        "ko": ("아카이브와 라이브러리는 어떻게 나눠 쓰나요?", "먼저 홈에서 지부를 선택하고 SCP 글, Tales, Canons, GoI, Joke SCP, SCP-EX, 컬렉션, 최근 글, 가이드 같은 아카이브 경로에서 찾습니다. 찾을 대상이 분명하면 검색을 사용합니다. 중요한 글은 북마크, 나중에 읽기, 평점, 메모, 폴더로 저장하면 나중에 라이브러리와 이어 읽기에서 다시 돌아갈 수 있습니다."),
        "es": ("¿Cómo debo usar el archivo y la Biblioteca?", "Empieza en Inicio, elige una rama y recorre rutas de directorio como informes SCP, Tales, Canons, GoI, Joke SCP, SCP-EX, colecciones, artículos recientes y guías. Usa Búsqueda cuando conozcas un número, título, etiqueta o Clase de Objeto. Cuando encuentres algo útil, márcalo como favorito, ponlo en leer más tarde, valóralo, añade una nota o colócalo en una carpeta para que siga disponible desde la Biblioteca y continuar leyendo."),
    }
    faqs = list(faqs)
    faqs.insert(2, archive_faq[lang])
    return {
        "title": title,
        "description": support_descriptions[lang],
        "heading": heading,
        "contact_title": contact_title,
        "contact_copy": contact_copy,
        "include": include,
        "requirements": requirements,
        "requirements_items": requirements_items,
        "faq_title": faq_title,
        "faqs": faqs,
        "reference_title": reference_title,
        "reference_copy": reference_copy,
    }


for code in ["ja", "fr", "ru", "ko", "es"]:
    SUPPORT_TEXT[code] = make_support(code)


SUPPORT_TEXT["pl"] = {
    "title": "Wsparcie — SCP Docs",
    "description": "Wsparcie SCP Docs: kontakt, wymagania, korzystanie z archiwum i Biblioteki, obsługiwane oddziały, Premium, tryb offline, reklamy, iCloud, powiadomienia i strony źródłowe.",
    "heading": "Wsparcie",
    "contact_title": "Kontakt",
    "contact_copy": "Propozycje funkcji, problemy z wyświetlaniem lub katalogiem i inne uwagi można w miarę możliwości przesyłać pocztą e-mail. Odpowiedź może potrwać kilka dni.",
    "include": "Podaj wersję iOS, wersję aplikacji SCP Docs, wybrany oddział oraz ekran lub czynność, podczas której wystąpił problem.",
    "requirements": "Wymagania",
    "requirements_items": [
        ("Platforma", "iPhone / iPod touch. Działanie na iPadzie zależy od urządzenia i obsługi systemu."),
        ("OS", "Aktualne wersje w App Store wymagają iOS 17 lub nowszego."),
        ("Sieć", "Wymagana do odświeżania list, czytania online, pobierania treści źródłowych, zakupów, reklam i sprawdzania zapisanych wyszukiwań. Czytanie offline działa tylko dla zapisanych kopii."),
        ("Strony źródłowe", "Zmiany układu lub prace techniczne w Wikidot i innych stronach źródłowych mogą tymczasowo powodować problemy z wyświetlaniem albo wolniejsze ładowanie."),
    ],
    "faq_title": "Często zadawane pytania",
    "faqs": [
        ("Czy potrzebuję konta lub logowania?", "Nie. SCP Docs pozwala czytać bez konta Wikidot. Edycja artykułów i publikowanie komentarzy podlegają zasadom poszczególnych stron źródłowych."),
        ("Które oddziały i języki są obsługiwane?", "Aplikacja obsługuje główne archiwum angielskie oraz oddziały japoński, francuski, rosyjski, koreański, hiszpański i polski. Interfejs jest dostępny po angielsku, japońsku, francusku, rosyjsku, koreańsku, hiszpańsku i polsku."),
        ("Jak korzystać z archiwum i Biblioteki?", "Na ekranie Start wybierz oddział, a następnie przeglądaj katalogi raportów SCP, Opowieści, Kanonów, GoI, Joke SCP, SCP-EX, kolekcji, nowych artykułów i poradników. Gdy znasz numer, tytuł, tag lub Klasę Obiektu, użyj Wyszukiwania. Ważny artykuł możesz dodać do zakładek lub listy do przeczytania, ocenić, opisać notatką albo umieścić w folderze, aby później wrócić do niego z Biblioteki lub Kontynuacji czytania."),
        ("Listy lub tytuły są nieaktualne albo nie można ich pobrać", "Dane katalogowe są pobierane z sieci i zapisywane w pamięci podręcznej urządzenia. Sprawdź połączenie, odśwież katalogi w Ustawieniach lub uruchom aplikację ponownie. Zmiany na stronach źródłowych mogą wymagać późniejszej aktualizacji katalogu."),
        ("Co jest bezpłatne, a co wymaga Premium?", "Wyszukiwanie po numerze i tytule, czytanie, podstawowe funkcje Biblioteki, historia, oceny, zakładki i lista do przeczytania są dostępne bezpłatnie. Premium usuwa reklamy i dodaje wyszukiwanie zaawansowane, edycję notatek, wyższe limity, zapis offline, statystyki, syntezę mowy, powiadomienia zapisanych wyszukiwań oraz foldery zakładek z synchronizacją iCloud."),
        ("Chcę czytać offline", "Zapisywanie offline jest funkcją Premium. Gdy Premium jest aktywne, odpowiednie zapisane artykuły mogą przechowywać lokalną kopię HTML. Bez połączenia można wyświetlać tylko artykuły z zapisaną kopią; obrazy, zasoby zewnętrzne, niezapisane artykuły i aktualizacje katalogów nadal wymagają sieci."),
        ("Chcę usunąć reklamy / widzę baner", "W wersji bezpłatnej mogą pojawiać się banery, reklamy w treści, natywne, pełnoekranowe, z nagrodą i podobne formaty. Aktywne miesięczne Premium je ukrywa. Bez subskrypcji reklama z nagrodą może czasowo odblokować Premium, gdy jest dostępna."),
        ("Jak działają zapisane wyszukiwania i powiadomienia?", "Zapisane wyszukiwania są funkcją Premium. Po synchronizacji aplikacja sprawdza katalog na urządzeniu i może powiadomić o nowych pasujących wpisach. Wymagana jest zgoda na powiadomienia w iOS; powiadomienia nie są generowane przez serwer operatora."),
        ("Dokąd trafiają moje dane?", "Historia, postęp, oceny, zakładki, lista do przeczytania, notatki, czas czytania, foldery, zapisane wyszukiwania, kopie offline i termin Premium za reklamę są przechowywane głównie na urządzeniu. Jeśli iCloud Drive jest dostępny, stan czytania, notatki, zapisane wyszukiwania i foldery zakładek mogą synchronizować się przez własną przestrzeń iCloud. Szczegóły zawiera Polityka prywatności."),
    ],
    "reference_title": "Treść źródłowa pozostaje rozstrzygająca",
    "reference_copy": "Prawa, oficjalny tekst, autorstwo, ostrzeżenia i informacje licencyjne podlegają poszczególnym stronom źródłowym. SCP Docs jest warstwą czytelniczą pomagającą w nawigacji i zachowaniu osobistego stanu czytania; nie zastępuje zasad stron źródłowych.",
}

BRANCH_SUPPORT_COPY = {
    "en": "The app and its interface support English, Japanese, French, Russian, Korean, Spanish, Polish, Simplified Chinese, Thai, German, Italian, Portuguese, Vietnamese, Czech, and Traditional Chinese.",
    "ja": "アプリとUIは、英語・日本語・フランス語・ロシア語・韓国語・スペイン語・ポーランド語・簡体字中国語・タイ語・ドイツ語・イタリア語・ポルトガル語・ベトナム語・チェコ語・繁体字中国語に対応しています。",
    "fr": "L'app et son interface prennent en charge l'anglais, le japonais, le français, le russe, le coréen, l'espagnol, le polonais, le chinois simplifié, le thaïlandais, l'allemand, l'italien, le portugais, le vietnamien, le tchèque et le chinois traditionnel.",
    "ru": "Приложение и его интерфейс поддерживают английский, японский, французский, русский, корейский, испанский, польский, упрощённый китайский, тайский, немецкий, итальянский, португальский, вьетнамский, чешский и традиционный китайский языки.",
    "ko": "앱과 UI는 영어, 일본어, 프랑스어, 러시아어, 한국어, 스페인어, 폴란드어, 중국어 간체, 태국어, 독일어, 이탈리아어, 포르투갈어, 베트남어, 체코어, 중국어 번체를 지원합니다.",
    "es": "La app y su interfaz están disponibles en inglés, japonés, francés, ruso, coreano, español, polaco, chino simplificado, tailandés, alemán, italiano, portugués, vietnamita, checo y chino tradicional.",
    "pl": "Aplikacja i interfejs obsługują język angielski, japoński, francuski, rosyjski, koreański, hiszpański, polski, chiński uproszczony, tajski, niemiecki, włoski, portugalski, wietnamski, czeski i chiński tradycyjny.",
}

for code, answer in BRANCH_SUPPORT_COPY.items():
    question, _ = SUPPORT_TEXT[code]["faqs"][1]
    SUPPORT_TEXT[code]["faqs"][1] = (question, answer)

SUPPORT_TEXT.update(ADDED_SUPPORT_TEXT)

# Search is intentionally open to every user (`searchFreeForEveryone` defaults to true).
# Keep the support FAQ aligned with that live entitlement boundary in every locale.
SEARCH_SUPPORT_COPY = {
    "en": (
        "All search features are free, including advanced filters, saved searches, and new-match alerts. Premium adds ad removal, memo editing, higher save limits, offline storage, reading stats, text-to-speech, highlights, and bookmark folders with iCloud sync.",
        "Saved searches and new-match alerts are free. The app checks catalog data on device after sync and can notify you when new matching entries appear. iOS notification permission is required; notifications are not generated by an operator-run server.",
    ),
    "ja": (
        "高度な絞り込み、保存検索、新着通知を含む検索機能はすべて無料です。お気に入り・後で読むは無料で各20件、プレミアムで各200件まで保存できます。プレミアムでは広告非表示、メモ編集、オフライン保存、読書統計、読み上げ、ハイライト、iCloud同期対応のブックマークフォルダも利用できます。",
        "保存検索と新着通知は無料です。アプリはカタログ同期後に端末上で一致を確認し、新しい該当項目がある場合に通知できます。iOSの通知許可が必要で、運営者サーバーから通知を生成する仕組みではありません。",
    ),
    "fr": (
        "Toutes les fonctions de recherche sont gratuites, y compris les filtres avancés, les recherches enregistrées et les alertes. Premium ajoute la suppression des publicités, l’édition des mémos, des limites étendues, le hors ligne, les statistiques, la synthèse vocale, les surlignages et les dossiers synchronisés via iCloud.",
        "Les recherches enregistrées et les alertes de nouveaux résultats sont gratuites. L’app vérifie le catalogue sur l’appareil après synchronisation et peut notifier les nouvelles entrées. L’autorisation iOS est requise ; les notifications ne viennent pas d’un serveur de l’opérateur.",
    ),
    "ru": (
        "Все функции поиска бесплатны, включая расширенные фильтры, сохранённые поиски и уведомления о новых совпадениях. Premium добавляет скрытие рекламы, редактирование заметок, увеличенные лимиты, офлайн-хранение, статистику, озвучивание, выделения и папки с синхронизацией iCloud.",
        "Сохранённые поиски и уведомления о новых совпадениях бесплатны. После синхронизации приложение проверяет каталог на устройстве и может сообщать о новых результатах. Требуется разрешение iOS; уведомления не создаются сервером оператора.",
    ),
    "ko": (
        "고급 필터, 저장 검색, 새 결과 알림을 포함한 모든 검색 기능은 무료입니다. 프리미엄은 광고 제거, 메모 편집, 저장 한도 확장, 오프라인 저장, 읽기 통계, 텍스트 음성 변환, 하이라이트, iCloud 동기화 북마크 폴더를 추가합니다.",
        "저장 검색과 새 결과 알림은 무료입니다. 앱은 카탈로그 동기화 후 기기에서 일치 항목을 확인하고 새 결과가 있으면 알릴 수 있습니다. iOS 알림 권한이 필요하며 운영자 서버가 알림을 생성하지 않습니다.",
    ),
    "es": (
        "Todas las funciones de búsqueda son gratuitas, incluidos los filtros avanzados, las búsquedas guardadas y los avisos de nuevos resultados. Premium añade eliminación de anuncios, edición de notas, límites mayores, almacenamiento sin conexión, estadísticas, lectura en voz alta, resaltados y carpetas con iCloud.",
        "Las búsquedas guardadas y los avisos de nuevos resultados son gratuitos. La app comprueba el catálogo en el dispositivo tras la sincronización y puede avisar de nuevas coincidencias. Se requiere permiso de iOS; las notificaciones no se generan en un servidor del operador.",
    ),
    "pl": (
        "Wszystkie funkcje wyszukiwania są bezpłatne, w tym zaawansowane filtry, zapisane wyszukiwania i powiadomienia o nowych wynikach. Premium usuwa reklamy i dodaje edycję notatek, wyższe limity, zapis offline, statystyki, syntezę mowy, wyróżnienia oraz foldery z synchronizacją iCloud.",
        "Zapisane wyszukiwania i powiadomienia o nowych wynikach są bezpłatne. Po synchronizacji aplikacja sprawdza katalog na urządzeniu i może informować o nowych dopasowaniach. Wymagana jest zgoda iOS; powiadomień nie generuje serwer operatora.",
    ),
    "cs": (
        "Všechny funkce hledání jsou zdarma, včetně pokročilých filtrů, uložených hledání a upozornění na nové výsledky. Premium odstraňuje reklamy a přidává úpravu poznámek, vyšší limity, offline kopie, statistiky, předčítání, zvýraznění a složky se synchronizací iCloud.",
        "Uložená hledání a upozornění na nové výsledky jsou zdarma. Aplikace po synchronizaci kontroluje katalog v zařízení a může oznámit nové shody. Je potřeba oprávnění iOS; oznámení nevytváří server provozovatele.",
    ),
    "de": (
        "Alle Suchfunktionen sind kostenlos, einschließlich erweiterter Filter, gespeicherter Suchen und Hinweise auf neue Treffer. Premium entfernt Werbung und bietet Notizbearbeitung, höhere Grenzen, Offline-Kopien, Statistiken, Sprachausgabe, Markierungen und Ordner mit iCloud-Synchronisierung.",
        "Gespeicherte Suchen und Hinweise auf neue Treffer sind kostenlos. Die App prüft den Katalog nach der Synchronisierung auf dem Gerät und kann neue Treffer melden. Die iOS-Berechtigung ist erforderlich; die Hinweise stammen nicht von einem Betreiber-Server.",
    ),
    "it": (
        "Tutte le funzioni di ricerca sono gratuite, inclusi filtri avanzati, ricerche salvate e avvisi sui nuovi risultati. Premium rimuove gli annunci e aggiunge modifica delle note, limiti maggiori, copie offline, statistiche, sintesi vocale, evidenziazioni e cartelle sincronizzate con iCloud.",
        "Le ricerche salvate e gli avvisi sui nuovi risultati sono gratuiti. Dopo la sincronizzazione l’app controlla il catalogo sul dispositivo e può segnalare nuove corrispondenze. Serve l’autorizzazione iOS; le notifiche non provengono da un server del gestore.",
    ),
    "pt-BR": (
        "Todos os recursos de busca são gratuitos, incluindo filtros avançados, buscas salvas e alertas de novos resultados. O Premium remove anúncios e adiciona edição de notas, limites maiores, cópias offline, estatísticas, leitura em voz alta, destaques e pastas com sincronização pelo iCloud.",
        "Buscas salvas e alertas de novos resultados são gratuitos. Após a sincronização, o app verifica o catálogo no aparelho e pode avisar sobre novas correspondências. É necessária a permissão do iOS; os avisos não vêm de um servidor do operador.",
    ),
    "th": (
        "ฟังก์ชันค้นหาทั้งหมดใช้ฟรี รวมตัวกรองขั้นสูง การค้นหาที่บันทึก และการแจ้งผลใหม่ Premium เพิ่มการซ่อนโฆษณา การแก้ไขบันทึก ขีดจำกัดที่สูงขึ้น สำเนาออฟไลน์ สถิติ อ่านออกเสียง ไฮไลต์ และโฟลเดอร์ที่ซิงค์ผ่าน iCloud",
        "การค้นหาที่บันทึกและการแจ้งผลใหม่ใช้ฟรี แอปตรวจแค็ตตาล็อกบนอุปกรณ์หลังซิงค์และแจ้งรายการใหม่ได้ ต้องอนุญาตการแจ้งเตือน iOS และไม่ได้สร้างการแจ้งเตือนจากเซิร์ฟเวอร์ของผู้ให้บริการ",
    ),
    "vi": (
        "Mọi tính năng tìm kiếm đều miễn phí, gồm bộ lọc nâng cao, tìm kiếm đã lưu và cảnh báo kết quả mới. Premium thêm ẩn quảng cáo, chỉnh sửa ghi chú, giới hạn cao hơn, bản sao ngoại tuyến, thống kê, đọc thành tiếng, đánh dấu và thư mục đồng bộ iCloud.",
        "Tìm kiếm đã lưu và cảnh báo kết quả mới đều miễn phí. Sau khi đồng bộ, ứng dụng kiểm tra danh mục trên thiết bị và có thể báo kết quả mới. Cần quyền thông báo iOS; thông báo không được tạo từ máy chủ của đơn vị vận hành.",
    ),
    "zh-Hans": (
        "全部搜索功能均免费，包括高级筛选、已保存搜索和新结果提醒。Premium 提供移除广告、备忘录编辑、更高保存上限、离线副本、阅读统计、文本转语音、高亮和 iCloud 同步文件夹。",
        "已保存搜索和新结果提醒均免费。应用会在同步后于设备上检查目录，并可提醒新的匹配结果。需要 iOS 通知权限；通知并非由运营者服务器生成。",
    ),
    "zh-Hant": (
        "全部搜尋功能均免費，包括進階篩選、已儲存搜尋與新結果提醒。Premium 提供移除廣告、備忘錄編輯、更高儲存上限、離線副本、閱讀統計、文字轉語音、醒目提示與 iCloud 同步資料夾。",
        "已儲存搜尋與新結果提醒均免費。應用程式會在同步後於裝置檢查目錄，並可提醒新的符合結果。需要 iOS 通知權限；通知並非由營運者伺服器產生。",
    ),
    "tr": (
        "Gelişmiş filtreler, kayıtlı aramalar ve yeni sonuç bildirimleri dahil tüm arama özellikleri ücretsizdir. Premium reklamları kaldırır; not düzenleme, daha yüksek sınırlar, çevrimdışı kopyalar, istatistikler, sesli okuma, vurgular ve iCloud eşzamanlı klasörler ekler.",
        "Kayıtlı aramalar ve yeni sonuç bildirimleri ücretsizdir. Uygulama eşzamanlamadan sonra kataloğu cihazda kontrol eder ve yeni eşleşmeleri bildirebilir. iOS izni gerekir; bildirimler işletici sunucusundan üretilmez.",
    ),
    "id": (
        "Semua fitur pencarian gratis, termasuk filter lanjutan, pencarian tersimpan, dan notifikasi hasil baru. Premium menghapus iklan serta menambahkan penyuntingan catatan, batas simpan yang lebih tinggi, salinan luring, statistik, pembacaan teks, sorotan, dan folder dengan sinkronisasi iCloud.",
        "Pencarian tersimpan dan notifikasi hasil baru gratis. Setelah sinkronisasi, aplikasi memeriksa katalog di perangkat dan dapat memberi tahu hasil baru. Izin notifikasi iOS diperlukan; notifikasi tidak dibuat oleh server milik pengelola.",
    ),
}

for code, (premium_answer, saved_search_answer) in SEARCH_SUPPORT_COPY.items():
    premium_question, _ = SUPPORT_TEXT[code]["faqs"][4]
    saved_search_question, _ = SUPPORT_TEXT[code]["faqs"][7]
    SUPPORT_TEXT[code]["faqs"][4] = (premium_question, premium_answer)
    SUPPORT_TEXT[code]["faqs"][7] = (saved_search_question, saved_search_answer)


SAFETY_TEXT = {
    "en": {
        "title": "Rating & Safety Policy — SCP Docs",
        "description": "SCP Docs Rating & Safety Policy explaining App Store 16+ suitability, fictional horror themes, reader guidance, and source-site responsibility.",
        "heading": "Rating & Safety Policy",
        "updated": "Last updated: September 15, 2026",
        "sections": [
            ("1. Purpose of this page", "This page provides additional information about age suitability and content safety for the mobile application “SCP Docs” (the “App”). The App is treated as appropriate for an App Store 16+ rating."),
            ("2. Nature of the app", "The App provides browsing and reading tools for public creative works published by the online community commonly known as the SCP Foundation. Source pages provide the applicable authorship, copyright, warning, and license information."),
            ("3. Expected content", "SCP-related works may include text-based horror, suspense, anomalous entities, fictional containment procedures, warning-style prose, tragic themes, implied violence, blood references, disturbing topics, and occasional images provided by source sites. Most content is fiction and is not intended to encourage real-world dangerous behavior."),
            ("4. Reader guidance", "The App is intended for readers aged 16 and older. Readers who are sensitive to horror or unsettling fiction, and minors using the App, should choose what they read with care. Article tags, warnings, source-site rules, and parental guidance may be relevant."),
            ("5. App controls and limits", "SCP Docs provides reader settings and navigation tools, but it does not rewrite or age-rate each source article. Parents and guardians may use iOS Screen Time, age restrictions, and content controls to manage a child's browsing environment."),
            ("6. Contact", f'Questions about age suitability or this page can be sent to <a href="mailto:{CONTACT_EMAIL}">{CONTACT_EMAIL}</a> or <a href="{X_URL}" target="_blank" rel="noopener noreferrer">X: @SCPdocs</a>.'),
        ],
    },
}


def make_safety(lang: str) -> dict[str, object]:
    if lang == "en":
        return SAFETY_TEXT["en"]
    data = {
        "ja": ("年齢区分・安全方針 — SCP Docs", "SCP Docs の年齢区分・安全方針（Rating & Safety Policy）。App Store 16+ 相当、フィクションとしてのホラー表現、読者向け注意、元サイト責任を説明します。", "Rating & Safety Policy", "最終更新日: 2026年9月15日", [("1. このページの目的", "このページは、モバイルアプリ「SCP Docs」（以下「本アプリ」）の年齢適合性とコンテンツ安全性について補足するものです。本アプリは App Store 16+ 相当として扱われます。"), ("2. アプリの性質", "本アプリは、SCP Foundationとして知られるオンライン創作コミュニティの公開作品を閲覧・読書するためのツールを提供します。著者表示、著作権表示、警告、ライセンス情報は参照先の各ページで確認できます。"), ("3. 想定されるコンテンツ", "SCP 関連作品には、テキスト中心のホラー、サスペンス、異常存在、架空の収容手順、警告風の文章、悲劇的テーマ、暗示的暴力、血液への言及、不穏な題材、元サイト由来の画像が含まれる場合があります。多くはフィクションであり、現実の危険行為を促すものではありません。"), ("4. 読者への案内", "本アプリは 16 歳以上の読者を想定しています。ホラーや不穏なフィクションに敏感な方、未成年者が利用する場合は、読む記事を慎重に選んでください。記事タグ、警告、元サイトの規則、保護者の助言が参考になります。"), ("5. アプリ側の制御と限界", "SCP Docs はリーダー設定やナビゲーションを提供しますが、各元記事を改変したり個別に年齢評価したりするものではありません。保護者は iOS のスクリーンタイム、年齢制限、コンテンツ制限を利用して閲覧環境を管理できます。"), ("6. 連絡先", f'年齢適合性や本ページに関する質問は <a href="mailto:{CONTACT_EMAIL}">{CONTACT_EMAIL}</a> または <a href="{X_URL}" target="_blank" rel="noopener noreferrer">X: @SCPdocs</a> までご連絡ください。')]),
        "fr": ("Politique de classification et de sécurité — SCP Docs", "Politique de classification et de sécurité de SCP Docs : App Store 16+, thèmes d'horreur fictionnels, conseils aux lecteurs et responsabilité des sites sources.", "Politique de classification et de sécurité", "Dernière mise à jour : 15 septembre 2026", [("1. Objet de cette page", "Cette page fournit des informations supplémentaires sur l'âge conseillé et la sécurité des contenus de l'application mobile « SCP Docs » (l'« App »). L'App est traitée comme appropriée pour une classification App Store 16+."), ("2. Nature de l'App", "L'App fournit des outils de navigation et de lecture pour les œuvres créatives publiques de la communauté en ligne connue comme SCP Foundation. Les pages sources indiquent les auteurs, le copyright, les avertissements et les licences applicables."), ("3. Contenu attendu", "Les œuvres SCP peuvent inclure horreur textuelle, suspense, entités anormales, procédures de confinement fictionnelles, prose d'avertissement, thèmes tragiques, violence implicite, références au sang, sujets dérangeants et parfois images des sites sources. La plupart du contenu est fictionnel et ne vise pas à encourager des comportements dangereux réels."), ("4. Conseils aux lecteurs", "L'App s'adresse aux lecteurs de 16 ans et plus. Les personnes sensibles à l'horreur ou à la fiction troublante, ainsi que les mineurs, doivent choisir leurs lectures avec prudence. Tags, avertissements, règles des sites sources et supervision parentale peuvent être pertinents."), ("5. Contrôles et limites", "SCP Docs fournit des réglages de lecture et des outils de navigation, mais ne réécrit pas et ne classe pas par âge chaque article source. Parents et responsables peuvent utiliser Temps d'écran iOS, restrictions d'âge et contrôles de contenu."), ("6. Contact", f"Questions sur l'âge conseillé ou cette page : <a href=\"mailto:{CONTACT_EMAIL}\">{CONTACT_EMAIL}</a> ou <a href=\"{X_URL}\" target=\"_blank\" rel=\"noopener noreferrer\">X: @SCPdocs</a>.")]),
        "ru": ("Политика рейтинга и безопасности — SCP Docs", "Политика рейтинга и безопасности SCP Docs: App Store 16+, вымышленные хоррор-темы, рекомендации читателям и ответственность исходных сайтов.", "Политика рейтинга и безопасности", "Последнее обновление: 15 сентября 2026 г.", [("1. Назначение страницы", "Эта страница содержит дополнительную информацию о возрастной пригодности и безопасности контента мобильного приложения «SCP Docs» («Приложение»). Приложение рассматривается как подходящее для рейтинга App Store 16+."), ("2. Характер приложения", "Приложение предоставляет инструменты для просмотра и чтения общедоступных творческих работ онлайн-сообщества, известного как SCP Foundation. На исходных страницах указаны авторство, уведомления об авторских правах, предупреждения и применимые лицензии."), ("3. Ожидаемый контент", "Материалы SCP могут включать текстовый хоррор, саспенс, аномальные сущности, вымышленные процедуры содержания, предупреждающий стиль, трагические темы, подразумеваемое насилие, упоминания крови, тревожные темы и иногда изображения с исходных сайтов. Большинство материалов является вымыслом и не предназначено для поощрения опасного поведения в реальности."), ("4. Рекомендации читателям", "Приложение предназначено для читателей 16 лет и старше. Читателям, чувствительным к хоррору или тревожной художественной прозе, а также несовершеннолетним, следует внимательно выбирать материалы. Теги, предупреждения, правила исходных сайтов и родительский контроль могут быть важны."), ("5. Контроли и ограничения", "SCP Docs предоставляет настройки чтения и навигацию, но не переписывает и не присваивает возрастной рейтинг каждой исходной статье. Родители и опекуны могут использовать Экранное время iOS, возрастные ограничения и контент-фильтры."), ("6. Контакт", f'Вопросы о возрастной пригодности или этой странице: <a href="mailto:{CONTACT_EMAIL}">{CONTACT_EMAIL}</a> или <a href="{X_URL}" target="_blank" rel="noopener noreferrer">X: @SCPdocs</a>.')]),
        "ko": ("등급 및 안전 정책 — SCP Docs", "SCP Docs 등급 및 안전 정책: App Store 16+ 적합성, 픽션 호러 주제, 독자 안내, 원본 사이트 책임에 대한 설명.", "등급 및 안전 정책", "최종 업데이트: 2026년 9월 15일", [("1. 이 페이지의 목적", "이 페이지는 모바일 애플리케이션 “SCP Docs”(이하 “앱”)의 연령 적합성과 콘텐츠 안전성에 대한 추가 정보를 제공합니다. 앱은 App Store 16+ 등급에 적합한 것으로 취급됩니다."), ("2. 앱의 성격", "앱은 SCP Foundation으로 알려진 온라인 창작 커뮤니티의 공개 작품을 탐색하고 읽는 도구를 제공합니다. 저자 표시, 저작권 고지, 경고 및 적용 라이선스는 참조하는 원본 페이지에서 확인할 수 있습니다."), ("3. 예상되는 콘텐츠", "SCP 관련 작품에는 텍스트 기반 호러, 서스펜스, 변칙 존재, 가상의 격리 절차, 경고문 형식, 비극적 주제, 암시적 폭력, 피에 대한 언급, 불편할 수 있는 소재, 원본 사이트의 이미지가 포함될 수 있습니다. 대부분은 픽션이며 현실의 위험한 행동을 장려하려는 것이 아닙니다."), ("4. 독자 안내", "앱은 16세 이상 독자를 대상으로 합니다. 호러나 불안한 픽션에 민감한 독자와 미성년자는 읽을 글을 신중히 선택해야 합니다. 글 태그, 경고, 원본 사이트 규칙, 보호자 지도가 도움이 될 수 있습니다."), ("5. 앱의 제어와 한계", "SCP Docs는 리더 설정과 탐색 도구를 제공하지만 각 원본 글을 다시 쓰거나 개별적으로 연령 등급을 매기지는 않습니다. 보호자는 iOS 스크린 타임, 연령 제한, 콘텐츠 제어를 사용해 자녀의 탐색 환경을 관리할 수 있습니다."), ("6. 문의", f'연령 적합성 또는 이 페이지에 관한 문의는 <a href="mailto:{CONTACT_EMAIL}">{CONTACT_EMAIL}</a> 또는 <a href="{X_URL}" target="_blank" rel="noopener noreferrer">X: @SCPdocs</a>로 보내 주세요.')]),
        "es": ("Política de clasificación y seguridad — SCP Docs", "Política de clasificación y seguridad de SCP Docs: idoneidad 16+ del App Store, temas de terror de ficción, orientación para lectores y responsabilidad de los sitios de origen.", "Política de clasificación y seguridad", "Última actualización: 15 de septiembre de 2026", [("1. Objeto de esta página", "Esta página ofrece información adicional sobre la idoneidad por edad y la seguridad del contenido de la aplicación móvil «SCP Docs» (la «App»). La App se considera apropiada para una clasificación 16+ del App Store."), ("2. Naturaleza de la app", "La App ofrece herramientas para explorar y leer obras creativas públicas de la comunidad en línea conocida como SCP Foundation. Las páginas de origen indican autoría, avisos de copyright, advertencias y licencias aplicables."), ("3. Contenido esperado", "Las obras relacionadas con SCP pueden incluir terror en formato de texto, suspenso, entidades anómalas, procedimientos de contención ficticios, prosa de advertencia, temas trágicos, violencia implícita, referencias a sangre, temas perturbadores e imágenes ocasionales proporcionadas por los sitios de origen. La mayor parte del contenido es ficción y no pretende fomentar conductas peligrosas en el mundo real."), ("4. Orientación para lectores", "La App está destinada a lectores de 16 años o más. Los lectores sensibles al terror o a la ficción inquietante, y los menores que usen la App, deben elegir sus lecturas con cuidado. Las etiquetas de los artículos, las advertencias, las reglas de los sitios de origen y la orientación parental pueden ser relevantes."), ("5. Controles y límites de la app", "SCP Docs ofrece ajustes de lectura y herramientas de navegación, pero no reescribe ni clasifica por edad cada artículo de origen. Los padres y tutores pueden usar Tiempo de uso de iOS, las restricciones de edad y los controles de contenido para gestionar el entorno de navegación de un menor."), ("6. Contacto", f'Las preguntas sobre la idoneidad por edad o esta página pueden enviarse a <a href="mailto:{CONTACT_EMAIL}">{CONTACT_EMAIL}</a> o <a href="{X_URL}" target="_blank" rel="noopener noreferrer">X: @SCPdocs</a>.')]),
    }
    title, description, heading, updated, sections = data[lang]
    return {"title": title, "description": description, "heading": heading, "updated": updated, "sections": sections}


for code in ["ja", "fr", "ru", "ko", "es"]:
    SAFETY_TEXT[code] = make_safety(code)


SAFETY_TEXT["pl"] = {
    "title": "Zasady klasyfikacji wiekowej i bezpieczeństwa — SCP Docs",
    "description": "Zasady klasyfikacji i bezpieczeństwa SCP Docs: odpowiedniość dla kategorii 16+ w App Store, fikcyjne motywy grozy, wskazówki dla czytelników i odpowiedzialność stron źródłowych.",
    "heading": "Zasady klasyfikacji wiekowej i bezpieczeństwa",
    "updated": "Ostatnia aktualizacja: 15 września 2026 r.",
    "sections": [
        ("1. Cel tej strony", "Ta strona zawiera dodatkowe informacje o odpowiedniości wiekowej i bezpieczeństwie treści w aplikacji mobilnej „SCP Docs” („Aplikacja”). Aplikacja jest traktowana jako odpowiednia dla kategorii 16+ w App Store."),
        ("2. Charakter Aplikacji", "Aplikacja udostępnia narzędzia do przeglądania i czytania publicznych utworów społeczności internetowej znanej jako SCP Foundation. Strony źródłowe zawierają informacje o autorach, prawach autorskich, ostrzeżeniach i właściwych licencjach."),
        ("3. Spodziewane treści", "Utwory związane z SCP mogą zawierać grozę tekstową, napięcie, anomalne byty, fikcyjne procedury przechowywania, teksty w formie ostrzeżeń, tragiczne motywy, sugerowaną przemoc, wzmianki o krwi, niepokojące tematy i sporadyczne obrazy ze stron źródłowych. Większość treści jest fikcyjna i nie ma zachęcać do niebezpiecznych zachowań w świecie rzeczywistym."),
        ("4. Wskazówki dla czytelników", "Aplikacja jest przeznaczona dla czytelników w wieku co najmniej 16 lat. Osoby wrażliwe na grozę lub niepokojącą fikcję oraz małoletni korzystający z Aplikacji powinni ostrożnie dobierać lektury. Znaczenie mogą mieć tagi artykułów, ostrzeżenia, zasady stron źródłowych i nadzór rodzicielski."),
        ("5. Kontrole i ograniczenia Aplikacji", "SCP Docs oferuje ustawienia Readera i narzędzia nawigacyjne, ale nie zmienia ani nie klasyfikuje wiekowo każdego artykułu źródłowego. Rodzice i opiekunowie mogą używać funkcji Czas przed ekranem w iOS, ograniczeń wiekowych i kontroli treści do zarządzania środowiskiem przeglądania dziecka."),
        ("6. Kontakt", f'Pytania o odpowiedniość wiekową lub tę stronę można wysłać na <a href="mailto:{CONTACT_EMAIL}">{CONTACT_EMAIL}</a> lub przez <a href="{X_URL}" target="_blank" rel="noopener noreferrer">X: @SCPdocs</a>.'),
    ],
}


for code, entry in ADDED_SAFETY_TEXT.items():
    SAFETY_TEXT[code] = entry


def prose_page(data: dict[str, object], page: str, lang: str) -> str:
    lang_links = " · ".join(
        f'<a href="{page_file(page, code)}" hreflang="{code}">{LANGS[code].label}</a>'
        for code in LANGS
        if code != lang and page_available(page, code)
    )
    sections = "\n".join(
        f"""      <section>
        <h2>{title}</h2>
        <p>{text}</p>
      </section>"""
        for title, text in data["sections"]
    )
    return f"""
    <article class="prose layout" style="padding-top:8px;">
      <p class="ft-muted" style="margin-top:0;">{lang_links} · {data["updated"]}</p>
{sections}
    </article>"""


def support_body(data: dict[str, object], lang: str) -> str:
    req_items = "\n".join(
        f'            <li><strong>{k}</strong>: {v}</li>' for k, v in data["requirements_items"]
    )
    faq_items = "\n".join(
        f"""            <dt>{q}</dt>
            <dd>{a}</dd>"""
        for q, a in data["faqs"]
    )
    faq_list_class = "dl-flat faq-list" if lang == "ja" else "dl-flat"
    mid_ad = (
        "\n      "
        + ad_slot_html(
            "mid",
            variant="banner",
            name="サポート中盤・横長広告" if lang == "ja" else "Support Mid-Page Ad",
            size="レスポンシブ横長" if lang == "ja" else "Responsive Horizontal",
            aria_label="広告" if lang == "ja" else "Advertisement",
        )
        if lang in SIDEBAR_LOCALES
        else ""
    )
    return f"""
    <main class="main-pad layout" style="padding-top:12px;">
      <section aria-labelledby="contact-title">
        <p class="section-label">Contact</p>
        <h1 id="contact-title" class="section-title-lg">{data["contact_title"]}</h1>
        <div class="card-invert">
          <p class="lede" style="margin-top:0;">{data["contact_copy"]}</p>
          <p style="margin-bottom:0;">
            <strong>E-mail:</strong> <a href="mailto:{CONTACT_EMAIL}">{CONTACT_EMAIL}</a><br />
            <strong>X:</strong> <a href="{X_URL}" target="_blank" rel="noopener noreferrer">@SCPdocs</a>
          </p>
        </div>
        <p class="ft-muted">{data["include"]}</p>
      </section>

      <section aria-labelledby="env-title" style="margin-top:36px;">
        <p class="section-label">Environment</p>
        <h2 id="env-title" class="section-title-lg">{data["requirements"]}</h2>
        <div class="card">
          <ul class="ft-list">
{req_items}
          </ul>
        </div>
      </section>{mid_ad}

      <section aria-labelledby="faq-title" style="margin-top:36px;">
        <p class="section-label">FAQ</p>
        <h2 id="faq-title" class="section-title-lg">{data["faq_title"]}</h2>
        <div class="card">
          <dl class="{faq_list_class}">
{faq_items}
          </dl>
        </div>
      </section>

      <section aria-labelledby="official-title" style="margin-top:36px;">
        <p class="section-label">Reference</p>
        <h2 id="official-title" class="section-title-lg">{data["reference_title"]}</h2>
        <div class="card">
          <p>{data["reference_copy"]}</p>
          <p class="ft-muted" style="margin-bottom:0;">
            <a href="{page_file('terms', lang)}">{LANGS[lang].nav['terms']}</a> ·
            <a href="{page_file('rating-safety', lang)}">{LANGS[lang].nav['rating-safety']}</a> ·
            <a href="{page_file('privacy', lang)}">{LANGS[lang].nav['privacy']}</a>
          </p>
        </div>
      </section>
    </main>"""


def current_support_copy(data: dict[str, object], lang: str) -> dict[str, object]:
    current = {**data, "faqs": [*data["faqs"]]}
    if len(current["faqs"]) > 1:
        question, _answer = current["faqs"][1]
        scope = (
            INDEX_STRINGS[lang]["scope_p"]
            if lang in INDEX_STRINGS
            else ADDED_INDEX_TEXT[lang]["branches_copy"]
        )
        current["faqs"][1] = (question, scope)
    return current


def build_discover_page(lang: str) -> str:
    from discovery_ssr import render_discover_ssr_cards
    from released_product_copy import x_spotlight_card

    ssr_cards = render_discover_ssr_cards(lang)
    x_card = x_spotlight_card(lang, X_URL)
    if lang == "ja":
        body = f"""
    <main class="main-pad discovery-page" data-discovery-locale="ja" data-discovery-catalog="assets/discovery-ja.json">
      <section class="discovery-hero search-catalog-hero" aria-labelledby="discovery-title">
        <p class="section-label">SCP article search / Japanese</p>
        <h1 id="discovery-title" class="hero-title"><span class="accent">次に読むSCP記事</span>を探す。</h1>
        <p class="hero-lede">SCP-JP、翻訳SCP、SCP-INT、Tales、Canon、GoIなどを横断。番号・タイトル・タグで検索し、文書種別、Object Class、長さ、Wiki評価で絞り込めます。</p>
        <div class="discovery-principles" aria-label="検索対象">
          <span>SCP-JP</span><span>翻訳SCP</span><span>Tales</span><span>Canon</span><span>GoI</span>
        </div>
        <div class="home-search-actions">
          <a class="home-route-entry" href="#search-title"><span><strong>条件を指定して詳しく探す</strong><small>タグ、文書種別、Object Class、長さ、評価で絞り込む</small></span><b>↓</b></a>
          <a class="home-route-entry" href="reading-ja.html"><span><strong>テーマで読む</strong><small>ホラー、短編、SFなどから選ぶ</small></span><b>→</b></a>
        </div>
      </section>

      <section class="discovery-console search-console" aria-labelledby="search-title">
        <div class="section-heading-row">
          <div>
            <p class="section-label">Search catalog</p>
            <h2 id="search-title" class="section-title-lg">番号・キーワードから探す</h2>
          </div>
          <span class="archive-stamp" aria-hidden="true">FULL<br />CATALOG</span>
        </div>

        <form id="catalog-search" class="discovery-search catalog-search" role="search">
          <label for="catalog-query">番号・キーワード</label>
          <div class="catalog-query-row">
            <input id="catalog-query" name="q" type="search" placeholder="番号・キーワード" autocomplete="off" disabled />
            <button type="submit" disabled>検索</button>
          </div>
          <div class="catalog-filter-grid">
            <label>文書種別
              <select id="filter-kind" disabled>
                <option value="">すべて</option>
                <option>SCP-JP</option><option>翻訳SCP</option><option>SCP-INT</option><option>Tale</option>
                <option>Canon</option><option>GoI</option><option>Joke SCP</option><option>SCP-EX</option>
                <option>SCP-001提言</option><option>共同制作</option>
              </select>
            </label>
            <label>Object Class
              <select id="filter-object-class" disabled>
                <option value="">すべて</option>
                <option value="safe">Safe</option><option value="euclid">Euclid</option><option value="keter">Keter</option>
                <option value="thaumiel">Thaumiel</option><option value="neutralized">Neutralized</option>
                <option value="explained">Explained</option><option value="apollyon">Apollyon</option>
                <option value="archon">Archon</option><option value="ticonderoga">Ticonderoga</option>
                <option value="esoteric-class">その他のクラス</option>
              </select>
            </label>
            <label>長さ
              <select id="filter-length" disabled>
                <option value="">すべて</option><option value="short">5,000文字未満</option>
                <option value="medium">5,000〜15,000文字</option><option value="long">15,000文字以上</option>
              </select>
            </label>
            <label>Wiki評価
              <select id="filter-score" disabled>
                <option value="">指定なし</option><option value="20">+20以上</option><option value="50">+50以上</option>
                <option value="100">+100以上</option><option value="300">+300以上</option>
              </select>
            </label>
            <label>並べ替え
              <select id="filter-sort" disabled>
                <option value="relevance">関連度順</option><option value="score">Wiki評価順</option>
                <option value="newest">新しい順</option><option value="shortest">短い順</option><option value="longest">長い順</option>
              </select>
            </label>
          </div>
          <button id="search-reset" class="search-reset" type="button" disabled>条件をクリア</button>
        </form>

        <section class="tag-directory tag-directory-compact" aria-labelledby="tag-directory-title">
          <details class="tag-directory-drawer">
            <summary>
              <div class="tag-directory-summary-copy">
                <p class="section-label" style="margin-bottom:2px;">Tag directory</p>
                <strong id="tag-directory-title">タグから探す</strong>
                <span>タグで絞り込む（キーワードや評価条件と組み合わせ可能）</span>
              </div>
              <span class="tag-directory-toggle">タグ一覧を開く</span>
            </summary>
            <div class="tag-directory-drawer-body">
              <div class="tag-directory-heading">
                <label for="tag-filter">タグ名で絞り込む
                  <input id="tag-filter" type="search" placeholder="例：ホラー、反ミーム、財団製" autocomplete="off" disabled />
                </label>
              </div>
              <p id="tag-status" class="tag-status" role="status" aria-live="polite">タグ一覧を読み込んでいます…</p>
              <div id="tag-list" class="tag-directory-list" aria-label="記事タグ一覧"></div>
              <button id="tag-show-all" class="tag-show-all" type="button" disabled hidden>すべてのタグを見る</button>
            </div>
          </details>
          <div id="active-tag" class="active-tag" hidden>
            <span>選択中：<strong id="active-tag-name"></strong></span>
            <button id="clear-tag" type="button" disabled>タグを解除</button>
          </div>
        </section>

        <div class="discovery-modes" aria-label="すぐに探す">
          <button type="button" data-search-preset="popular" aria-pressed="false" disabled>高評価</button>
          <button type="button" data-search-preset="short" aria-pressed="false" disabled>短く読める</button>
          <button type="button" data-search-preset="long" aria-pressed="false" disabled>長編</button>
          <button type="button" data-search-preset="eerie" aria-pressed="false" disabled>ホラー</button>
          <button type="button" data-search-preset="strange" aria-pressed="false" disabled>反ミーム・現実改変</button>
          <button type="button" data-search-preset="world" aria-pressed="false" disabled>Tales・GoI</button>
          <button type="button" data-search-preset="recent" aria-pressed="false" disabled>新着</button>
        </div>

        <div class="discovery-result-bar">
          <p id="search-status" role="status" aria-live="polite">記事カタログを読み込んでいます…</p>
        </div>
        <div id="search-results" class="search-results-grid">
{ssr_cards}
        </div>
        <nav id="search-pagination" class="search-pagination" aria-label="検索結果のページ"></nav>
        <noscript><p class="card">記事検索にはJavaScriptが必要です。</p></noscript>
      </section>

      {ad_slot_html("mid", variant="banner", name="検索結果下・横長広告", size="レスポンシブ横長")}

      <section class="discovery-about" aria-labelledby="about-discovery-title">
        <p class="section-label">How it works</p>
        <h2 id="about-discovery-title" class="section-title-lg">カタログから探し、公式記事を読む。</h2>
        <div class="grid-2">
          <div class="card">
            <h3>検索に使う情報</h3>
            <p>SCP Docsの公開カタログから、タイトル、番号、タグ、Object Class、文字数、Wiki評価、公開時期を検索用に整えています。記事本文は検索インデックスへ収録しません。</p>
          </div>
          <div class="card">
            <h3>iPhone・iPadで開く</h3>
            <p>iPhoneまたはiPadでは、検索結果からインストール済みのSCP Docsを直接開けます。開けない場合は同じ記事の公式Wikiへ進みます。</p>
          </div>
        </div>
        <p class="ft-muted">表示する評価はSCP-JP Wiki上の投票差分を収集したスナップショットです。最新の本文、著者表示、ライセンス、評価はリンク先の公式ページを確認してください。</p>
      </section>
    </main>"""
        return layout(
            "discover",
            "ja",
            title="面白いSCP記事を探す — SCP Docs",
            description="SCP-JP、翻訳SCP、Tales、Canon、GoIを、番号、タイトル、タグ、Object Class、長さ、Wiki評価から検索できます。",
            brand_line="SCP記事検索",
            h1="SCP Docs",
            page_title="記事を探す",
            body=body,
            og_type="website",
            image=True,
            script="assets/discovery.js",
        )

    if lang == "en":
        body = f"""
    <main class="main-pad discovery-page" data-discovery-locale="en" data-discovery-catalog="assets/discovery-en.json">
      <section class="discovery-hero search-catalog-hero" aria-labelledby="discovery-title">
        <p class="section-label">SCP article search / English</p>
        <h1 id="discovery-title" class="hero-title">Find your next <span class="accent">SCP article.</span></h1>
        <p class="hero-lede">Search across 20,000+ English SCP reports, SCP-INT translations, Tales, Canons, GoI formats, Joke SCPs, and SCP-001 proposals by number, title, tag, Object Class, length, and Wiki score.</p>
        <div class="discovery-principles" aria-label="Searchable archives">
          <span>SCP</span><span>SCP-INT</span><span>Tales</span><span>Canons</span><span>GoI</span>
        </div>
        <div class="home-search-actions">
          <a class="home-route-entry" href="#search-title"><span><strong>Filter the full catalog</strong><small>Combine tags, document type, Object Class, length &amp; Wiki score</small></span><b>↓</b></a>
          <a class="home-route-entry" href="reading.html"><span><strong>Collections</strong><small>Curated SCP picks for horror, short reads, sci-fi &amp; more</small></span><b>→</b></a>
        </div>
      </section>

      <section class="discovery-console search-console" aria-labelledby="search-title">
        <div class="section-heading-row">
          <div>
            <p class="section-label">Search catalog</p>
            <h2 id="search-title" class="section-title-lg">Search by number, title, or tag</h2>
          </div>
          <span class="archive-stamp" aria-hidden="true">FULL<br />CATALOG</span>
        </div>

        <form id="catalog-search" class="discovery-search catalog-search" role="search">
          <label for="catalog-query">Number, title, or keyword</label>
          <div class="catalog-query-row">
            <input id="catalog-query" name="q" type="search" placeholder="e.g. 173, Plague Doctor, antimemetic" autocomplete="off" disabled />
            <button type="submit" disabled>Search</button>
          </div>
          <div class="catalog-filter-grid">
            <label>Document type
              <select id="filter-kind" disabled>
                <option value="">All</option>
                <option>SCP</option><option>SCP-INT</option><option>Tale</option>
                <option>Canon</option><option>GoI</option><option>Joke SCP</option><option>SCP-EX</option>
                <option>SCP-001 Proposal</option><option>Collaboration</option>
              </select>
            </label>
            <label>Object Class
              <select id="filter-object-class" disabled>
                <option value="">All</option>
                <option value="safe">Safe</option><option value="euclid">Euclid</option><option value="keter">Keter</option>
                <option value="thaumiel">Thaumiel</option><option value="neutralized">Neutralized</option>
                <option value="explained">Explained</option><option value="apollyon">Apollyon</option>
                <option value="archon">Archon</option><option value="ticonderoga">Ticonderoga</option>
                <option value="esoteric-class">Esoteric Class</option>
              </select>
            </label>
            <label>Length
              <select id="filter-length" disabled>
                <option value="">All</option><option value="short">Under 5,000 chars</option>
                <option value="medium">5,000–15,000 chars</option><option value="long">15,000+ chars</option>
              </select>
            </label>
            <label>Wiki score
              <select id="filter-score" disabled>
                <option value="">Any</option><option value="20">+20 or higher</option><option value="50">+50 or higher</option>
                <option value="100">+100 or higher</option><option value="300">+300 or higher</option>
              </select>
            </label>
            <label>Sort by
              <select id="filter-sort" disabled>
                <option value="relevance">Relevance</option><option value="score">Wiki score</option>
                <option value="newest">Newest</option><option value="shortest">Shortest</option><option value="longest">Longest</option>
              </select>
            </label>
          </div>
          <button id="search-reset" class="search-reset" type="button" disabled>Clear filters</button>
        </form>

        <section class="tag-directory tag-directory-compact" aria-labelledby="tag-directory-title">
          <details class="tag-directory-drawer">
            <summary>
              <div class="tag-directory-summary-copy">
                <p class="section-label" style="margin-bottom:2px;">Tag directory</p>
                <strong id="tag-directory-title">Browse by tag</strong>
                <span>Pick any official tag and combine it with keywords, Object Class, length, or score filters.</span>
              </div>
              <span class="tag-directory-toggle">Open tag list</span>
            </summary>
            <div class="tag-directory-drawer-body">
              <div class="tag-directory-heading">
                <label for="tag-filter">Filter tags
                  <input id="tag-filter" type="search" placeholder="e.g. horror, antimemetic, extradimensional" autocomplete="off" disabled />
                </label>
              </div>
              <p id="tag-status" class="tag-status" role="status" aria-live="polite">Loading tag directory…</p>
              <div id="tag-list" class="tag-directory-list" aria-label="Article tags"></div>
              <button id="tag-show-all" class="tag-show-all" type="button" disabled hidden>Show all tags</button>
            </div>
          </details>
          <div id="active-tag" class="active-tag" hidden>
            <span>Selected tag: <strong id="active-tag-name"></strong></span>
            <button id="clear-tag" type="button" disabled>Clear tag</button>
          </div>
        </section>

        <div class="discovery-modes" aria-label="Quick presets">
          <button type="button" data-search-preset="popular" aria-pressed="false" disabled>Top rated</button>
          <button type="button" data-search-preset="short" aria-pressed="false" disabled>Short reads</button>
          <button type="button" data-search-preset="long" aria-pressed="false" disabled>Long reads</button>
          <button type="button" data-search-preset="eerie" aria-pressed="false" disabled>Horror</button>
          <button type="button" data-search-preset="strange" aria-pressed="false" disabled>Antimemetic &amp; Reality</button>
          <button type="button" data-search-preset="world" aria-pressed="false" disabled>Tales &amp; GoI</button>
          <button type="button" data-search-preset="recent" aria-pressed="false" disabled>Recent</button>
        </div>

        <div class="discovery-result-bar">
          <p id="search-status" role="status" aria-live="polite">Loading article catalog…</p>
        </div>
        <div id="search-results" class="search-results-grid">
{ssr_cards}
        </div>
        <nav id="search-pagination" class="search-pagination" aria-label="Search results pages"></nav>
        <noscript><p class="card">JavaScript is required to search the catalog.</p></noscript>
      </section>

      {ad_slot_html("mid", variant="banner", name="Search Results Footer Ad", size="Responsive Horizontal", aria_label="Advertisement")}

      <section class="discovery-about" aria-labelledby="about-discovery-title">
        <p class="section-label">How it works</p>
        <h2 id="about-discovery-title" class="section-title-lg">Search the public catalog, read the source page.</h2>
        <div class="grid-2">
          <div class="card">
            <h3>What is indexed</h3>
            <p>This browser index uses public metadata from the SCP Docs catalog: item numbers, titles, tags, Object Classes, character length, Wiki scores, and publication timestamps. Full article bodies are not bundled into the search index.</p>
          </div>
          <div class="card">
            <h3>Open on iPhone &amp; iPad</h3>
            <p>On iPhone or iPad, tap any result to open it directly in SCP Docs with 5 skins and built-in cross-branch translation, or read the original page on the SCP Wiki.</p>
          </div>
        </div>
        <p class="ft-muted">Wiki scores are snapshots from the SCP Wiki and SCP-INT. Source pages, author credits, and licenses remain authoritative.</p>
      </section>
    </main>"""
    if lang == "en":
        return layout(
            "discover",
            "en",
            title="Search SCP Articles — SCP Docs",
            description="Search 20,000+ English SCP articles, SCP-INT translations, Tales, Canons, and GoIs by number, title, tag, Object Class, length, and Wiki score.",
            brand_line="SCP Article Search",
            h1="SCP Docs",
            page_title="Search",
            body=body,
            og_type="website",
            image=True,
            script="assets/discovery.js",
        )

    c = DISCOVER_COPY[lang]
    b = BRANCH_INFO[lang]
    slug = lang.lower()
    f = escape
    reading_href = page_file("reading", lang)
    score_opts = (
        '<option value="3">+3+</option><option value="4">+4+</option>'
        if lang == "ru"
        else '<option value="10">+10+</option><option value="30">+30+</option><option value="50">+50+</option><option value="100">+100+</option>'
    )
    body = f"""
    <main class="main-pad discovery-page" data-discovery-locale="{f(slug)}" data-discovery-catalog="{f(b['catalog'])}">
      <section class="discovery-hero search-catalog-hero" aria-labelledby="discovery-title">
        <p class="section-label">{f(c['kicker'])}</p>
        <h1 id="discovery-title" class="hero-title">{f(c['h1_a'])}<span class="accent nowrap">{f(c['h1_b'])}</span></h1>
        <p class="hero-lede">{f(c['lede'])}</p>
        <div class="discovery-principles" aria-label="Archives">
          <span>{f(b['code'])}</span><span>SCP</span><span>SCP-INT</span><span>Tale</span><span>Canon</span><span>GoI</span>
        </div>
        <div class="home-search-actions">
          <a class="home-route-entry" href="#search-title"><span><strong>{f(c['route1_t'])}</strong><small>{f(c['route1_s'])}</small></span><b>↓</b></a>
          <a class="home-route-entry" href="{reading_href}"><span><strong>{f(c['route2_t'])}</strong><small>{f(c['route2_s'])}</small></span><b>→</b></a>
        </div>
      </section>

      <section class="discovery-console search-console" aria-labelledby="search-title">
        <div class="section-heading-row">
          <div>
            <p class="section-label">Search catalog</p>
            <h2 id="search-title" class="section-title-lg">{f(c['search_h2'])}</h2>
          </div>
          <span class="archive-stamp" aria-hidden="true">FULL<br />CATALOG</span>
        </div>

        <form id="catalog-search" class="discovery-search catalog-search" role="search">
          <label for="catalog-query">{f(c['query_lbl'])}</label>
          <div class="catalog-query-row">
            <input id="catalog-query" name="q" type="search" placeholder="{f(c['query_ph'])}" autocomplete="off" disabled />
            <button type="submit" disabled>{f(c['search_btn'])}</button>
          </div>
          <div class="catalog-filter-grid">
            <label>{f(c['kind_lbl'])}
              <select id="filter-kind" disabled>
                <option value="">{f(c['all'])}</option>
                <option>{f(b['code'])}</option><option>SCP</option><option>SCP-INT</option><option>Tale</option>
                <option>Canon</option><option>GoI</option><option>Joke SCP</option><option>SCP-EX</option>
                <option>SCP-001</option><option>Collaboration</option>
              </select>
            </label>
            <label>{f(c['class_lbl'])}
              <select id="filter-object-class" disabled>
                <option value="">{f(c['all'])}</option>
                <option value="safe">Safe</option><option value="euclid">Euclid</option><option value="keter">Keter</option>
                <option value="thaumiel">Thaumiel</option><option value="neutralized">Neutralized</option>
                <option value="explained">Explained</option><option value="apollyon">Apollyon</option>
                <option value="archon">Archon</option><option value="ticonderoga">Ticonderoga</option>
                <option value="esoteric-class">Esoteric Class</option>
              </select>
            </label>
            <label>{f(c['len_lbl'])}
              <select id="filter-length" disabled>
                <option value="">{f(c['all'])}</option><option value="short">{f(c['len_s'])}</option>
                <option value="medium">{f(c['len_m'])}</option><option value="long">{f(c['len_l'])}</option>
              </select>
            </label>
            <label>{f(c['score_lbl'])}
              <select id="filter-score" disabled>
                <option value="">{f(c['any'])}</option>{score_opts}
              </select>
            </label>
            <label>{f(c['sort_lbl'])}
              <select id="filter-sort" disabled>
                <option value="relevance">{f(c['s_rel'])}</option><option value="score">{f(c['s_score'])}</option>
                <option value="newest">{f(c['s_new'])}</option><option value="shortest">{f(c['s_short'])}</option><option value="longest">{f(c['s_long'])}</option>
              </select>
            </label>
          </div>
          <button id="search-reset" class="search-reset" type="button" disabled>{f(c['clear'])}</button>
        </form>

        <section class="tag-directory tag-directory-compact" aria-labelledby="tag-directory-title">
          <details class="tag-directory-drawer">
            <summary>
              <div class="tag-directory-summary-copy">
                <p class="section-label" style="margin-bottom:2px;">Tag directory</p>
                <strong id="tag-directory-title">{f(c['tag_h'])}</strong>
                <span>{f(c['tag_s'])}</span>
              </div>
              <span class="tag-directory-toggle">{f(c['tag_open'])}</span>
            </summary>
            <div class="tag-directory-drawer-body">
              <div class="tag-directory-heading">
                <label for="tag-filter">{f(c['tag_h'])}
                  <input id="tag-filter" type="search" placeholder="{f(c['tag_ph'])}" autocomplete="off" disabled />
                </label>
              </div>
              <p id="tag-status" class="tag-status" role="status" aria-live="polite">{f(c['tag_loading'])}</p>
              <div id="tag-list" class="tag-directory-list" aria-label="Tags"></div>
              <button id="tag-show-all" class="tag-show-all" type="button" disabled hidden>{f(c['tag_all'])}</button>
            </div>
          </details>
          <div id="active-tag" class="active-tag" hidden>
            <span>{f(c['tag_sel'])} <strong id="active-tag-name"></strong></span>
            <button id="clear-tag" type="button" disabled>{f(c['tag_clear'])}</button>
          </div>
        </section>

        <div class="discovery-modes" aria-label="Presets">
          <button type="button" data-search-preset="popular" aria-pressed="false" disabled>{f(c['p_pop'])}</button>
          <button type="button" data-search-preset="short" aria-pressed="false" disabled>{f(c['p_short'])}</button>
          <button type="button" data-search-preset="long" aria-pressed="false" disabled>{f(c['p_long'])}</button>
          <button type="button" data-search-preset="eerie" aria-pressed="false" disabled>{f(c['p_eerie'])}</button>
          <button type="button" data-search-preset="strange" aria-pressed="false" disabled>{f(c['p_strange'])}</button>
          <button type="button" data-search-preset="world" aria-pressed="false" disabled>{f(c['p_world'])}</button>
          <button type="button" data-search-preset="recent" aria-pressed="false" disabled>{f(c['p_recent'])}</button>
        </div>

        <div class="discovery-result-bar">
          <p id="search-status" role="status" aria-live="polite">{f(c['loading'])}</p>
        </div>
        <div id="search-results" class="search-results-grid">
{ssr_cards}
        </div>
        <nav id="search-pagination" class="search-pagination" aria-label="Pagination"></nav>
        <noscript><p class="card">{f(c['noscript'])}</p></noscript>
      </section>

      {ad_slot_html("mid", variant="banner", name="Search Results Footer Ad", size="Responsive Horizontal", aria_label="Advertisement")}

      <section class="discovery-about" aria-labelledby="about-discovery-title">
        <p class="section-label">How it works</p>
        <h2 id="about-discovery-title" class="section-title-lg">{f(c['about_h'])}</h2>
        <div class="grid-2">
          <div class="card">
            <h3>{f(c['a1_h'])}</h3>
            <p>{f(c['a1_p'])}</p>
          </div>
          <div class="card">
            <h3>{f(c['a2_h'])}</h3>
            <p>{f(c['a2_p'])}</p>
          </div>
        </div>
        <p class="ft-muted">{f(c['note'])}</p>
      </section>
    </main>"""
    return layout(
        "discover",
        lang,
        title=c["title"],
        description=c["desc"],
        brand_line="SCP Article Search",
        h1="SCP Docs",
        page_title=NAV_TOOLS[lang]["discover"],
        body=body,
        og_type="website",
        image=True,
        script="assets/discovery.js",
    )


def build_reading_page(lang: str) -> str:
    from reading_ssr import render_reading_ssr
    from released_product_copy import x_spotlight_card

    copy = READING_LOCALES[lang]
    home = page_file("index", lang)
    if lang == "ja":
        back_href = "discover-ja.html"
        back_label = copy["back"]
    elif lang == "en":
        back_href = "discover.html"
        back_label = "Search the full English catalog →"
    else:
        back_href = home
        back_label = f"{LANGS[lang].footer_back} →"
    asset_locale = lang.lower()
    ssr = render_reading_ssr(lang, asset_locale, fallback_loading=copy["loading"])
    tail_block = (
        "      "
        + ad_slot_html(
            "bottom",
            variant="banner",
            name="記事リスト下・横長広告" if lang == "ja" else "Collection Footer Ad",
            size="レスポンシブ横長" if lang == "ja" else "Responsive Horizontal",
            aria_label="広告" if lang == "ja" else "Advertisement",
        )
        if lang in SIDEBAR_LOCALES
        else x_spotlight_card(lang, X_URL)
    )
    body = f"""
    <main class="main-pad reading-page" data-reading-locale="{lang}" data-reading-assets="{asset_locale}">
      <section class="discovery-hero search-catalog-hero" aria-labelledby="reading-page-title">
        <p class="section-label">{copy['eyebrow']}</p>
        <h1 id="reading-page-title" class="hero-title"><span class="accent">{copy['hero']}</span></h1>
        <p class="hero-lede">{copy['lede']}</p>
        <a class="home-text-link" href="{back_href}">{back_label}</a>
      </section>

      <section class="reading-lists" aria-labelledby="reading-lists-title">
        <div class="reading-lists-intro">
          <div>
            <p class="section-label">Theme collections</p>
            <h2 id="reading-lists-title" class="section-title-lg">{copy['choose']}</h2>
            <p>{copy['choose_copy']}</p>
          </div>
          <span class="archive-stamp" aria-hidden="true"><strong id="reading-list-total">{ssr['total']}</strong><br />{copy['lists']}</span>
        </div>
        <div id="reading-category-bar" class="reading-category-bar" role="group" aria-label="{escape(copy['choose'], quote=True)}">
{ssr['categories_html']}
        </div>
        <div id="reading-theme-list" class="reading-theme-list" aria-label="{escape(copy['choose'], quote=True)}">
{ssr['buttons_html']}
        </div>
        <div id="reading-list-panel" class="reading-list-panel" aria-live="polite">
{ssr['panel_html']}
        </div>
{ssr.get('directory_html', '')}
        <details class="reading-list-sources">
          <summary>{copy['source_summary']}</summary>
          <p>{copy['source_copy']}</p>
          <div id="reading-list-references" class="reading-list-references">
{ssr['references_html']}
          </div>
        </details>
      </section>
{tail_block}
    </main>"""
    return layout(
        "reading", lang, title=copy["title"], description=copy["description"],
        brand_line="Reading collections", h1="SCP Docs", page_title=copy["footer"],
        body=body, og_type="website", image=True, script="assets/reading-lists.js",
        reading_themes=ssr["themes"],
    )


def build_recommend_page(lang: str) -> str:
    from released_product_copy import x_spotlight_card
    from taste_locale_copy import TASTE_LOCALE_COPY

    x_card = x_spotlight_card(lang, X_URL)
    if lang == "ja":
        body = f"""
    <main class="main-pad tool-page" data-recommend-locale="ja" data-taste-catalog="assets/taste-ja.json">
      <section class="discovery-hero search-catalog-hero recommend-hero-compact" aria-labelledby="recommend-title">
        <p class="section-label">TASTE-BASED SCP PICKER</p>
        <h1 id="recommend-title" class="hero-title">好きな作品・記事の中身から<span class="accent">SCPを選ぶ。</span></h1>
        <p class="hero-lede">好きなSCPや、怖さ・読後感・雰囲気・テーマなどの要素を選ぶだけ。世界中の公式サイトの24,000本以上のSCP報告書の分析データをもとに、好みに近い5本を提案します。</p>
      </section>

      <section class="recommend-quiz-section" aria-label="好みからSCPを選ぶ">
        <div id="recommend-app"></div>
        <noscript><p class="card">好みからSCPを選ぶ機能にはJavaScriptが必要です。</p></noscript>
        <div class="hero-secondary-links" style="margin-top:20px;">
          <a href="discover-ja.html">条件を指定して詳しく探す →</a>
          <a href="reading-ja.html">24のテーマ選書リストを見る →</a>
          <a href="links-ja.html">SCP解説・リンク集を見る →</a>
        </div>
      </section>
{x_card}
    </main>"""
        return layout(
            "recommend",
            "ja",
            title="好みからSCPを選ぶ（好きな作品・記事の中身から探す） — SCP Docs",
            description="好きなSCPや怖さ・読後感・雰囲気・テーマから、世界中の公式サイトの24,000本以上のSCP報告書をもとに好みに近い5本を提案します。",
            brand_line="好みから選ぶ",
            h1="SCP Docs",
            page_title="好みから選ぶ",
            body=body,
            og_type="website",
            image=True,
            script="assets/recommend.js",
        )

    if lang == "en":
        body = f"""
    <main class="main-pad tool-page" data-recommend-locale="en" data-taste-catalog="assets/taste-en.json">
      <section class="discovery-hero search-catalog-hero recommend-hero-compact" aria-labelledby="recommend-title">
        <p class="section-label">TASTE-BASED SCP PICKER</p>
        <h1 id="recommend-title" class="hero-title">Pick SCPs by <span class="accent">what you actually like.</span></h1>
        <p class="hero-lede">Start from 1–2 SCPs you enjoyed or combine scare level, aftertaste, mood, themes, and format. Powered by analysis of 24,000+ SCP reports from official sites worldwide.</p>
      </section>

      <section class="recommend-quiz-section" aria-label="Pick SCPs by taste">
        <div id="recommend-app"></div>
        <noscript><p class="card">JavaScript is required to use the taste-based SCP picker.</p></noscript>
        <div class="hero-secondary-links" style="margin-top:20px;">
          <a href="discover.html">Search the full catalog →</a>
          <a href="reading.html">Browse themed collections →</a>
          <a href="links.html">Browse SCP Links &amp; Explainers →</a>
        </div>
      </section>
{x_card}
    </main>"""
        return layout(
            "recommend",
            "en",
            title="Pick SCPs by Taste & Content — SCP Docs",
            description="Find your next SCP from 24,000+ official reports worldwide by choosing SCPs you like or mixing scare level, aftertaste, mood, themes, and format.",
            brand_line="Pick by Taste",
            h1="SCP Docs",
            page_title="Pick by Taste",
            body=body,
            og_type="website",
            image=True,
            script="assets/recommend.js",
        )

    import json

    tc = TASTE_LOCALE_COPY[lang]
    slug = lang.lower()
    f = escape
    i18n_payload = {"ui": tc.get("ui", {}), "share": tc.get("share", {})}
    if "groups" in tc:
        i18n_payload["groups"] = tc["groups"]
    i18n_json = json.dumps(i18n_payload, ensure_ascii=False).replace("</", "<\\/")
    h1_raw = str(tc["h1"])
    if "，" in h1_raw:
        p1, p2 = h1_raw.split("，", 1)
        h1_html = f'{f(p1)}，<span class="nowrap">{f(p2)}</span>'
    else:
        h1_html = f(h1_raw)
    body = f"""
    <main class="main-pad tool-page" data-recommend-locale="{f(slug)}" data-taste-catalog="assets/taste-{f(slug)}.json">
      <section class="discovery-hero search-catalog-hero recommend-hero-compact" aria-labelledby="recommend-title">
        <p class="section-label">TASTE-BASED SCP PICKER</p>
        <h1 id="recommend-title" class="hero-title"><span class="accent">{h1_html}</span></h1>
        <p class="hero-lede">{f(str(tc['lede']))}</p>
      </section>

      <section class="recommend-quiz-section" aria-label="{f(str(tc['page_title']))}">
        <div id="recommend-app"></div>
        <script id="recommend-i18n" type="application/json">{i18n_json}</script>
        <noscript><p class="card">{f(str(tc['noscript']))}</p></noscript>
        <div class="hero-secondary-links" style="margin-top:20px;">
          <a href="{page_file('discover', lang)}">{f(str(tc['link_discover']))}</a>
          <a href="{page_file('links', lang)}">{f(str(tc['link_links']))}</a>
        </div>
      </section>
{x_card}
    </main>"""
    return layout(
        "recommend",
        lang,
        title=str(tc["title"]),
        description=str(tc["desc"]),
        brand_line="Pick by Taste",
        h1="SCP Docs",
        page_title=str(tc["page_title"]),
        body=body,
        og_type="website",
        image=True,
        script="assets/recommend.js",
    )


def build_links_page(lang: str) -> str:
    from links_page import build_links_body

    is_ja = lang == "ja"
    mid_ad = ad_slot_html(
        "mid",
        variant="banner",
        name="リンク集・中盤横長広告" if is_ja else "Links Directory Mid Ad",
        size="レスポンシブ横長" if is_ja else "Responsive Horizontal",
        aria_label="広告" if is_ja else "Advertisement",
    )
    bottom_ad = ad_slot_html(
        "bottom",
        variant="banner",
        name="リンク集・下部横長広告" if is_ja else "Links Directory Bottom Ad",
        size="レスポンシブ横長" if is_ja else "Responsive Horizontal",
        aria_label="広告" if is_ja else "Advertisement",
    )
    body = build_links_body(lang, mid_ad=mid_ad, bottom_ad=bottom_ad)
    if is_ja:
        return layout(
            "links",
            "ja",
            title="SCP解説・リンク集（アニヲタWiki・ピクシブ百科事典・公式ガイド） — SCP Docs",
            description="SCP財団の公式Wiki・初心者ガイドに加え、アニヲタWiki(仮)・ピクシブ百科事典・ニコニコ大百科・r/SCPDeclassifiedなど評判の高い解説サイトを1ページにまとめたリンク集です。",
            brand_line="SCP Portal / Links",
            h1="SCP Docs",
            page_title="解説・リンク集",
            body=body,
            og_type="website",
            image=True,
        )
    if lang == "en":
        return layout(
            "links",
            "en",
            title="SCP Links & Explainers Directory — SCP Docs",
            description="Curated SCP Foundation link directory: official SCP Wiki hubs, newcomer guides, r/SCPDeclassified, The Exploring Series, The Volgun, and SCP Docs discovery tools.",
            brand_line="SCP Portal / Links",
            h1="SCP Docs",
            page_title="Links & Explainers",
            body=body,
            og_type="website",
            image=True,
        )
    lc = LINKS_COPY[lang]
    return layout(
        "links",
        lang,
        title=lc["title"],
        description=lc["desc"],
        brand_line="SCP Portal / Links",
        h1="SCP Docs",
        page_title=lc["page_title"],
        body=body,
        og_type="website",
        image=True,
    )


def build_changelog_page(lang: str) -> str:
    from changelog_page import CHANGELOG_TEXT, changelog_body

    title, lede = CHANGELOG_TEXT[lang]
    return layout(
        "changelog",
        lang,
        title=f"{title} — SCP Docs",
        description=lede,
        brand_line=title,
        h1="SCP Docs",
        page_title=title,
        body=changelog_body(lang, APP_STORE_URL),
        image=True,
    )


def write_pages() -> None:
    import sys
    preserved = {
        path: path.read_bytes()
        for path in ROOT.glob("privacy*.html")
    } if "--product-only" in sys.argv else {}
    for lang in LANGS:
        (ROOT / page_file("discover", lang)).write_text(
            build_discover_page(lang), encoding="utf-8"
        )
        (ROOT / page_file("recommend", lang)).write_text(
            build_recommend_page(lang), encoding="utf-8"
        )
        (ROOT / page_file("links", lang)).write_text(
            build_links_page(lang), encoding="utf-8"
        )

        index = INDEX[lang]
        (ROOT / page_file("index", lang)).write_text(
            layout(
                "index",
                lang,
                title=index["title"],
                description=index["description"],
                brand_line="SCP記事を探す・読む" if lang == "ja" else "File: SCP-DOCS-APP / Level 2 clearance",
                h1="SCP Docs",
                page_title=LANGS[lang].nav["index"],
                body=index["body"],
                og_type="website",
                image=True,
                script="assets/fresh-feed.js",
            ),
            encoding="utf-8",
        )

        (ROOT / page_file("reading", lang)).write_text(
            build_reading_page(lang), encoding="utf-8"
        )

        (ROOT / page_file("changelog", lang)).write_text(
            build_changelog_page(lang), encoding="utf-8"
        )

        if lang in {"en", "ja"}:
            from guides_pages import build_guide_page
            for guide_key in ("guide-classes", "guide-glossary", "guide-goi"):
                (ROOT / page_file(guide_key, lang)).write_text(
                    build_guide_page(guide_key, lang, layout_fn=layout, ad_slot_fn=ad_slot_html),
                    encoding="utf-8",
                )

        features = FEATURES[lang]
        (ROOT / page_file("features", lang)).write_text(
            layout(
                "features",
                lang,
                title=features["title"],
                description=features["description"],
                brand_line="Field Guide / Feature Brief",
                h1="SCP Docs",
                page_title=LANGS[lang].nav["features"],
                body=features["body"],
                image=True,
            ),
            encoding="utf-8",
        )

        # privacy*.html は手で足した開示（Firebase の計測・外部連携・広告の配信元など）が正本で、
        # PRIVACY_TEXT はそれに追いついていない。上書きすると開示が消えるので、ファイルがあれば書かない。
        privacy = PRIVACY_TEXT[lang]
        if not (ROOT / page_file("privacy", lang)).exists():
            (ROOT / page_file("privacy", lang)).write_text(
                layout(
                    "privacy",
                    lang,
                    title=privacy["title"],
                    description=privacy["description"],
                    brand_line="Legal / Privacy",
                    h1=privacy["heading"],
                    page_title=LANGS[lang].nav["privacy"],
                    body=prose_page(privacy, "privacy", lang),
                ),
                encoding="utf-8",
            )

        support = current_support_copy(SUPPORT_TEXT[lang], lang)
        (ROOT / page_file("support", lang)).write_text(
            layout(
                "support",
                lang,
                title=support["title"],
                description=support["description"],
                brand_line="Help / Channel",
                h1=support["heading"],
                page_title=LANGS[lang].nav["support"],
                body=support_body(support, lang),
                image=True,
                faqs=support["faqs"],
            ),
            encoding="utf-8",
        )

        terms = TERMS_TEXT[lang]
        (ROOT / page_file("terms", lang)).write_text(
            layout(
                "terms",
                lang,
                title=terms["title"],
                description=terms["description"],
                brand_line="Legal / Terms",
                h1=terms["heading"],
                page_title=LANGS[lang].nav["terms"],
                body=prose_page(terms, "terms", lang),
            ),
            encoding="utf-8",
        )

        safety = SAFETY_TEXT[lang]
        (ROOT / page_file("rating-safety", lang)).write_text(
            layout(
                "rating-safety",
                lang,
                title=safety["title"],
                description=safety["description"],
                brand_line="Legal / Rating & Safety",
                h1=safety["heading"],
                page_title=LANGS[lang].nav["rating-safety"],
                body=prose_page(safety, "rating-safety", lang),
            ),
            encoding="utf-8",
        )

    for name, target, title in [
        ("privacy-en.html", "privacy.html", "Redirecting to Privacy Policy - SCP Docs"),
        ("terms-en.html", "terms.html", "Redirecting to Terms of Use - SCP Docs"),
    ]:
        (ROOT / name).write_text(
            dedent(
                f"""\
                <!DOCTYPE html>
                <html lang="en">

                <head>
                  <meta charset="utf-8" />
                  <meta name="viewport" content="width=device-width, initial-scale=1" />
                  <meta name="apple-itunes-app" content="app-id=6765882660" />
                  <meta http-equiv="refresh" content="0; url={target}" />
                  <link rel="canonical" href="{BASE_URL}/{target}" />
                  <title>{title}</title>
                  <script>
                    window.location.replace("{target}");
                  </script>
                </head>

                <body>
                  <p>Redirecting to <a href="{target}">{target}</a>.</p>
                </body>

                </html>
                """
            ),
            encoding="utf-8",
        )

    for path, content in preserved.items():
        if path.read_bytes() != content:
            path.write_bytes(content)


from released_product_copy import install as install_released_product_copy

install_released_product_copy(globals())

from home_v3 import install as install_home_v3

install_home_v3(globals())

if __name__ == "__main__":
    write_pages()
