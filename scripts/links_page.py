"""Dedicated SCP Links & Explainers directory page builder (Japanese & English)."""
from __future__ import annotations

from html import escape

from guides_pages import guide_promo_strip
from scp_link_index import scp_page_href

APP_STORE_URL = "https://apps.apple.com/app/scp-docs/id6765882660"

POPULAR_SCP_PAGES = {
    "ja": [
        ("scp-173", "彫刻"), ("scp-040-jp", "ねこです"), ("scp-280-jp", "縮小する時空間異常"),
        ("scp-096", "シャイガイ"), ("scp-682", "不死身の爬虫類"), ("scp-087", "吹き抜けた階段"),
        ("scp-093", "紅海の円盤"), ("scp-055", "正体不明"), ("scp-049", "ペスト医師"),
        ("scp-294", "コーヒー自販機"), ("scp-348", "パパの贈り物"), ("scp-500", "万能薬"),
        ("scp-914", "ぜんまい仕掛け"), ("scp-999", "くすぐりオバケ"), ("scp-1762", "ドラゴンの逝く場所"),
        ("scp-2000", "機械仕掛けの神"), ("scp-2316", "校外学習"), ("scp-2521", "●●|●●●●●|●●|●"),
        ("scp-3000", "アナンタシェーシャ"), ("scp-3001", "レッド・リアリティ"), ("scp-3008", "古いイケア"),
        ("scp-5000", "どうして？"), ("scp-404-jp", "Not Found"), ("scp-444-jp", "アクセス不許可"),
    ],
    "en": [
        ("scp-173", "The Sculpture"), ("scp-049", "Plague Doctor"), ("scp-055", "[unknown]"),
        ("scp-087", "The Stairwell"), ("scp-093", "Red Sea Object"), ("scp-096", "The Shy Guy"),
        ("scp-106", "The Old Man"), ("scp-294", "Coffee Machine"), ("scp-348", "A Gift from Dad"),
        ("scp-500", "Panacea"), ("scp-682", "Hard-to-Destroy Reptile"), ("scp-914", "The Clockworks"),
        ("scp-999", "Tickle Monster"), ("scp-1762", "Where The Dragons Went"), ("scp-2000", "Deus Ex Machina"),
        ("scp-2316", "Field Trip"), ("scp-2521", "●●|●●●●●|●●|●"), ("scp-2935", "O, Death"),
        ("scp-3000", "Anantashesha"), ("scp-3001", "Red Reality"), ("scp-3008", "Infinite IKEA"),
        ("scp-3999", "Center of Everything"), ("scp-4999", "Someone to Watch Over Us"), ("scp-5000", "Why?"),
    ],
    "ko": [
        ("scp-173", "조각상"), ("scp-049", "역병 의사"), ("scp-055", "알 수 없음"),
        ("scp-087", "계단통"), ("scp-096", "부끄럼쟁이"), ("scp-106", "늙은이"),
        ("scp-682", "죽일 수 없는 파충류"), ("scp-914", "태엽장치"), ("scp-999", "간지럼 괴물"),
        ("scp-1762", "용들이 간 곳"), ("scp-2000", "데우스 엑스 마키나"), ("scp-2521", "●●|●●●●●|●●|●"),
        ("scp-3000", "아난타셰샤"), ("scp-3001", "적색 현실"), ("scp-3008", "지극히 평범한 옛 이케아"),
        ("scp-5000", "왜?"),
    ],
}


def _popular_scp_pages_section(lang: str) -> str:
    items = POPULAR_SCP_PAGES.get(lang)
    if not items:
        return ""
    f = escape
    chips = []
    for sid, short_title in items:
        href = scp_page_href(sid, lang)
        if not href:
            continue
        chips.append(
            f'          <a class="guide-scp-chip" href="{f(href)}">'
            f'<strong>{f(sid.upper())}</strong><span>{f(short_title)}</span></a>'
        )
    if not chips:
        return ""
    if lang == "ja":
        heading = "よく調べられる定番SCPの解説ページ"
        lede = "公式Wiki・アニヲタWiki・ピクシブ百科事典・解説動画・関連SCPを1ページにまとめた個別ガイドです。"
    elif lang == "ko":
        heading = "자주 찾는 대표 SCP 해설 페이지"
        lede = "공식 위키, 나무위키 해설, 관련 SCP를 한 페이지에 정리했습니다."
    else:
        heading = "Popular SCP Explainer & Wiki Pages"
        lede = "Direct hub pages combining official wiki links, verified breakdowns, Object Class, and related files."
    return f"""      <section class="links-section" aria-labelledby="popular-scp-pages-{f(lang)}">
        <p class="section-label">DIRECT SCP GUIDES</p>
        <h2 id="popular-scp-pages-{f(lang)}" class="section-title-lg">{f(heading)}</h2>
        <p class="lede">{f(lede)}</p>
        <div class="guide-scp-chips">
{chr(10).join(chips)}
        </div>
      </section>"""


RELEASE_NOTICE_632 = {
    "ja": "6.3.2 公開：作者・タグ・カノンのフォロー通知、日本語AI音声読み上げ＆プレーヤー",
    "en": "6.3.2 is out: follow authors, tags & canons, Japanese AI voices & read-aloud player",
    "fr": "6.3.2 disponible : suivi d’auteurs, tags et canons, voix IA japonaises et lecteur audio",
    "ru": "Вышла 6.3.2: подписки на авторов, теги и каноны, ИИ-голоса и плеер чтения вслух",
    "ko": "6.3.2 공개: 작가·태그·캐논 팔로우 알림, 일본어 AI 음성 및 읽어 주기 플레이어",
    "es": "6.3.2 disponible: sigue autores, etiquetas y cánones, voces IA y reproductor de lectura",
    "pl": "6.3.2 już jest: obserwowanie autorów, tagów i kanonów, głosy AI i odtwarzacz czytania",
    "cs": "Vyšla verze 6.3.2: sledování autorů, štítků a kánonů, hlasy AI a přehrávač předčítání",
    "de": "6.3.2 ist da: Autoren, Tags & Kanons folgen, KI-Stimmen & neuer Vorlese-Player",
    "it": "6.3.2 disponibile: segui autori, tag e canoni, voci IA e nuovo lettore audio",
    "pt-BR": "6.3.2 no ar: siga autores, tags e cânones, vozes IA e novo player de leitura",
    "th": "6.3.2 พร้อมใช้งานแล้ว: ติดตามผู้เขียน แท็ก และแคนนอน พร้อมเสียง AI และเครื่องเล่นอ่านออกเสียง",
    "vi": "6.3.2 đã ra mắt: theo dõi tác giả, thẻ & canon, giọng AI và trình phát đọc to mới",
    "zh-Hans": "6.3.2 已发布：支持关注作者、标签和正典，新增日语 AI 语音与朗读播放器",
    "zh-Hant": "6.3.2 已發佈：支援追蹤作者、標籤與正典，新增日文 AI 語音與朗讀播放器",
    "tr": "6.3.2 yayında: yazar, etiket ve kanon takibi, yapay zekâ sesleri ve sesli okuma oynatıcısı",
    "id": "6.3.2 dirilis: ikuti penulis, tag & kanon, suara AI Jepang, dan pemutar bacaan baru",
}


def build_release_notice(lang: str) -> str:
    href = "features.html" if lang == "en" else f"features-{lang.lower()}.html"
    text = RELEASE_NOTICE_632.get(lang, RELEASE_NOTICE_632["en"])
    return (
        f'      <a class="release-notice-bar" href="{href}">'
        '<span class="release-notice-tag">NEW</span>'
        f'<span class="release-notice-text">{escape(text)}</span>'
        '<span class="release-notice-arrow" aria-hidden="true">→</span>'
        "</a>"
    )


def build_links_app_showcase(lang: str, *, placement: str) -> str:
    cls = f"links-app-showcase links-app-showcase-{placement}"
    if lang == "ja":
        return f"""      <section class="{cls}" aria-label="SCP Docs iOSアプリ紹介">
        <div class="links-app-shots">
          <img src="assets/images/home-ja.png" alt="SCP Docs ホーム画面（日本語）" width="600" height="1304" loading="lazy" />
          <img src="assets/images/reader-ja.png" alt="SCP Docs リーダー画面（日本語）" width="600" height="1304" loading="lazy" />
        </div>
        <h3 class="links-app-title">解説で概要をつかんだら、本文は <span class="nowrap">SCP Docs</span> で。</h3>
        <p class="links-app-desc">全支部の記事を読みやすく整えて表示／明快なタグで探せる</p>
        <a class="links-app-btn" href="{APP_STORE_URL}" target="_blank" rel="noopener noreferrer">App Store で見る ↗</a>
      </section>"""
    if lang == "en":
        return f"""      <section class="{cls}" aria-label="SCP Docs iOS app preview">
        <div class="links-app-shots">
          <img src="assets/images/home-en.png" alt="SCP Docs Home screen" width="600" height="1304" loading="lazy" />
          <img src="assets/images/reader-en.png" alt="SCP Docs Reader screen" width="600" height="1304" loading="lazy" />
        </div>
        <h3 class="links-app-title">Got the breakdown? Read the full file in SCP Docs.</h3>
        <p class="links-app-desc">Clean reading across official SCP sites worldwide, with clear tags and search.</p>
        <a class="links-app-btn" href="{APP_STORE_URL}" target="_blank" rel="noopener noreferrer">View on App Store ↗</a>
      </section>"""
    from tools_locale_copy import LINKS_COPY

    c = LINKS_COPY[lang]
    f = escape
    slug = lang.lower()
    reader_slug = slug if slug in {"en", "ja", "fr", "ru", "ko", "es", "pl"} else "en"
    return f"""      <section class="{cls}" aria-label="SCP Docs iOS app">
        <div class="links-app-shots">
          <img src="assets/images/home-{slug}.png" alt="SCP Docs Home" width="600" height="1304" loading="lazy" />
          <img src="assets/images/reader-{reader_slug}.png" alt="SCP Docs Reader" width="600" height="1304" loading="lazy" />
        </div>
        <h3 class="links-app-title">{f(c['app_t'])}</h3>
        <p class="links-app-desc">{f(c['app_d'])}</p>
        <a class="links-app-btn" href="{APP_STORE_URL}" target="_blank" rel="noopener noreferrer">{f(c['app_btn'])}</a>
      </section>"""


def build_links_body(lang: str, *, mid_ad: str, bottom_ad: str) -> str:
    f = escape
    release_notice = build_release_notice(lang)
    inline_app_card = build_links_app_showcase(lang, placement="inline")
    if lang == "ja":
        return f"""
    <main class="main-pad links-page">
{release_notice}
      <section class="hero search-catalog-hero" aria-labelledby="links-title">
        <p class="section-label">SCP Portal / Directory</p>
        <h1 id="links-title" class="hero-title">SCP<span class="accent">解説・リンク集。</span></h1>
        <p class="hero-lede">公式Wiki・入門ガイドから、評判の高い外部解説サイト・定番動画まで1ページにまとめました。</p>
        <form id="explainer-lookup-form" class="explainer-lookup" data-lookup-locale="ja" role="search">
          <label for="explainer-lookup-query">SCP番号から解説ページ・解説動画へダイレクトに移動（確認済み2,300件超）</label>
          <div class="hero-catalog-search-row">
            <input id="explainer-lookup-query" type="search" value="SCP-173" placeholder="例：173、SCP-040-JP、SCP-3001" autocomplete="off" />
            <button type="submit">解説ページを確認</button>
          </div>
          <div class="lookup-presets" aria-label="定番SCPの例">
            <button type="button" data-lookup-preset="SCP-173">SCP-173</button>
            <button type="button" data-lookup-preset="SCP-040-JP">SCP-040-JP</button>
            <button type="button" data-lookup-preset="SCP-3001">SCP-3001</button>
            <button type="button" data-lookup-preset="SCP-5000">SCP-5000</button>
            <button type="button" data-lookup-preset="SCP-096">SCP-096</button>
            <button type="button" data-lookup-preset="SCP-2000">SCP-2000</button>
          </div>
          <div id="explainer-lookup-results" class="lookup-results" aria-live="polite"></div>
        </form>
      </section>

{inline_app_card}

{_popular_scp_pages_section("ja")}
{guide_promo_strip("ja")}

      <section class="links-section" aria-labelledby="links-explainers-ja">
        <p class="section-label">Japanese Explainers &amp; Video Channels</p>
        <h2 id="links-explainers-ja" class="section-title-lg">わかりやすい日本語のSCP解説サイト・定番動画</h2>
        <p class="lede">「本文が難解で意味がつかめない」「背景設定や元ネタを知りたい」というときに頼りになる、評判の高い解説サイトと定番YouTubeチャンネルです。</p>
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
          <a class="link-card link-card-featured" href="https://www.youtube.com/@404studio_scp" target="_blank" rel="noopener noreferrer">
            <span class="link-card-tag">YouTube · 定番ゆっくり解説</span>
            <h3>404studio_ゆっくりSCP解説（よんすた） ↗</h3>
            <p>長編・難解SCPや日本支部作品を丁寧な構成と聞きやすいテンポで噛み砕く、日本語圏の定番SCP解説チャンネルです。</p>
          </a>
          <a class="link-card" href="https://www.youtube.com/@SallySCP" target="_blank" rel="noopener noreferrer">
            <span class="link-card-tag">YouTube · 朗読・解説</span>
            <h3>サリーの部屋（SCP解説） ↗</h3>
            <p>SCP-JPの話題作や隠れた名作を落ち着いて追える人気解説チャンネル。対応記事は各SCPカードからも直接開けます。</p>
          </a>
        </div>
      </section>

      {mid_ad}

      <section class="links-section" aria-labelledby="links-site-ja">
        <p class="section-label">SCP Docs Tools</p>
        <h2 id="links-site-ja" class="section-title-lg">SCP Docs のツール＆毎日更新</h2>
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
            <span class="link-card-tag">好み・中身から</span>
            <h3>好みからSCPを選ぶ →</h3>
            <p>好きな作品や怖さ・読後感・雰囲気・テーマから、好みに近い5本を提案します。</p>
          </a>
          <a class="link-card" href="feed-ja.xml">
            <span class="link-card-tag">RSS 2.0</span>
            <h3>新着・日替わりピックアップ RSSフィード →</h3>
            <p>RSSリーダーやDiscord Botで毎日の新着SCPを受け取れます。</p>
          </a>
        </div>
      </section>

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
        <p class="section-label">Global &amp; Overseas Explainers</p>
        <h2 id="links-overseas-ja" class="section-title-lg">海外の定番解説・考察リソース</h2>
        <p class="lede">英語圏・韓国語圏・中国語圏でも、難解SCPの考察や百科事典解説が盛んです。未翻訳記事の背景や海外の受け止め方を知りたいときに役立ちます。</p>
        <div class="links-grid">
          <a class="link-card" href="https://www.reddit.com/r/SCPDeclassified/" target="_blank" rel="noopener noreferrer">
            <span class="link-card-tag">英語 · Reddit構造考察</span>
            <h3>r/SCPDeclassified ↗</h3>
            <p>英語圏で最も評価の高いテキスト解説コミュニティ。長編・難解SCPの伏線や隠された構造を丁寧に解体してくれます。</p>
          </a>
          <a class="link-card" href="https://www.youtube.com/@TheExploringSeries" target="_blank" rel="noopener noreferrer">
            <span class="link-card-tag">英語 · YouTube解説</span>
            <h3>The Exploring Series ↗</h3>
            <p>複雑なカノン・GoI・SCP-001提言などを物語としてわかりやすく解説する英語圏屈指の人気チャンネル。</p>
          </a>
          <a class="link-card" href="https://www.youtube.com/@TheVolgun" target="_blank" rel="noopener noreferrer">
            <span class="link-card-tag">英語 · YouTube朗読</span>
            <h3>The Volgun ↗</h3>
            <p>財団の音声記録のような演出で報告書を朗読する、海外ファンの定番チャンネルです。</p>
          </a>
          <a class="link-card" href="https://tvtropes.org/pmwiki/pmwiki.php/Wiki/SCPFoundation" target="_blank" rel="noopener noreferrer">
            <span class="link-card-tag">英語 · TV Tropes</span>
            <h3>TV Tropes — SCP Foundation ↗</h3>
            <p>英語圏のサブカル辞典。SCPのお約束・世界観・主要オブジェクトやGoIの関係性を整理して読めます。</p>
          </a>
          <a class="link-card" href="https://namu.wiki/w/SCP%20%EC%9E%AC%EB%8B%A8" target="_blank" rel="noopener noreferrer">
            <span class="link-card-tag">韓国語 · 나무위키</span>
            <h3>ナムウィキ（Namuwiki）— SCP財団 ↗</h3>
            <p>韓国語圏最大のサブカル百科事典。本家・KO支部・JP支部の主要SCPまで550件以上の詳細な個別解説が揃います。</p>
          </a>
          <a class="link-card" href="https://zh.moegirl.org.cn/SCP%E5%9F%BA%E9%87%91%E4%BC%9A" target="_blank" rel="noopener noreferrer">
            <span class="link-card-tag">中国語 · 萌娘百科</span>
            <h3>萌娘百科（Moegirlpedia）— SCP基金会 ↗</h3>
            <p>中国語圏で定番のサブカル百科事典。主要SCPや世界観設定、中国語圏でのミーム・関連知識を整理しています。</p>
          </a>
          <a class="link-card" href="https://www.youtube.com/@SCPprotocols" target="_blank" rel="noopener noreferrer">
            <span class="link-card-tag">ロシア語 · YouTube解説</span>
            <h3>Протоколы SCP（ロシア語ロア解説） ↗</h3>
            <p>ロシア語圏の本格SCPロア・RU支部解説チャンネル。ロシア語サブカル辞典 <span style="text-decoration:underline;">Неолурк</span> と合わせて定番です。</p>
          </a>
          <a class="link-card" href="https://neolurk.org/wiki/SCP_Foundation" target="_blank" rel="noopener noreferrer">
            <span class="link-card-tag">ロシア語 · 百科事典</span>
            <h3>Неолурк（ネオルーク）— SCP Foundation ↗</h3>
            <p>旧Lurkmore系のロシア語サブカル百科事典。定番SCPや用語、歴史をロシア語圏の目線で噛み砕いて解説しています。</p>
          </a>
          <a class="link-card" href="https://www.youtube.com/@SCPFoundationDE" target="_blank" rel="noopener noreferrer">
            <span class="link-card-tag">ドイツ語 · 支部公式YouTube</span>
            <h3>SCP Foundation DE ↗</h3>
            <p>ドイツ語支部の公式系YouTubeチャンネル。本家・DE支部作品の丁寧な朗読・音声アーカイブを220本以上公開。</p>
          </a>
          <a class="link-card" href="https://www.youtube.com/@ArchivioDDF" target="_blank" rel="noopener noreferrer">
            <span class="link-card-tag">イタリア語 · YouTube解説</span>
            <h3>L'Archivio SCP del Dr. D. Ferdinand ↗</h3>
            <p>イタリアSCP界の老舗定番チャンネル。博士役で入門ガイドからSafe/Euclid/Keterまで丁寧に解説しています。</p>
          </a>
          <a class="link-card" href="https://www.youtube.com/@ArchivesFondationSCP" target="_blank" rel="noopener noreferrer">
            <span class="link-card-tag">フランス語 · YouTube朗読</span>
            <h3>Archives Fondation SCP ↗</h3>
            <p>フランス語圏の代表的なSCP報告書・Tale音声アーカイブチャンネル。</p>
          </a>
          <a class="link-card" href="https://www.youtube.com/@piofli" target="_blank" rel="noopener noreferrer">
            <span class="link-card-tag">ポーランド語 · YouTube解説</span>
            <h3>piofli（Ojciec Pio） ↗</h3>
            <p>ポーランド語圏で定番のSCP解説・朗読クリエイター。チェコ（@SCPARCHIVY）・トルコ（@SCPTürkiye）・ベトナム（@SCPFoundationVietnam）も各言語ページで直接リンク対応済みです。</p>
          </a>
        </div>
      </section>

      <section class="links-submit-box" aria-labelledby="links-submit-ja">
        <p class="section-label">Community Curation</p>
        <h2 id="links-submit-ja" class="links-submit-title">note・個人ブログのおすすめ解説記事を募集中</h2>
        <p>「このSCPの考察記事（note・個人ブログ・解説動画など）がとてもわかりやすかった！」というリンクがあればぜひ教えてください。内容を確認のうえ、該当SCPの直接解説リンクとして順次追加します。</p>
        <div class="links-submit-actions">
          <a class="links-submit-btn links-submit-btn-primary" href="https://x.com/SCPdocs" target="_blank" rel="noopener noreferrer">X (@SCPdocs) で推薦する ↗</a>
          <a class="links-submit-btn" href="mailto:scpdocs_admin@proton.me?subject=SCP%E8%A7%A3%E8%AA%AC%E3%83%AA%E3%83%B3%E3%82%AF%E6%8E%A8%E8%96%A6">メールで推薦する</a>
        </div>
      </section>

      <p class="scope-note">※ 各外部解説サイトは第三者が運営する独立したウェブサイトです。記事本文・著者表示・CC BY-SA 3.0ライセンスの正本は各SCP公式Wikiをご参照ください。</p>

      {bottom_ad}
    </main>"""

    if lang == "en":
        return f"""
    <main class="main-pad links-page">
{release_notice}
      <section class="hero search-catalog-hero" aria-labelledby="links-title">
        <p class="section-label">SCP Portal / Directory</p>
        <h1 id="links-title" class="hero-title">SCP <span class="accent">Links &amp; Explainers.</span></h1>
        <p class="hero-lede">Official SCP Wiki archives, newcomer guides, and trusted community explainers in one directory.</p>
        <form id="explainer-lookup-form" class="explainer-lookup" data-lookup-locale="en" role="search">
          <label for="explainer-lookup-query">Jump directly to verified SCPDeclassified &amp; YouTube breakdowns (2,300+ SCPs indexed)</label>
          <div class="hero-catalog-search-row">
            <input id="explainer-lookup-query" type="search" value="SCP-3001" placeholder="e.g. 3001, SCP-5000, SCP-093" autocomplete="off" />
            <button type="submit">Check direct links</button>
          </div>
          <div class="lookup-presets" aria-label="Verified SCP explainer examples">
            <button type="button" data-lookup-preset="SCP-5000">SCP-5000</button>
            <button type="button" data-lookup-preset="SCP-3001">SCP-3001</button>
            <button type="button" data-lookup-preset="SCP-1730">SCP-1730</button>
            <button type="button" data-lookup-preset="SCP-2317">SCP-2317</button>
            <button type="button" data-lookup-preset="SCP-3999">SCP-3999</button>
            <button type="button" data-lookup-preset="SCP-093">SCP-093</button>
          </div>
          <div id="explainer-lookup-results" class="lookup-results" aria-live="polite"></div>
        </form>
      </section>

{inline_app_card}

{_popular_scp_pages_section("en")}
{guide_promo_strip("en")}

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
          <a class="link-card" href="https://tvtropes.org/pmwiki/pmwiki.php/Wiki/SCPFoundation" target="_blank" rel="noopener noreferrer">
            <span class="link-card-tag">Reference · TV Tropes</span>
            <h3>TV Tropes — SCP Foundation ↗</h3>
            <p>Comprehensive guide to Foundation tropes, recurring canons, GoIs, and standout entries across the wiki.</p>
          </a>
          <a class="link-card" href="https://w.atwiki.jp/aniwotawiki/pages/28674.html" target="_blank" rel="noopener noreferrer">
            <span class="link-card-tag">Japanese · AniWota Wiki</span>
            <h3>AniWota Wiki — SCP Foundation ↗</h3>
            <p>Japan's widely praised SCP encyclopedia with 860+ direct article breakdowns across EN and SCP-JP.</p>
          </a>
          <a class="link-card" href="https://namu.wiki/w/SCP%20%EC%9E%AC%EB%8B%A8" target="_blank" rel="noopener noreferrer">
            <span class="link-card-tag">Korean · Namuwiki</span>
            <h3>Namuwiki — SCP Foundation ↗</h3>
            <p>Korea's major community encyclopedia covering 550+ individual SCP entries across EN, KO, and JP branches.</p>
          </a>
          <a class="link-card" href="https://zh.moegirl.org.cn/SCP%E5%9F%BA%E9%87%91%E4%BC%9A" target="_blank" rel="noopener noreferrer">
            <span class="link-card-tag">Chinese · Moegirlpedia</span>
            <h3>Moegirlpedia — SCP Foundation ↗</h3>
            <p>Chinese-language community encyclopedia indexing classic SCP entries, lore overviews, and branch context.</p>
          </a>
          <a class="link-card" href="https://www.youtube.com/@SCPprotocols" target="_blank" rel="noopener noreferrer">
            <span class="link-card-tag">Russian · Lore &amp; Neolurk</span>
            <h3>Протоколы SCP (Russian Branch) ↗</h3>
            <p>Deep Russian lore breakdowns covering EN &amp; SCP-RU canons (alongside the Russian encyclopedia Neolurk).</p>
          </a>
          <a class="link-card" href="https://www.youtube.com/@SCPFoundationDE" target="_blank" rel="noopener noreferrer">
            <span class="link-card-tag">German · Official Branch</span>
            <h3>SCP Foundation DE ↗</h3>
            <p>Official German branch YouTube archive with 220+ voice adaptations across EN, DE, and international SCPs.</p>
          </a>
          <a class="link-card" href="https://www.youtube.com/@ArchivioDDF" target="_blank" rel="noopener noreferrer">
            <span class="link-card-tag">Italian · Lore Archive</span>
            <h3>L'Archivio SCP del Dr. D. Ferdinand ↗</h3>
            <p>Italy's flagship in-character SCP explainer archive covering Safe, Euclid, Keter, and SCP-IT files.</p>
          </a>
          <a class="link-card" href="https://www.youtube.com/@ArchivesFondationSCP" target="_blank" rel="noopener noreferrer">
            <span class="link-card-tag">French · Audio Archive</span>
            <h3>Archives Fondation SCP ↗</h3>
            <p>Leading French audio archive for SCP reports and Tales, paired with Polish (piofli), Czech, Turkish &amp; Vietnamese channels on localized pages.</p>
          </a>
        </div>
      </section>

      <section class="links-submit-box" aria-labelledby="links-submit-en">
        <p class="section-label">Community Curation</p>
        <h2 id="links-submit-en" class="links-submit-title">Recommend a great SCP essay, blog post, or explainer</h2>
        <p>Know a thoughtful blog breakdown, deep-dive essay, or clear explainer page for a specific SCP? Send us the link — after review, we add verified direct links straight to that SCP's cards.</p>
        <div class="links-submit-actions">
          <a class="links-submit-btn links-submit-btn-primary" href="https://x.com/SCPdocs" target="_blank" rel="noopener noreferrer">Recommend via X (@SCPdocs) ↗</a>
          <a class="links-submit-btn" href="mailto:scpdocs_admin@proton.me?subject=SCP%20Explainer%20Recommendation">Email a link</a>
        </div>
      </section>

      {mid_ad}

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
            <span class="link-card-tag">Taste Picker</span>
            <h3>Pick SCPs by Taste →</h3>
            <p>Start from SCPs you love or combine scare level, aftertaste, mood, and themes for 5 tailored picks.</p>
          </a>
          <a class="link-card" href="feed.xml">
            <span class="link-card-tag">RSS 2.0</span>
            <h3>Daily SCP RSS Feed →</h3>
            <p>Subscribe in any RSS reader or Discord feed bot for daily SCP picks.</p>
          </a>
        </div>
      </section>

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
        <p class="scope-note">External explainer websites and channels are independently operated third-party resources. Official article text, author credits, and CC BY-SA 3.0 licensing remain authoritative on the official SCP Wikis.</p>
      </section>

      {bottom_ad}
    </main>"""

    from tools_locale_copy import BRANCH_INFO, LINKS_COPY, REGIONAL_EXPLAINERS

    c = LINKS_COPY[lang]
    b = BRANCH_INFO[lang]
    slug = lang.lower()
    regional_cards = []
    for tag, title, href, desc, featured in REGIONAL_EXPLAINERS.get(lang, []):
        card_cls = "link-card link-card-featured" if featured else "link-card"
        regional_cards.append(
            f"""          <a class="{card_cls}" href="{f(href)}" target="_blank" rel="noopener noreferrer">
            <span class="link-card-tag">{f(tag)}</span>
            <h3>{f(title)}</h3>
            <p>{f(desc)}</p>
          </a>"""
        )
    global_cards = [
        ("Reddit · EN", "r/SCPDeclassified ↗", "https://www.reddit.com/r/SCPDeclassified/", "Detailed written breakdowns of layered SCP narratives, hidden clues, and complex canons."),
        ("YouTube · EN", "The Exploring Series ↗", "https://www.youtube.com/@TheExploringSeries", "Long-form narrative explanations of SCPs, Canons, Groups of Interest, and SCP-001 proposals."),
        ("YouTube · EN", "The Volgun ↗", "https://www.youtube.com/@TheVolgun", "Immersive, in-universe readings of classic and modern SCP reports."),
        ("Reference · EN", "TV Tropes — SCP Foundation ↗", "https://tvtropes.org/pmwiki/pmwiki.php/Wiki/SCPFoundation", "Reference overview of recurring Foundation tropes, canons, GoIs, and notable entries."),
    ]
    for tag, title, href, desc in global_cards:
        regional_cards.append(
            f"""          <a class="link-card" href="{f(href)}" target="_blank" rel="noopener noreferrer">
            <span class="link-card-tag">{f(tag)}</span>
            <h3>{f(title)}</h3>
            <p>{f(desc)}</p>
          </a>"""
        )
    cards_html = "\n".join(regional_cards)
    return f"""
    <main class="main-pad links-page">
{release_notice}
      <section class="hero search-catalog-hero" aria-labelledby="links-title">
        <p class="section-label">SCP Portal / Directory</p>
        <h1 id="links-title" class="hero-title">{f(c['h1_a'])}<span class="accent nowrap">{f(c['h1_b'])}</span></h1>
        <p class="hero-lede">{f(c['lede'])}</p>
        <form id="explainer-lookup-form" class="explainer-lookup" data-lookup-locale="{f(slug)}" data-discover-href="discover-{f(slug)}.html" role="search">
          <label for="explainer-lookup-query">{f(c['lookup_lbl'])}</label>
          <div class="hero-catalog-search-row">
            <input id="explainer-lookup-query" type="search" value="SCP-173" placeholder="{f(c['lookup_ph'])}" autocomplete="off" />
            <button type="submit">{f(c['lookup_btn'])}</button>
          </div>
          <div class="lookup-presets" aria-label="SCP">
            <button type="button" data-lookup-preset="SCP-173">SCP-173</button>
            <button type="button" data-lookup-preset="SCP-3001">SCP-3001</button>
            <button type="button" data-lookup-preset="SCP-5000">SCP-5000</button>
            <button type="button" data-lookup-preset="SCP-096">SCP-096</button>
            <button type="button" data-lookup-preset="SCP-1730">SCP-1730</button>
            <button type="button" data-lookup-preset="SCP-093">SCP-093</button>
          </div>
          <div id="explainer-lookup-results" class="lookup-results" aria-live="polite"></div>
        </form>
      </section>

{inline_app_card}

{_popular_scp_pages_section(lang)}

      <section class="links-section" aria-labelledby="links-explainers-{f(slug)}">
        <p class="section-label">Community Explainers</p>
        <h2 id="links-explainers-{f(slug)}" class="section-title-lg">{f(c['sec_exp'])}</h2>
        <p class="lede">{f(c['sec_exp_lede'])}</p>
        <div class="links-grid">
{cards_html}
        </div>
      </section>

      <section class="links-submit-box" aria-labelledby="links-submit-{f(slug)}">
        <p class="section-label">Community Curation</p>
        <h2 id="links-submit-{f(slug)}" class="links-submit-title">{f(c['sub_h'])}</h2>
        <p>{f(c['sub_p'])}</p>
        <div class="links-submit-actions">
          <a class="links-submit-btn links-submit-btn-primary" href="https://x.com/SCPdocs" target="_blank" rel="noopener noreferrer">{f(c['sub_x'])}</a>
          <a class="links-submit-btn" href="mailto:scpdocs_admin@proton.me?subject=SCP%20Explainer%20Recommendation">{f(c['sub_mail'])}</a>
        </div>
      </section>

      {mid_ad}

      <section class="links-section" aria-labelledby="links-site-{f(slug)}">
        <p class="section-label">SCP Docs Tools</p>
        <h2 id="links-site-{f(slug)}" class="section-title-lg">{f(c['sec_tools'])}</h2>
        <div class="links-grid">
          <a class="link-card" href="index-{f(slug)}.html#fresh-feed-title">
            <span class="link-card-tag">Daily Feed</span>
            <h3>{f(c['t_feed'])}</h3>
          </a>
          <a class="link-card" href="discover-{f(slug)}.html">
            <span class="link-card-tag">{f(b['count'])}</span>
            <h3>{f(c['t_search'])}</h3>
          </a>
          <a class="link-card" href="reading-{f(slug)}.html">
            <span class="link-card-tag">Curated</span>
            <h3>{f(c['t_read'])}</h3>
          </a>
          <a class="link-card" href="recommend-{f(slug)}.html">
            <span class="link-card-tag">Taste Picker</span>
            <h3>{f(c['t_quiz'])}</h3>
          </a>
        </div>
      </section>

      <section class="links-section" aria-labelledby="links-official-{f(slug)}">
        <p class="section-label">Official Archives</p>
        <h2 id="links-official-{f(slug)}" class="section-title-lg">{f(c['sec_off'])}</h2>
        <div class="links-grid">
          <a class="link-card link-card-featured" href="{f(b['wiki_url'])}" target="_blank" rel="noopener noreferrer">
            <span class="link-card-tag">Official · {f(b['code'])}</span>
            <h3>{f(b['wiki_name'])} ↗</h3>
            <p>{f(c['off_local_d'])}</p>
          </a>
          <a class="link-card" href="https://scp-wiki.wikidot.com/" target="_blank" rel="noopener noreferrer">
            <span class="link-card-tag">Official · EN</span>
            <h3>SCP Wiki (English) ↗</h3>
            <p>{f(c['off_en_d'])}</p>
          </a>
          <a class="link-card" href="https://scp-int.wikidot.com/" target="_blank" rel="noopener noreferrer">
            <span class="link-card-tag">Official · International</span>
            <h3>SCP-INT ↗</h3>
            <p>{f(c['off_int_d'])}</p>
          </a>
          <a class="link-card" href="https://scp-wiki.wikidot.com/guide-for-newcomers" target="_blank" rel="noopener noreferrer">
            <span class="link-card-tag">Official Guide</span>
            <h3>Guide for Newcomers ↗</h3>
            <p>Official orientation covering how the SCP universe works, reading tips, and community basics.</p>
          </a>
        </div>
        <p class="scope-note">{f(c['note'])}</p>
      </section>

      {bottom_ad}
    </main>"""
