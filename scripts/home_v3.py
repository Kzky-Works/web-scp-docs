"""Home page v3 (2026-12-12): the site's own tools first, the iOS app after.

Owner direction: strengthen the SCP docs brand. Lead with what this site can do
(search, 3-question picker, themes, explainer links, daily feed), then invite
visitors to try the iOS app. Japanese first; other languages follow after review.
"""
from __future__ import annotations

from html import escape

HOME_V3_LANGS = {"ja"}

HEADER_TAGLINE = {
    "ja": "SCP報告書の検索・おすすめ・解説ガイド",
    "en": "Search, picks and guides for SCP reports",
}


def header_tagline(lang: str) -> str:
    return HEADER_TAGLINE.get(lang, HEADER_TAGLINE["en"])


def _changelog_rows(limit: int = 2) -> str:
    from changelog_page import published_versions

    rows = []
    for entry in published_versions()[:limit]:
        notes = entry["notes"]["ja"]
        items = "".join(f"<li>{escape(line)}</li>" for line in notes)
        rows.append(
            f'<div class="v3-log-row"><div><strong>{escape(entry["version"])}</strong>'
            f'<time datetime="{escape(entry["date"])}">{escape(entry["date"])}</time></div>'
            f"<ul>{items}</ul></div>"
        )
    return "\n".join(rows)


def build_ja_body(g) -> str:
    from fresh_feed_ui import render_fresh_feed_section

    app_store = g["APP_STORE_URL"]
    mid_ad = g["ad_slot_html"]("mid", variant="banner", name="本文間・横長広告", size="レスポンシブ横長", aria_label="広告")
    bottom_ad = g["ad_slot_html"]("bottom", variant="banner", name="フッター直前・横長広告", size="レスポンシブ横長", aria_label="広告")
    fresh_feed = render_fresh_feed_section("ja")
    return f"""
    <main class="main-pad home-v3">
      <section class="v3-hero" aria-labelledby="hero-title">
        <p class="v3-kicker">SEARCH · 24,000+ SCP REPORTS</p>
        <h1 id="hero-title" class="v3-title">世界中のSCP報告書を<br />番号・タグ・気分で探す</h1>
        <p class="v3-lede">各国の公式サイトにある24,000本以上の報告書を横断して探せます。見つけた記事は公式サイトで、またはSCP docsアプリで読めます。</p>
        <form class="v3-search" action="discover-ja.html" method="get" role="search">
          <label class="visually-hidden" for="home-catalog-query">SCP記事を検索</label>
          <input id="home-catalog-query" name="q" type="search" placeholder="番号・タイトル・タグ（例：173、ミーム）" autocomplete="off" />
          <button type="submit">検索</button>
        </form>
        <div class="v3-chips" aria-label="よく使う絞り込み">
          <a href="discover-ja.html?mode=popular">#高評価</a><a href="discover-ja.html?mode=short">#短く読める</a>
          <a href="discover-ja.html?kind=Tale">#Tale</a><a href="discover-ja.html?kind=Canon">#カノン</a><a href="discover-ja.html?kind=GoI">#要注意団体</a>
        </div>
        <p class="v3-apphint">iOSアプリもあります。<a href="#app">アプリを見る ↓</a></p>
      </section>

      <section class="v3-section" aria-labelledby="tools-title">
        <p class="v3-kicker">このサイトでできること</p>
        <h2 id="tools-title" class="v3-h2">4つの方法でSCPを探せます</h2>
        <div class="v3-tools">
          <a class="v3-tool" href="discover-ja.html"><b>条件で探す</b><span>タグ、オブジェクトクラス、長さ、評価で絞り込み</span><i>記事を探す →</i></a>
          <a class="v3-tool" href="recommend-ja.html"><b>おすすめ診断</b><span>3つの質問に答えると、合いそうな3本を出します</span><i>診断する →</i></a>
          <a class="v3-tool" href="reading-ja.html"><b>テーマで読む</b><span>ホラー、短編、SFなど、気分に合う一覧から選ぶ</span><i>テーマを見る →</i></a>
          <a class="v3-tool" href="links-ja.html"><b>解説リンク集</b><span>記事ごとの解説ページや動画を2,300件以上</span><i>解説を探す →</i></a>
        </div>
      </section>

{fresh_feed}
      {mid_ad}

      <section class="v3-section v3-about" aria-labelledby="about-title">
        <div><p class="v3-kicker">はじめての方へ</p><h2 id="about-title" class="v3-h2">SCPってなに？</h2></div>
        <div>
          <p>SCP財団は、異常な物体や現象を「確保・収容・保護」する架空の組織を舞台にした共同創作です。世界中の書き手が、報告書の形で作品を書いて公開しています。</p>
          <p>まずは「おすすめ診断」か「#高評価」から読んでみるのがおすすめです。</p>
          <p class="v3-note">作品は CC BY-SA 3.0 で公開されています。本文・著者・ライセンスは各提供元サイト（公式サイト）が正本です。</p>
        </div>
      </section>

      <section id="app" class="v3-app" aria-labelledby="app-title">
        <div>
          <p class="v3-kicker">SCP DOCS APP · iPhone / iPad · 無料</p>
          <h2 id="app-title" class="v3-h2">SCP docs の iOS アプリもぜひお試しください</h2>
          <p>iPhone・iPadで、世界中のSCP報告書を同じ見やすい形で読めます。</p>
          <ul>
            <li>どの支部の記事も同じ見やすいレイアウトで表示</li>
            <li>続きから読む、お気に入り、後で読む</li>
            <li>海外支部の記事も日本語に翻訳して読める</li>
            <li>アカウント登録なし、iCloudで自動同期</li>
          </ul>
          <div class="v3-app-cta">
            <a class="v3-store" href="{app_store}" target="_blank" rel="noopener noreferrer">App Storeで入手（無料）</a>
            <a class="v3-more" href="features-ja.html">アプリの機能を詳しく見る →</a>
          </div>
        </div>
        <div class="v3-phones" aria-hidden="true">
          <img class="p1" src="assets/images/home-ja.png" alt="" loading="lazy" />
          <img class="p2" src="assets/images/reader-ja.png" alt="" loading="lazy" />
        </div>
      </section>

      <section class="v3-section v3-side" aria-label="更新履歴とX">
        <div>
          <p class="v3-kicker">更新履歴</p>
          <h2 class="v3-h3">最近のアップデート</h2>
          <div class="v3-log">
{_changelog_rows()}
          </div>
          <p><a href="changelog-ja.html">すべての更新履歴 →</a></p>
        </div>
        <div>
          <p class="v3-kicker">X</p>
          <h2 class="v3-h3">毎日のSCP Spotlight</h2>
          <div class="v3-xcard"><p>世界中の公式サイトから選んだSCPを毎日紹介しています。</p>
            <a href="{g['X_URL']}" target="_blank" rel="noopener noreferrer">@SCPdocs をフォロー ↗</a></div>
        </div>
      </section>
      {bottom_ad}
    </main>"""


def install(g) -> None:
    for lang in HOME_V3_LANGS:
        g["INDEX"][lang]["body"] = build_ja_body(g)
