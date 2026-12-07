"""Dedicated SCP Links & Explainers directory page builder (Japanese & English)."""
from __future__ import annotations

from html import escape


def build_links_body(lang: str, *, mid_ad: str, bottom_ad: str) -> str:
    f = escape
    if lang == "ja":
        return f"""
    <main class="main-pad links-page">
      <section class="hero search-catalog-hero" aria-labelledby="links-title">
        <p class="section-label">SCP Portal / Directory</p>
        <h2 id="links-title" class="hero-title">SCP<span class="accent">解説・リンク集。</span></h2>
        <p class="hero-lede">SCP財団の公式Wiki・初心者ガイドから、わかりやすいと評判の外部解説サイト（アニヲタWiki・ピクシブ百科事典・ニコニコ大百科）、英語圏の考察リソースまで1ページに整理しました。</p>
        <form id="explainer-lookup-form" class="explainer-lookup" data-lookup-locale="ja" role="search">
          <label for="explainer-lookup-query">SCP番号・キーワードで各解説サイトを一括検索</label>
          <div class="hero-catalog-search-row">
            <input id="explainer-lookup-query" type="search" value="SCP-173" placeholder="例：173、SCP-040-JP、SCP-3000" autocomplete="off" />
            <button type="submit">リンクを更新</button>
          </div>
          <div class="lookup-presets" aria-label="定番SCPの例">
            <button type="button" data-lookup-preset="SCP-173">SCP-173</button>
            <button type="button" data-lookup-preset="SCP-040-JP">SCP-040-JP</button>
            <button type="button" data-lookup-preset="SCP-096">SCP-096</button>
            <button type="button" data-lookup-preset="SCP-682">SCP-682</button>
            <button type="button" data-lookup-preset="SCP-3000">SCP-3000</button>
            <button type="button" data-lookup-preset="SCP-2000">SCP-2000</button>
          </div>
          <div id="explainer-lookup-results" class="lookup-results" aria-live="polite"></div>
        </form>
      </section>

      <section class="links-section" aria-labelledby="links-explainers-ja">
        <p class="section-label">Japanese Explainers</p>
        <h2 id="links-explainers-ja" class="section-title-lg">わかりやすい日本語のSCP解説サイト</h2>
        <p class="lede">「本文が難解で意味がつかめない」「背景設定や元ネタを知りたい」というときに頼りになる代表的な解説サイトです。</p>
        <div class="links-grid">
          <a class="link-card link-card-featured" href="https://w.atwiki.jp/aniwotawiki/pages/28674.html" target="_blank" rel="noopener noreferrer">
            <span class="link-card-tag">総合解説 · 評判高</span>
            <h3>アニヲタWiki(仮) — SCP Foundation ↗</h3>
            <p>SCP財団の世界観・用語・主要オブジェクトを噛み砕いた語り口で解説。難解なSCPの要約や考察のわかりやすさに定評があります。</p>
          </a>
          <a class="link-card" href="https://w.atwiki.jp/aniwotawiki/tag/SCP%E8%B2%A1%E5%9B%A3" target="_blank" rel="noopener noreferrer">
            <span class="link-card-tag">タグ一覧</span>
            <h3>アニヲタWiki(仮)「SCP財団」記事一覧 ↗</h3>
            <p>アニヲタWiki内のSCP関連個別解説ページを一覧から辿れます。</p>
          </a>
          <a class="link-card link-card-featured" href="https://dic.pixiv.net/a/SCP%E8%B2%A1%E5%9B%A3" target="_blank" rel="noopener noreferrer">
            <span class="link-card-tag">百科事典 · 関連リンク豊富</span>
            <h3>ピクシブ百科事典 — SCP財団 ↗</h3>
            <p>主要SCP・要注意団体（GoI）・日本支部の名作がコンパクトにまとまっており、関連イラストやタグ回遊もしやすい定番辞典です。</p>
          </a>
          <a class="link-card" href="https://dic.nicovideo.jp/a/SCP+Foundation" target="_blank" rel="noopener noreferrer">
            <span class="link-card-tag">大百科 · ネット文化</span>
            <h3>ニコニコ大百科 — SCP Foundation ↗</h3>
            <p>基本ルールや定番SCPの概要、動画・コミュニティ文脈での人気記事を網羅した解説ページです。</p>
          </a>
        </div>
      </section>

      {mid_ad}

      <section class="links-section" aria-labelledby="links-official-ja">
        <p class="section-label">Official Archives &amp; Guides</p>
        <h2 id="links-official-ja" class="section-title-lg">公式Wiki・入門ガイド</h2>
        <div class="links-grid">
          <a class="link-card" href="https://scp-jp.wikidot.com/" target="_blank" rel="noopener noreferrer">
            <span class="link-card-tag">公式 · 日本支部</span>
            <h3>SCP財団 日本支部（SCP-JP） ↗</h3>
            <p>日本語SCPの正本サイト。SCP-JPオリジナル作品、英語・他支部からの翻訳記事、Tale、カノンが公開されています。</p>
          </a>
          <a class="link-card" href="https://scp-jp.wikidot.com/guide-for-newcomers" target="_blank" rel="noopener noreferrer">
            <span class="link-card-tag">公式入門</span>
            <h3>SCP-JP はじめての方へ ↗</h3>
            <p>財団とは何か、報告書の読み方、CCライセンスの基本を公式が案内する入門ページ。</p>
          </a>
          <a class="link-card" href="https://scp-jp.wikidot.com/object-classes" target="_blank" rel="noopener noreferrer">
            <span class="link-card-tag">公式用語</span>
            <h3>オブジェクトクラス解説（Safe / Euclid / Keter 等） ↗</h3>
            <p>収容難易度の基準（箱テスト）や Thaumiel・Neutralized・Esoteric クラスの定義を確認できます。</p>
          </a>
          <a class="link-card" href="https://scp-wiki.wikidot.com/" target="_blank" rel="noopener noreferrer">
            <span class="link-card-tag">公式 · 英語本家</span>
            <h3>SCP Foundation（英語本家 Wiki） ↗</h3>
            <p>世界最大のSCPアーカイブ。未翻訳の最新シリーズや英語オリジナルTaleの一次ソースです。</p>
          </a>
          <a class="link-card" href="https://scp-int.wikidot.com/" target="_blank" rel="noopener noreferrer">
            <span class="link-card-tag">公式 · 国際ハブ</span>
            <h3>SCP-INT（国際翻訳アーカイブ） ↗</h3>
            <p>韓国・フランス・ロシア・中国・ドイツなど各国の名作SCPを横断して紹介する国際支部ハブ。</p>
          </a>
        </div>
      </section>

      <section class="links-section" aria-labelledby="links-overseas-ja">
        <p class="section-label">English Deep-Dive Explainers</p>
        <h2 id="links-overseas-ja" class="section-title-lg">海外（英語圏）の定番解説・考察リソース</h2>
        <p class="lede">英語圏でも「難解SCPの解説」に特化した有名コミュニティ・チャンネルが親しまれています。未翻訳記事の背景を知りたいときにも役立ちます。</p>
        <div class="links-grid">
          <a class="link-card" href="https://www.reddit.com/r/SCPDeclassified/" target="_blank" rel="noopener noreferrer">
            <span class="link-card-tag">Reddit · 構造考察</span>
            <h3>r/SCPDeclassified ↗</h3>
            <p>英語圏で最も評価の高いテキスト解説コミュニティ。長編・難解SCPの伏線や隠された構造を丁寧に解体してくれます。</p>
          </a>
          <a class="link-card" href="https://www.youtube.com/@TheExploringSeries" target="_blank" rel="noopener noreferrer">
            <span class="link-card-tag">YouTube · ストーリー解説</span>
            <h3>The Exploring Series ↗</h3>
            <p>複雑なカノン・GoI・SCP-001提言などを物語としてわかりやすく解説する英語圏屈指の人気チャンネル。</p>
          </a>
          <a class="link-card" href="https://www.youtube.com/@TheVolgun" target="_blank" rel="noopener noreferrer">
            <span class="link-card-tag">YouTube · 朗読アーカイブ</span>
            <h3>The Volgun ↗</h3>
            <p>財団の音声記録のような演出で報告書を朗読する、海外ファンの定番チャンネルです。</p>
          </a>
        </div>
      </section>

      <section class="links-section" aria-labelledby="links-site-ja">
        <p class="section-label">SCP Docs Tools</p>
        <h2 id="links-site-ja" class="section-title-lg">当サイト（SCP Docs）のツール＆毎日更新フィード</h2>
        <div class="links-grid">
          <a class="link-card" href="index-ja.html#fresh-feed-title">
            <span class="link-card-tag">毎朝自動更新</span>
            <h3>新着・話題のSCP＆今日のピックアップ →</h3>
            <p>新着記事・最近話題の高評価作・日替わり3選を毎朝自動で更新しています。</p>
          </a>
          <a class="link-card" href="discover-ja.html">
            <span class="link-card-tag">全16,900+件</span>
            <h3>詳細カタログ検索（タグ・長さ・評価） →</h3>
            <p>番号・タグ・Object Class・文字数・Wiki評価で細かく絞り込めます。</p>
          </a>
          <a class="link-card" href="reading-ja.html">
            <span class="link-card-tag">テーマ選書</span>
            <h3>テーマで読むSCP →</h3>
            <p>ホラー、短編、心に残る記事、SF、食べものなど気分から選べます。</p>
          </a>
          <a class="link-card" href="recommend-ja.html">
            <span class="link-card-tag">3タップ診断</span>
            <h3>3問SCPおすすめ診断 →</h3>
            <p>気分・長さ・定番/穴場の3問から、今読むべき3本を提案します。</p>
          </a>
          <a class="link-card" href="card-maker-ja.html">
            <span class="link-card-tag">画像生成</span>
            <h3>推しSCPまとめカードメーカー →</h3>
            <p>お気に入りSCPの4選・6選・9選を財団デザインPNGにしてシェア。</p>
          </a>
          <a class="link-card" href="feed-ja.xml">
            <span class="link-card-tag">RSS 2.0</span>
            <h3>新着・日替わりピックアップ RSSフィード →</h3>
            <p>RSSリーダーやDiscord Botで毎日の新着SCPを受け取れます。</p>
          </a>
        </div>
        <p class="scope-note">※ 各外部解説サイトは第三者が運営する独立したウェブサイトです。記事本文・著者表示・CC BY-SA 3.0ライセンスの正本は各SCP公式Wikiをご参照ください。</p>
      </section>

      {bottom_ad}
    </main>"""

    return f"""
    <main class="main-pad links-page">
      <section class="hero search-catalog-hero" aria-labelledby="links-title">
        <p class="section-label">SCP Portal / Directory</p>
        <h2 id="links-title" class="hero-title">SCP <span class="accent">Links &amp; Explainers.</span></h2>
        <p class="hero-lede">A curated portal to official SCP Wiki archives, newcomer guides, trusted community explainers like r/SCPDeclassified and The Exploring Series, and SCP Docs discovery tools.</p>
        <form id="explainer-lookup-form" class="explainer-lookup" data-lookup-locale="en" role="search">
          <label for="explainer-lookup-query">Look up any SCP across explainer hubs</label>
          <div class="hero-catalog-search-row">
            <input id="explainer-lookup-query" type="search" value="SCP-173" placeholder="e.g. 173, SCP-3000, SCP-096" autocomplete="off" />
            <button type="submit">Update links</button>
          </div>
          <div class="lookup-presets" aria-label="Popular SCP examples">
            <button type="button" data-lookup-preset="SCP-173">SCP-173</button>
            <button type="button" data-lookup-preset="SCP-096">SCP-096</button>
            <button type="button" data-lookup-preset="SCP-682">SCP-682</button>
            <button type="button" data-lookup-preset="SCP-3000">SCP-3000</button>
            <button type="button" data-lookup-preset="SCP-5000">SCP-5000</button>
            <button type="button" data-lookup-preset="SCP-7000">SCP-7000</button>
          </div>
          <div id="explainer-lookup-results" class="lookup-results" aria-live="polite"></div>
        </form>
      </section>

      <section class="links-section" aria-labelledby="links-explainers-en">
        <p class="section-label">Community Explainers &amp; Deep Dives</p>
        <h2 id="links-explainers-en" class="section-title-lg">Trusted SCP explanation hubs</h2>
        <p class="lede">When an article hides its story behind redactions, formats, or deep canon lore, these community-trusted hubs break it down clearly.</p>
        <div class="links-grid">
          <a class="link-card link-card-featured" href="https://www.reddit.com/r/SCPDeclassified/" target="_blank" rel="noopener noreferrer">
            <span class="link-card-tag">Reddit · Text Breakdown</span>
            <h3>r/SCPDeclassified ↗</h3>
            <p>The gold standard for written SCP explanations — thorough breakdowns of layered narratives, hidden clues, and complex lore arcs.</p>
          </a>
          <a class="link-card link-card-featured" href="https://www.youtube.com/@TheExploringSeries" target="_blank" rel="noopener noreferrer">
            <span class="link-card-tag">YouTube · Narrative Lore</span>
            <h3>The Exploring Series ↗</h3>
            <p>Long-form narrative explanations of SCPs, Canons, Groups of Interest, and SCP-001 proposals praised across the fandom.</p>
          </a>
          <a class="link-card" href="https://www.youtube.com/@TheVolgun" target="_blank" rel="noopener noreferrer">
            <span class="link-card-tag">YouTube · Audio Readings</span>
            <h3>The Volgun ↗</h3>
            <p>Immersive, in-universe readings of classic and modern SCP reports with archival sound design.</p>
          </a>
        </div>
      </section>

      {mid_ad}

      <section class="links-section" aria-labelledby="links-official-en">
        <p class="section-label">Official Archives &amp; Guides</p>
        <h2 id="links-official-en" class="section-title-lg">Official SCP Wiki &amp; newcomer guides</h2>
        <div class="links-grid">
          <a class="link-card" href="https://scp-wiki.wikidot.com/" target="_blank" rel="noopener noreferrer">
            <span class="link-card-tag">Official · Primary</span>
            <h3>SCP Wiki (English Branch) ↗</h3>
            <p>The primary source archive for English SCP reports, Tales, Canons, and GoI formats.</p>
          </a>
          <a class="link-card" href="https://scp-wiki.wikidot.com/guide-for-newcomers" target="_blank" rel="noopener noreferrer">
            <span class="link-card-tag">Official Guide</span>
            <h3>Guide for Newcomers ↗</h3>
            <p>Official orientation covering how the SCP universe works, reading tips, and community basics.</p>
          </a>
          <a class="link-card" href="https://scp-wiki.wikidot.com/object-classes" target="_blank" rel="noopener noreferrer">
            <span class="link-card-tag">Official Reference</span>
            <h3>Object Classes (Safe, Euclid, Keter &amp; more) ↗</h3>
            <p>Learn the Locked Box Test and containment classifications used across Foundation files.</p>
          </a>
          <a class="link-card" href="https://scp-wiki.wikidot.com/universe-hub" target="_blank" rel="noopener noreferrer">
            <span class="link-card-tag">Official Hub</span>
            <h3>Universe Hub ↗</h3>
            <p>Overview of major Foundations, Groups of Interest, Task Forces, and setting lore.</p>
          </a>
          <a class="link-card" href="https://scp-int.wikidot.com/" target="_blank" rel="noopener noreferrer">
            <span class="link-card-tag">Official · International</span>
            <h3>SCP-INT Translation Archive ↗</h3>
            <p>English translations of standout articles from Japan, Korea, France, Russia, China, Germany, and beyond.</p>
          </a>
          <a class="link-card" href="https://scp-jp.wikidot.com/" target="_blank" rel="noopener noreferrer">
            <span class="link-card-tag">Official · Japanese Branch</span>
            <h3>SCP-JP Archive ↗</h3>
            <p>One of the largest international SCP branches — readable in English right inside SCP Docs with in-app translation.</p>
          </a>
        </div>
      </section>

      <section class="links-section" aria-labelledby="links-site-en">
        <p class="section-label">SCP Docs Tools</p>
        <h2 id="links-site-en" class="section-title-lg">SCP Docs discovery tools &amp; daily feed</h2>
        <div class="links-grid">
          <a class="link-card" href="index.html#fresh-feed-title">
            <span class="link-card-tag">Updated Daily</span>
            <h3>New &amp; Trending SCPs + Daily Pick →</h3>
            <p>Automatically refreshed every day from the public catalog.</p>
          </a>
          <a class="link-card" href="discover.html">
            <span class="link-card-tag">20,000+ Articles</span>
            <h3>Full English Catalog Search →</h3>
            <p>Filter by tag, document type, Object Class, character length, and Wiki score.</p>
          </a>
          <a class="link-card" href="reading.html">
            <span class="link-card-tag">Curated</span>
            <h3>Themed Reading Collections →</h3>
            <p>Hand-picked lists for horror, short reads, sci-fi, and more.</p>
          </a>
          <a class="link-card" href="recommend.html">
            <span class="link-card-tag">3-Tap Quiz</span>
            <h3>3-Question SCP Picker →</h3>
            <p>Pick mood, length, and classic vs. hidden gem for 3 tailored recommendations.</p>
          </a>
          <a class="link-card" href="card-maker.html">
            <span class="link-card-tag">PNG Generator</span>
            <h3>Favorite SCP Card Maker →</h3>
            <p>Build a Foundation-styled 4, 6, or 9 favorite SCP card to share on X.</p>
          </a>
          <a class="link-card" href="feed.xml">
            <span class="link-card-tag">RSS 2.0</span>
            <h3>Daily SCP RSS Feed →</h3>
            <p>Subscribe in any RSS reader or Discord feed bot for daily SCP picks.</p>
          </a>
        </div>
        <p class="scope-note">External explainer websites and channels are independently operated third-party resources. Official article text, author credits, and CC BY-SA 3.0 licensing remain authoritative on the official SCP Wikis.</p>
      </section>

      {bottom_ad}
    </main>"""
