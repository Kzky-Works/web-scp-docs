#!/usr/bin/env python3
"""Build assets/recommendations-ja.json with 24 curated themes, 4 categories,
and spoiler-free editorial notes for every featured article.

All article IDs are validated against assets/discovery-ja.json so no broken
or excluded entries can enter the published JSON.
"""
from __future__ import annotations

import json
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DISCOVERY_JA = ROOT / "assets" / "discovery-ja.json"
TARGET = ROOT / "assets" / "recommendations-ja.json"

REFERENCES = [
    {"label": "「SCP財団」の歩き方 改", "url": "https://scp-jp.wikidot.com/arukikata-kai"},
    {"label": "非公式SCP初心者向けリスト", "url": "https://scp-jp.wikidot.com/unofficial-scp-starter-picks"},
    {"label": "ユーザー選定リスト", "url": "https://scp-jp.wikidot.com/user-curated-lists"},
    {"label": "評価の高い記事", "url": "https://scp-jp.wikidot.com/top-rated-pages"},
    {"label": "カノン-JP ハブ", "url": "https://scp-jp.wikidot.com/canon-hub-jp"},
    {"label": "要注意団体-JP", "url": "https://scp-jp.wikidot.com/groups-of-interest-jp"},
    {"label": "おすすめの SCP-JP まとめ", "url": "https://kainokikaede.hatenablog.com/entry/2015/03/18/220319"},
    {"label": "心が切なくなる…涙を誘うおすすめの泣ける感動系SCP3選", "url": "https://moemee.jp/post/14437/"},
]

CATEGORIES = [
    {"id": "all", "label": "すべて"},
    {"id": "entry", "label": "入門・定番"},
    {"id": "mood", "label": "気分・読み味"},
    {"id": "world", "label": "世界観・団体"},
    {"id": "motif", "label": "切り口・モチーフ"},
]

FOOD_NOTES = {
    "scp-109": {
        "reason": "まずは身近な水筒から。水の扱いと試験記録に注目して読める一本。",
        "author": "Proxtown",
        "originalUrl": "https://scp-wiki.wikidot.com/scp-109",
        "license": "CC BY-SA 3.0",
        "licenseUrl": "https://creativecommons.org/licenses/by-sa/3.0/",
    },
    "scp-124": {
        "reason": "食材を育てる土の報告書。投入物と結果を並べた実験記録を読み比べたい。",
        "author": "Unknown Author",
        "originalUrl": "https://scp-wiki.wikidot.com/scp-124",
        "license": "CC BY-SA 3.0",
        "licenseUrl": "https://creativecommons.org/licenses/by-sa/3.0/",
    },
    "scp-261": {
        "reason": "自販機の購入ログを楽しむ入口。商品と調査手順の取り合わせに注目。",
        "author": "Dr Gears",
        "originalUrl": "https://scp-wiki.wikidot.com/scp-261",
        "license": "CC BY-SA 3.0",
        "licenseUrl": "https://creativecommons.org/licenses/by-sa/3.0/",
    },
    "scp-294": {
        "reason": "注文を書く自販機。入力と実験記録を追って読むのに向いた一本。",
        "author": "Arcibi",
        "originalUrl": "https://scp-wiki.wikidot.com/scp-294",
        "license": "CC BY-SA 3.0",
        "licenseUrl": "https://creativecommons.org/licenses/by-sa/3.0/",
    },
    "scp-330": {
        "reason": "菓子のボウルに添えられた短い注意書き。収容文書のルールを味わう一本。",
        "author": "Dr Kondraki",
        "originalUrl": "https://scp-wiki.wikidot.com/scp-330",
        "license": "CC BY-SA 3.0",
        "licenseUrl": "https://creativecommons.org/licenses/by-sa/3.0/",
    },
    "scp-458": {
        "reason": "ピザボックスを扱う報告書。身近な好みを調査する語り口を楽しみたい。",
        "author": "Palhinuk",
        "originalUrl": "https://scp-wiki.wikidot.com/scp-458",
        "license": "CC BY-SA 3.0",
        "licenseUrl": "https://creativecommons.org/licenses/by-sa/3.0/",
    },
    "scp-504": {
        "reason": "トマトと発話を扱う実験記録。会話の調子と記録形式を読み比べたい。",
        "author": "BlastYoBoots",
        "originalUrl": "https://scp-wiki.wikidot.com/scp-504",
        "license": "CC BY-SA 3.0",
        "licenseUrl": "https://creativecommons.org/licenses/by-sa/3.0/",
    },
    "scp-807": {
        "reason": "食器を入口に食の変化を記録する一本。食品ごとの記述に注目。",
        "author": "DrClef",
        "originalUrl": "https://scp-wiki.wikidot.com/scp-807",
        "license": "CC BY-SA 3.0",
        "licenseUrl": "https://creativecommons.org/licenses/by-sa/3.0/",
    },
    "scp-871": {
        "reason": "ケーキを管理する収容手順から読む一本。日常的な食品と管理の対比に注目。",
        "author": "Seibai",
        "originalUrl": "https://scp-wiki.wikidot.com/scp-871",
        "license": "CC BY-SA 3.0",
        "licenseUrl": "https://creativecommons.org/licenses/by-sa/3.0/",
    },
    "scp-1689": {
        "reason": "食材の袋から広がる調査の入口。探査記録へのリンクも続けて読める。",
        "author": "llama66613",
        "originalUrl": "https://scp-wiki.wikidot.com/scp-1689",
        "license": "CC BY-SA 3.0",
        "licenseUrl": "https://creativecommons.org/licenses/by-sa/3.0/",
    },
}

THEMES = [
    # --- entry (6) ---
    {
        "id": "first-steps",
        "category": "entry",
        "label": "最初の一歩",
        "title": "初めて読むなら、ここから",
        "description": "仕組みがつかみやすく、SCP報告書の面白さを素直に味わえる入口です。翻訳記事とSCP-JPを織り交ぜました。",
        "articleIds": [
            "scp-173", "scp-076", "scp-682", "scp-914", "scp-6287",
            "scp-006-jp", "scp-100-jp", "scp-120-jp", "scp-2048-jp", "scp-2188-jp",
            "scp-087", "scp-093", "scp-096", "scp-055", "scp-348",
            "scp-999", "scp-5031", "scp-3008",
        ],
    },
    {
        "id": "with-explainers",
        "category": "entry",
        "label": "解説付きの名作",
        "title": "読んだあと解説でも深掘りできる定番",
        "description": "日本語の解説記事や考察動画が充実している代表作を集めました。初見で味わったあとに、伏線や背景まで楽しめます。",
        "articleIds": [
            "scp-280-jp", "scp-2000-jp", "scp-040-jp", "scp-404-jp", "scp-444-jp",
            "scp-173", "scp-544-jp", "scp-062-jp", "scp-2521", "scp-161-jp",
            "scp-1045-jp", "scp-910-jp", "scp-240-jp", "scp-8900-ex",
        ],
    },
    {
        "id": "short-reads",
        "category": "entry",
        "label": "短く読める",
        "title": "短いのに、忘れにくい",
        "description": "数分で読めるものを中心に、ひとつの仕掛けや鮮やかな着地を楽しめる記事を並べました。",
        "articleIds": [
            "scp-280-jp", "scp-2000-jp", "scp-040-jp", "scp-173", "scp-161-jp",
            "scp-240-jp", "scp-1210-jp-j", "scp-8900-ex", "scp-243-jp", "scp-100-jp",
            "scp-087", "scp-4999", "scp-2521", "scp-404-jp", "scp-444-jp",
            "scp-2144-jp", "scp-3936", "scp-522-jp",
        ],
    },
    {
        "id": "not-scary",
        "category": "entry",
        "label": "怖くない・癒やし",
        "title": "寝る前にも安心して読める、やさしい異常",
        "description": "ホラーや過激な描写が苦手な方でも楽しめる、温かさや愛らしさ、ちょっとした不思議さを味わう選集です。",
        "articleIds": [
            "scp-999", "scp-529", "scp-131", "scp-2295", "scp-348",
            "scp-111", "scp-5031", "scp-243-jp", "scp-2048-jp", "scp-1084-jp",
            "scp-120-jp", "scp-1186-jp", "scp-3375", "scp-1706-jp",
        ],
    },
    {
        "id": "jp-picks",
        "category": "entry",
        "label": "SCP-JP選集",
        "title": "日本支部から選ぶ",
        "description": "日本の題材や語り口を活かした作品から、個人の推薦リストでも挙げられてきた記事を選びました。",
        "articleIds": [
            "scp-085-jp", "scp-240-jp", "scp-502-jp", "scp-251-jp", "scp-496-jp",
            "scp-132-jp", "scp-587-jp", "scp-079-jp", "scp-171-jp", "scp-219-jp",
            "scp-565-jp", "scp-147-jp", "scp-040-jp", "scp-544-jp", "scp-062-jp",
            "scp-161-jp", "scp-1045-jp", "scp-910-jp",
        ],
    },
    {
        "id": "intl-gems",
        "category": "entry",
        "label": "海外支部の名作翻訳",
        "title": "英語・日本以外の支部から読む傑作",
        "description": "中国・韓国・フランス・ロシア・スペイン・ドイツ・ポルトガル語圏など、世界各国の支部で生まれた人気作の日本語訳です。",
        "articleIds": [
            "scp-cn-1109", "scp-779-ko", "scp-es-138", "scp-cn-2000", "scp-cn-1210",
            "scp-444-ko", "scp-101-fr", "scp-210-fr", "scp-1711-ru", "scp-505-ko",
            "scp-188-ko", "scp-280-fr", "scp-027-pt", "scp-190-de", "scp-023-de",
        ],
    },

    # --- mood (6) ---
    {
        "id": "horror",
        "category": "mood",
        "label": "ホラー",
        "title": "じわじわ怖い、しっかり怖い",
        "description": "閉じた場所、映像記録、民俗、知覚への干渉。怖さの作り方が異なる記事を集めました。",
        "articleIds": [
            "scp-1562", "scp-3633", "scp-6794", "scp-141-jp", "scp-289-jp",
            "scp-300-jp", "scp-536-jp", "scp-1019-jp", "scp-1816-jp", "scp-2316",
            "scp-1981", "scp-2718", "scp-3005", "scp-3998", "scp-3063",
            "scp-1733", "scp-2852", "scp-1875",
        ],
    },
    {
        "id": "emotional",
        "category": "mood",
        "label": "心に残る",
        "title": "読後に余韻が残る記事",
        "description": "家族、別れ、孤独、誰かを思うこと。怖さとは別の方向から心に残る作品です。",
        "articleIds": [
            "scp-348", "scp-1281", "scp-2265", "scp-2295", "scp-4999",
            "scp-194-jp", "scp-243-jp", "scp-548-jp", "scp-1340-jp", "scp-2040-jp",
            "scp-544-jp", "scp-147-jp", "scp-1762", "scp-3001", "scp-5031",
            "scp-6001", "scp-1084-jp", "scp-2624",
        ],
    },
    {
        "id": "funny-warm",
        "category": "mood",
        "label": "笑える・楽しい",
        "title": "肩の力を抜いて読めるSCP",
        "description": "困ったロボット、ゴリラ戦、ドーナツ税。発想の楽しさや会話の可笑しさが光る記事です。",
        "articleIds": [
            "scp-1370", "scp-3092", "scp-4759", "scp-374-jp", "scp-1475-jp",
            "scp-1570-jp", "scp-999", "scp-1171", "scp-3338", "scp-3375",
            "scp-3892", "scp-5031", "scp-426", "scp-522-jp", "scp-1134-jp",
            "scp-1210-jp-j", "scp-666-jp-j", "scp-1841-ex",
        ],
    },
    {
        "id": "long-reads",
        "category": "mood",
        "label": "読み応え",
        "title": "時間をとって読みたい長編",
        "description": "探索記録、長い補遺、大きな物語。休日や夜に腰を据えて読みたい記事を選びました。",
        "articleIds": [
            "scp-093", "scp-1730", "scp-5000", "scp-3001", "scp-4000-jp",
            "scp-3000-jp", "scp-3000", "scp-3999", "scp-2935", "scp-7000",
            "scp-2911-jp", "scp-2001-jp", "scp-2222-jp", "scp-1777-jp",
            "ykamikura-s-proposal", "unnamed-file", "scp-2041-jp", "quintessence",
        ],
    },
    {
        "id": "urban-legend",
        "category": "mood",
        "label": "怪談・都市伝説",
        "title": "身近な噂や民俗の匂いがする不気味さ",
        "description": "日本の民間伝承、土地の記憶、語られるほど広がる怪異。怪談として読みごたえのある報告書を揃えました。",
        "articleIds": [
            "scp-3000-jp", "scp-1111-jp", "scp-606-jp", "scp-3355-jp", "scp-1995-jp",
            "scp-804-jp", "scp-1343-jp", "scp-513-jp", "scp-686-jp", "scp-777-jp",
            "scp-1602-jp", "scp-471-jp", "scp-536-jp", "scp-1019-jp",
        ],
    },
    {
        "id": "explained-twist",
        "category": "mood",
        "label": "解明済み（SCP-EX）",
        "title": "「異常ではなかった」が胸に刺さる名作",
        "description": "のちに異常ではないと分類されたSCP-EX。科学の進歩、思い込み、あるいは皮肉な真実が鮮やかな読後感を生みます。",
        "articleIds": [
            "scp-8900-ex", "scp-014-jp-ex", "scp-500-jp-ex", "scp-3000-jp-ex",
            "scp-233-jp-ex", "scp-3001-jp-ex", "scp-1000-jp-ex", "scp-2996-jp-ex",
            "scp-711-ex", "scp-3554-jp-ex", "scp-4734-ex", "scp-1841-ex",
        ],
    },

    # --- world (6) ---
    {
        "id": "scp-001",
        "category": "world",
        "label": "SCP-001 提言",
        "title": "財団の起源と秘密に迫る最重要ファイル",
        "description": "複数存在する「001番」の提言から、日本支部の代表作と定番の翻訳提言をバランスよく選びました。",
        "articleIds": [
            "meshiochislash-s-proposal", "solvex-s-proposal", "chuukunn-s-proposal",
            "ykamikura-s-proposal", "k-cal-s-proposal", "okaka-onigiri-s-proposal-ii",
            "kyougoku-s-proposal", "amamiel-sanks-s-proposal", "ikkeby-v-s-proposal",
            "kwana-s-proposal", "fattyacid-s-proposal", "scp-001-ex",
            "djkaktus-s-proposal-iii", "tuftos-proposal",
        ],
    },
    {
        "id": "goi-showcase",
        "category": "world",
        "label": "要注意団体（GoI）",
        "title": "財団以外の組織から見る異常世界",
        "description": "日本生類創研、恋昏崎新聞社、蒐集院、世界オカルト連合、東弊重工など、各団体の思想と書式が光る代表作です。",
        "articleIds": [
            "g-b-0183", "koigarezaki-news-1224", "scp-1006-jp", "scp-1710-jp",
            "scp-1833-jp", "scp-1500-jp", "scp-1111-jp", "scp-544-jp",
            "scp-756-jp", "scp-2217", "the-birth-of-a-miracle",
            "ambrose-the-end-of-the-world", "news4pamwac-fox", "wikipedia-shigastan",
        ],
    },
    {
        "id": "canon-gateways",
        "category": "world",
        "label": "カノン入門",
        "title": "共有世界で広がる長編シリーズの入口",
        "description": "「異常が世界に公開されたら」「死が存在しなくなったら」など、共通設定で多数の作家が描く公式カノンのハブ集です。",
        "articleIds": [
            "broken-masquerade-hub", "1998-hub", "end-of-death-hub",
            "antimemetics-division-hub", "canon-jp-2", "polar-light",
            "taisho150-hub", "undertokyo-hub", "kaiki-meimeiden-hub",
            "on-guard-43-hub", "third-law-hub", "no-return-hub",
            "site-17-hub", "admonition",
        ],
    },
    {
        "id": "class-keter-thaumiel",
        "category": "world",
        "label": "Keter・Thaumiel",
        "title": "収容の限界と、財団が頼る切り札",
        "description": "収容が極めて困難なKeterと、異常をもって異常を抑えるThaumiel。対照的な2つのオブジェクトクラスの名作を並べました。",
        "articleIds": [
            "scp-682", "scp-2521", "scp-100-jp", "scp-910-jp", "scp-1450-jp",
            "scp-2317", "scp-030-jp", "scp-2000", "scp-2000-jp", "scp-3000",
            "scp-3936", "scp-3309", "scp-1153-jp", "scp-2140",
        ],
    },
    {
        "id": "k-class-apocalypse",
        "category": "world",
        "label": "終末・K-クラス",
        "title": "世界が終わる日、終わった後の記録",
        "description": "人類や現実そのものを脅かすK-クラスシナリオ。破滅のスケールと、それに抗う人々の選択を描く記事を集めました。",
        "articleIds": [
            "scp-1374-jp", "scp-3519", "scp-2935", "scp-5000", "scp-2317",
            "scp-1370-jp", "scp-1690-jp", "scp-1917-jp", "scp-1280-jp", "scp-2222-jp",
            "scp-1150-jp", "scp-1000", "scp-3797", "scp-3999-jp",
        ],
    },
    {
        "id": "beyond-reports",
        "category": "world",
        "label": "報告書の外へ",
        "title": "Tale・GoI・Canonから読む",
        "description": "SCP報告書とは違う形式で広がる読み物です。新聞、掲示板、記録、長編の入口を横断します。",
        "articleIds": [
            "log-of-anomalous-items-jp", "unnamed-file", "news4pamwac-fox", "taboo",
            "inspiration-exam", "talk-to-you-jp", "wikipedia-shigastan",
            "ykamikura-s-proposal", "chuukunn-s-proposal", "early-summer-1998",
            "document-recovered-from-the-marianas-trench", "1998-911-hub",
            "sinro-soudan", "ykamikura-6", "scp-front-jp", "necos-kitchen",
            "lecture-of-unusual-lives", "your-turn",
        ],
    },

    # --- motif (6) ---
    {
        "id": "food-and-drink",
        "category": "motif",
        "label": "食べもの・飲みもの",
        "title": "食卓から始まる異常、10の報告書",
        "description": "水筒、土、自販機、菓子、ピザ、野菜、食器。身近な食と飲みものを入口に、収容手順と実験記録の違いを読み比べる選集です。日本語で読める英語原作の翻訳10件を、既存選集と重複しない順に並べました。暴力・身体損傷の描写を含む作品があります。",
        "articleIds": [
            "scp-109", "scp-124", "scp-261", "scp-294", "scp-330",
            "scp-458", "scp-504", "scp-807", "scp-871", "scp-1689",
        ],
        "articleNotes": FOOD_NOTES,
    },
    {
        "id": "mind-bending",
        "category": "motif",
        "label": "認識・情報",
        "title": "記憶と認識を揺さぶる記事",
        "description": "反ミーム、認識災害、情報災害。文書を読む行為そのものが仕掛けになる作品です。",
        "articleIds": [
            "scp-055", "scp-040-jp", "scp-471-jp", "scp-2521", "scp-444-jp",
            "scp-404-jp", "scp-062-jp", "scp-096-jp", "scp-2316", "scp-3519",
            "scp-2718", "scp-3002", "scp-2140", "scp-3936", "scp-1655-jp",
            "scp-567-jp", "scp-083-jp", "solvex-s-proposal",
        ],
    },
    {
        "id": "time-space",
        "category": "motif",
        "label": "時間・宇宙・SF",
        "title": "時間と空間を越えるSCP",
        "description": "宇宙、過去改変、未来、別の世界。SCPの設定で読むSFとして面白い記事を集めました。",
        "articleIds": [
            "scp-1958", "scp-2624", "scp-3200", "scp-4823", "scp-077-jp",
            "scp-508-jp", "scp-646-jp", "scp-798-jp", "scp-1150-jp", "scp-1910-jp",
            "scp-1012", "scp-280-jp", "scp-2000", "scp-3001", "scp-2040-jp",
            "scp-009-jp", "meshiochislash-s-proposal", "scp-1730",
        ],
    },
    {
        "id": "creatures",
        "category": "motif",
        "label": "生きもの・共存",
        "title": "生きものと向き合う",
        "description": "かわいい、頼もしい、少し困る。人と生きものの距離が印象に残る記事を集めました。",
        "articleIds": [
            "scp-999", "scp-5031", "scp-2295", "scp-111", "scp-3466",
            "scp-3375", "scp-3338", "scp-1371-jp", "scp-1084-jp", "scp-1186-jp",
            "scp-120-jp", "scp-083-jp", "scp-070-jp", "scp-280-fr", "scp-131",
            "scp-529", "scp-1762", "scp-1281",
        ],
    },
    {
        "id": "science-medical",
        "category": "motif",
        "label": "科学・医療・人体",
        "title": "医学・生物学・技術が交差する報告書",
        "description": "感染症、万能薬、機械化、遺伝子や計算機。現実の科学用語と異常の境界線が際立つ選集です。",
        "articleIds": [
            "scp-500", "scp-049", "scp-008", "scp-217", "scp-610",
            "scp-1025", "scp-3199", "scp-086-jp", "scp-890-jp", "scp-2299-jp",
            "scp-004-jp", "scp-010-jp", "scp-3001-jp-ex", "scp-500-jp-ex",
        ],
    },
    {
        "id": "format-surprises",
        "category": "motif",
        "label": "形式を楽しむ",
        "title": "ページの仕掛けに驚く",
        "description": "文章だけでは終わらない、表示や構成そのものを活かした記事です。初見の体験を大切に選びました。",
        "articleIds": [
            "scp-2521", "scp-404-jp", "scp-567-jp", "scp-2144-jp", "scp-325-jp-j",
            "scp-tcg-jp-j", "scp-001-jp-j", "scp-496-jp", "scp-132-jp", "scp-161-jp",
            "scp-1045-jp", "scp-426", "scp-2316", "scp-4000", "scp-3999",
            "scp-3002", "wikipedia-shigastan", "taboo",
        ],
    },
]

# Spoiler-free one-line editorial reasons for every curated Japanese article.
ARTICLE_REASONS = {
    # First steps & classics
    "scp-173": "すべての始まりとなった原点。短い収容プロトコルだけで緊張感を生む古典。",
    "scp-076": "財団初期のアクション性を象徴する人型Keter。補遺の部隊記録まで見どころ。",
    "scp-682": "終了試行が語り継がれる不死身の象徴。財団の常識を知る定番の一本。",
    "scp-914": "ダイヤル設定で物質を変換する精密機械。実験ログの面白さが際立つ名作。",
    "scp-6287": "日常の町並みに潜む奇妙なルールを静かに描く、読みやすい現代SCP。",
    "scp-006-jp": "短いやり取りと簡潔な設定でゾクッとさせる、日本支部初期の代表作。",
    "scp-100-jp": "屋根裏に広がる壮大なスケールと、収容の切実さが同居する名編。",
    "scp-120-jp": "ささやかな宝石から広がる温かな視点。読後に穏やかな気持ちになれるJP作。",
    "scp-2048-jp": "何気ないコインの性質が物語を運ぶ、構成の上手い短編。",
    "scp-2188-jp": "職人技のような発想とテンポの良い展開で一気に読める一本。",
    "scp-087": "終わらない階段の探索記録。音と暗闇の描写だけで引き込む名作ホラー。",
    "scp-093": "鏡の向こうの異世界を色別のテスト記録で解き明かす、長編探索の金字塔。",
    "scp-096": "顔を見てはいけないという明快なルールと、事件記録の緊迫感が光る定番。",
    "scp-055": "「丸くない」ことしか覚えていられない反ミームの原点。会話の妙を味わいたい。",
    "scp-348": "温かいスープと器の底のメッセージ。家族の記憶に寄り添う名作。",
    "scp-999": "触れた者を笑顔にするくすぐりオバケ。財団で最も親しまれる癒やし枠。",
    "scp-5031": "「怪物」と向き合い方を変えた研究記録。意外な変化に心がほどける傑作。",
    "scp-3008": "出口のない巨大家具店でのサバイバル日誌。閉鎖空間の日常と恐怖が同居する。",

    # Horror
    "scp-1562": "遊具の滑り台から始まる閉所ホラー。シンプルな設定ほど息苦しい。",
    "scp-3633": "背後にあるはずのない気配を描く、静かな心理的恐怖。",
    "scp-6794": "日常の空間感覚が少しずつ狂っていく、現代的な不気味さの一本。",
    "scp-141-jp": "ありふれた浴室で起きる異変。身近な場所だからこそ想像が膨らむJPホラー。",
    "scp-289-jp": "視線と気配をテーマにした日本支部の定番怪異。短いながら後を引く。",
    "scp-300-jp": "文字の違和感からじわじわ侵食してくる、言葉の怖さを味わう一編。",
    "scp-536-jp": "民間伝承のような手触りと不穏な記録が絡み合う和風ホラー。",
    "scp-1019-jp": "実在しそうな住所と調査記録が生む、生々しい不気味さ。",
    "scp-1816-jp": "日常製品を思わせるタイトルとの落差に背筋が寒くなる一作。",
    "scp-2316": "「水の中の死体」を巡る認識災害。ページをスクロールする体験ごと怖い。",
    "scp-1981": "再生するたびに内容が変わるVHS映像。不気味なファウンド・フッテージの古典。",
    "scp-2718": "極秘ファイルを開いた先に待つ「死後」を巡る衝撃作。閲覧の仕掛けも秀逸。",
    "scp-3005": "光と認識を巡る不可解な実験記録。意味が繋がった瞬間にゾッとする。",
    "scp-3998": "焼き払われたはずの影が戻る怪奇譚。冷徹な記録と不気味な余韻。",
    "scp-3063": "小さな虫と取引を巡る不穏な物語。静かに追い詰められる展開が巧み。",
    "scp-1733": "録画された試合の中で繰り返されるループ。記録が進むほど異様さが増す。",
    "scp-2852": "冠婚葬祭に紛れ込む招かれざる親戚。祝祭が変質していく不条理ホラー。",
    "scp-1875": "古いチェス盤を巡る記録。段階的に開示される補遺の演出で知られる定番。",

    # Emotional
    "scp-1281": "遥か遠くから届けられた最後のメッセージ。静かな余韻が長く残るSF感動作。",
    "scp-2265": "ある夕食の記憶を繰り返し記録する物語。切ない人間ドラマが胸を打つ。",
    "scp-2295": "布切れで人を癒やそうとする小さなクマ。けなげな行動記録に涙する名作。",
    "scp-4999": "最期の瞬間にそっと寄り添う存在。Keter分類なのに優しい、異色の傑作。",
    "scp-194-jp": "記憶の奥にある大切な景色を描いた、日本支部屈指の切ない一編。",
    "scp-243-jp": "短い本文にぎゅっと込められた感謝と恩返し。初見の着地が温かい。",
    "scp-548-jp": "雨音に重なる歌声と、残された記録。静かな情景が浮かぶJPの名作。",
    "scp-1340-jp": "故障した一台の車が運ぶ記憶。日常の延長線上にある優しさが沁みる。",
    "scp-2040-jp": "未来からの呼びかけと現在を生きる想い。SFの枠組みで胸に迫る一本。",
    "scp-544-jp": "誰もいない放送室から響く声。切なさと少しの不思議が響き合う代表作。",
    "scp-147-jp": "収容と自由のあいだで交わされる対話。読後に静かな問いが残る。",
    "scp-1762": "段ボール箱から飛び立つ折り紙のドラゴンたち。別れと成長を描く不朽の名作。",
    "scp-3001": "何もない暗闇に放り出された研究員の5年間。孤独と愛を刻む記録文学。",
    "scp-6001": "理想の世界を旅する猫との対話。財団という存在の意味を見つめ直す大作。",
    "scp-1084-jp": "傷を抱えた人にそっと寄り添う優しい異常。静かな救いを感じる一編。",
    "scp-2624": "宇宙へ旅立った犬の記憶を継ぐ信号。実話への敬意が胸を熱くする。",

    # Funny & warm
    "scp-1370": "悪の帝王を名乗りながら全く脅威になれない小型ロボット。実験記録が最高に可笑しい。",
    "scp-3092": "おもちゃのゴリラたちが繰り広げる大真面目な作戦行動。発想の勝利。",
    "scp-4759": "ドーナツ税に異議を唱える奇妙な現象。真面目な報告書口調との温度差が絶妙。",
    "scp-374-jp": "魚釣りのルールを大真面目に運用する秘密結社。軽快に読めるJPコメディ。",
    "scp-1475-jp": "壮大な狙いとズレた着地に笑ってしまう、テンポ抜群の日本支部作品。",
    "scp-1570-jp": "ありがた迷惑を突き詰めたような異常。思わずニヤリとする日常系ユーモア。",
    "scp-1171": "人間嫌いの異次元住人と研究員の奇妙なチャット交流。会話の掛け合いが楽しい。",
    "scp-3338": "一緒に暮らしたがる楽器たち。ゆるい可愛さと丁寧な観察記録が魅力。",
    "scp-3375": "旅を続けるチンアナゴの観察日誌。写真と記録のほのぼの感に癒やされる。",
    "scp-3892": "就寝タイムがなぜかメタル仕様になる異常。タイトルそのままの勢いが楽しい。",
    "scp-426": "一人称でしか語れないトースター。文体の制約を逆手に取った初期の傑作。",
    "scp-522-jp": "空気中のフランスパン濃度を測るという謎のこだわり。短く笑える定番JP。",
    "scp-1134-jp": "回転寿司が熱いバトル競技に化ける、日本支部ならではのカオスな名物記事。",
    "scp-1210-jp-j": "キメラ合成を巡る全力のボケ。JPジョーク記事の入口として外せない一本。",
    "scp-666-jp-j": "「究極の恐怖」を真面目に検証して起きる珍事。勢いで笑い飛ばせるジョーク。",
    "scp-1841-ex": "かつて異常とされた文化現象を財団目線で振り返る、ニヤリとできるSCP-EX。",

    # Long reads
    "scp-1730": "突如現れた別世界の「サイト-13」への大規模突入作戦。圧巻の探索長編。",
    "scp-5000": "なぜ財団は人類に宣戦布告したのか。パワードスーツの記録から謎を追う大作。",
    "scp-4000-jp": "日本支部4000番を飾る重厚な長編。名前と記録を巡る壮大な構成。",
    "scp-3000-jp": "日本の伝承と蒐集院の歴史が織りなす、圧巻スケールのJP大作。",
    "scp-3000": "深海に潜む巨大なウツボと記憶処理剤の源泉。圧倒的な雰囲気で迫る名編。",
    "scp-3999": "執筆と現実改変の境界が崩れていく、異色かつ濃密なメタ長編。",
    "scp-2935": "すべての生命が絶えた並行世界の調査記録。静かな絶望が胸に迫る傑作。",
    "scp-7000": "「不運」をテーマにした7000コンテスト優勝作。人間味あふれる群像劇。",
    "scp-2911-jp": "歴史の転換点を壮大な情報量で描き切る、読み応え抜群のJP長編。",
    "scp-2001-jp": "複数の組織と視点が交差する、重厚な日本支部2000番台の代表作。",
    "scp-2222-jp": "長い旅路と灯火のモチーフが響く、じわじわと感情を揺さぶる長編。",
    "scp-1777-jp": "森の奥で積み重なる記録と違和感。腰を据えて味わいたい探索譚。",
    "ykamikura-s-proposal": "重層的な歴史と組織の思惑が交錯する、読み応え十分なJP-001提言。",
    "unnamed-file": "財団と他団体の垣根を越える名作Tale。世界観の広がりを体感できる。",
    "scp-2041-jp": "独特な語り口と圧倒的なボリュームで駆け抜ける、強烈な個性派長編。",
    "quintessence": "壮大なスケールで描かれる人気Tale。長編物語としてじっくり浸れる。",

    # Short reads & JP icons
    "scp-280-jp": "わずか数行で凄まじい危機を伝える、日本支部最多評価クラスの超短編。",
    "scp-2000-jp": "短い文量の中に鮮やかな発想と余韻を凝縮した、JP2000番の顔。",
    "scp-040-jp": "「ねこです」の一言で日本支部を象徴する存在になった、認識災害の入門作。",
    "scp-161-jp": "ある漢字にまつわる奇妙な違和感。記事自体に仕込まれた遊び心に唸る。",
    "scp-240-jp": "「0匹のイナゴ」という矛盾した題名が腑に落ちる瞬間が気持ちいい短編。",
    "scp-8900-ex": "かつて世界の色はどう見えていたのか。空を見上げたくなるSCP-EXの最高峰。",
    "scp-2521": "言葉で語れない存在をピクトグラムだけで表現した、視覚的表現の金字塔。",
    "scp-404-jp": "404エラー画面をそのまま報告書にした、ミニマルで鋭いアイデア作。",
    "scp-444-jp": "黒塗りだらけの文書の奥に何が隠されているのか。考察欲を刺激する定番。",
    "scp-2144-jp": "読者に直接語りかけてくるタイトルから始まる、一風変わった体験型短編。",
    "scp-3936": "「職務に忠実であれ」の繰り返しが反転する瞬間が鮮やかな短編Thaumiel。",

    # Mind-bending
    "scp-471-jp": "噂話が実体を帯びていく恐怖。身近な伝播の仕組みがじわっと効く。",
    "scp-062-jp": "誰にとっても当たり前の前提が揺らぐ、切れ味鋭い日本支部の名作。",
    "scp-096-jp": "わずかな誤字から広がる異変。文章を読む行為そのものに意識が向く。",
    "scp-3519": "「世界が終わる日」という噂が静かに社会へ広まっていく終末記録。",
    "scp-3002": "記憶の中に住み着く思考の侵食。ページの変調とともに緊張が高まる。",
    "scp-2140": "見た者の過去を書き換えて忠実な職員にする画像。発想の鋭さが光る。",
    "scp-1655-jp": "アクセス権限と情報の隠蔽を巧みに使った、読むほど深まるJP記事。",
    "scp-567-jp": "文書に巣食う電子ワームの挙動をページ演出で体感できる一本。",
    "scp-083-jp": "猫と潜水艦の名を冠した不思議な認識のパズル。読み解く楽しさがある。",
    "solvex-s-proposal": "短い記述と精緻な仕掛けで「提言」の概念を刷新したJP-001の名作。",

    # Time, space & SF
    "scp-1958": "宇宙を目指して改造されたバンと若者たちの旅。切なくロマンあるSF。",
    "scp-3200": "宇宙の広大な空洞を巡る壮大な調査。時間と因果のスケールに圧倒される。",
    "scp-4823": "タイトルは陽気なのにスケールの大きな宇宙SF。意外性のある名作。",
    "scp-077-jp": "時間を巻き戻すように暴走する現象。シンプルなアイデアが冴えるJP-SF。",
    "scp-508-jp": "夜空と巨人のモチーフが幻想的な、詩情あふれるSF寄りの一編。",
    "scp-646-jp": "過去改変に協力する存在との対話。タイムパラドックスの余韻が心地よい。",
    "scp-798-jp": "宇宙の彼方からの応答を待つ、静かで不穏なファーストコンタクト譚。",
    "scp-1150-jp": "絶望的な終末への最後の手段。Apollyonクラスの重みを味わうSF。",
    "scp-1910-jp": "ラーメンとUFOという意外な組み合わせから広がる、ユーモラスな宇宙譚。",
    "scp-1012": "特定の和音が揃ったときに起きる物理現象。科学的な不気味さが光る。",
    "scp-2000": "人類文明を再起動するための地下施設。財団の世界観を支える重要Thaumiel。",
    "scp-009-jp": "「閏秒」という現実の時間の隙間に潜む異常。着眼点が抜群に面白い。",
    "meshiochislash-s-proposal": "時間と「時刻」を巡る美しい構造。日本支部で最も支持される001提言の一つ。",

    # JP picks
    "scp-085-jp": "タイトルのインパクトと裏腹に堅実な報告書構成が光る初期JPの名作。",
    "scp-502-jp": "終わらない手続きの迷宮。日常の書類仕事を異常へと昇華させた快作。",
    "scp-251-jp": "共有フォルダを舞台にした身近なデジタル怪異。現代的な手触りが魅力。",
    "scp-496-jp": "閲覧プロトコルそのものが演出になっている、緊張感のあるJPギミック作。",
    "scp-132-jp": "書物を喰らう紙魚とテキストの変容。文芸的な面白さが際立つ。",
    "scp-587-jp": "冷静な検証と意外な着地で魅せる、手堅いミステリー調の報告書。",
    "scp-079-jp": "タイトルから想像できない展開を見せる、初期日本支部の隠れた話題作。",
    "scp-171-jp": "食卓の優しさと違和感のバランスが絶妙な、心に残るJP作品。",
    "scp-219-jp": "穏やかな海を行く潜水艦の記録。静かな雰囲気と余韻を味わえる。",
    "scp-565-jp": "小さなヒーローたちの健気な活躍。温かさと少しの切なさが同居する。",
    "scp-1045-jp": "言葉遊びと視覚の仕掛けが融合した、JP屈指のアイデア賞的作品。",
    "scp-910-jp": "街で見かける標識・シンボルに潜む違和感。現実と地続きの怖さがある。",

    # Beyond reports
    "log-of-anomalous-items-jp": "SCPにするほどではない小さな不思議が並ぶ記録集。隙間時間に眺めるだけでも楽しい。",
    "news4pamwac-fox": "ネット掲示板スレ形式で進む要注意団体PAMWACの名物記事。テンポと落差が最高。",
    "taboo": "名付けのルールを厳密に守らなければならない異界の森。幻想と緊張が交錯する。",
    "inspiration-exam": "テスト形式のフォーマットで楽しめる変わり種Tale。読む手が止まらない。",
    "talk-to-you-jp": "財団で働く人々の心情にそっと光を当てる、優しい語り口のTale。",
    "wikipedia-shigastan": "架空の国のWikipedia記事という体裁で世界観を立ち上げる、抜群のフォーマット作。",
    "chuukunn-s-proposal": "複数の視点と記録が折り重なる、物語性の高いJP-001提言。",
    "early-summer-1998": "異常が日常となった「1998年」カノンの空気を伝える、瑞々しい入口Tale。",
    "document-recovered-from-the-marianas-trench": "深海から回収された短いメモが財団の裏史を匂わせる、不朽の短編Tale。",
    "1998-911-hub": "歴史の分岐点を異常存在とともに描き直す、1998年カノンの中核ハブ。",
    "sinro-soudan": "何気ない進路相談の会話から財団世界が覗く、軽妙な日本支部Tale。",
    "ykamikura-6": "静かな余韻を残す人物描写が光る、感情を揺さぶるJPの短編Tale。",
    "scp-front-jp": "財団のフロント企業リストを眺めるだけでも世界観が膨らむ定番ページ。",
    "necos-kitchen": "財団ロゴを料理するという奇抜な発想をユーモラスに描き切る人気Tale。",
    "lecture-of-unusual-lives": "新人職員向け講義という形式で、異常生物との向き合い方を語る良作。",
    "your-turn": "名もなき職員の視点から財団の矜持を描く、熱い読後感のTale。",

    # Creatures
    "scp-111": "ペット用に開発された小さなドラゴンカタツムリ。愛らしい観察記録に和む。",
    "scp-3466": "鳥たちの意外な生態をユーモラスに追う、ほっこりしつつ少し不思議な一本。",
    "scp-1371-jp": "おやつを巡る微笑ましいやり取り。生きもの好きにおすすめしたいJP記事。",
    "scp-1186-jp": "小さな穴の中で紡がれる優しい交流。怖くない生きものSCPの良作。",
    "scp-070-jp": "犬と「犬ではないなにか」の不思議な共生。タイトルの可愛さと奥深さが魅力。",
    "scp-280-fr": "フランス支部発の心温まる動物SCP。読後にふっと笑顔になれる翻訳名作。",
    "scp-131": "ころころ転がる一つ目の「アイポッド」。初期から愛される財団のマスコット的存在。",
    "scp-529": "下半身が見えない猫のジョーシー。チーズが大好きな可愛さで親しまれる定番。",

    # Format surprises
    "scp-325-jp-j": "「クリックしないで」と言われると押したくなる心理を突く、インタラクティブな傑作ジョーク。",
    "scp-tcg-jp-j": "SCPをトレーディングカードゲーム化した遊び心満点の企画記事。",
    "scp-001-jp-j": "日本支部の定番ネタが勢ぞろいするお祭り騒ぎのジョーク提言。",
    "scp-4000": "名前に関する禁忌を本文の言葉遣いそのもので体現した、4000コンテスト優勝作。",

    # NEW: Not scary extras
    "scp-1706-jp": "「叩けば直る」を優しい物語へ広げた、読後感の心地よいSafeクラスの名作。",

    # NEW: International branch gems
    "scp-cn-1109": "中国支部屈指の人気作。壮大な計画と切れ味鋭い結末が光るThaumiel。",
    "scp-779-ko": "韓国支部を代表する発想の妙。「結果論」という切り口に唸らされる一本。",
    "scp-es-138": "スペイン語圏支部発のギミック系傑作。ページ構成そのものが謎を語る。",
    "scp-cn-2000": "中国支部2000番を飾る野心作。複雑な因果とスケール感を堪能できる。",
    "scp-cn-1210": "東洋的な詩情と怪異が溶け合う、中国支部の人気ホラー・ファンタジー。",
    "scp-444-ko": "韓国支部で高く評価される重厚なホラー。じわじわ迫る恐怖の演出が巧み。",
    "scp-101-fr": "フランス支部を代表する名作。静かな違和感から世界の見え方が変わる。",
    "scp-210-fr": "可愛らしい題名と不穏な余韻のコントラストが際立つフランス支部の傑作。",
    "scp-1711-ru": "Q&A形式で軽快に読ませながら本質を突く、ロシア支部らしい知的な一編。",
    "scp-505-ko": "身近なランドセルを題材に切ない余韻を描く、韓国支部の良作。",
    "scp-188-ko": "壮大なイメージと静かな物語が響く、韓国支部初期の定番作品。",
    "scp-027-pt": "ポルトガル語支部から届いた、ページ表現と緊張感が光る異色ファイル。",
    "scp-190-de": "ドイツ支部ならではのユーモアと神話パロディが楽しい個性派SCP。",
    "scp-023-de": "コンタクトレンズを通した視覚の変容を描く、ドイツ支部の手堅い名作。",

    # NEW: Urban legend & folklore
    "scp-606-jp": "閉鎖的な信仰と建築の恐怖を描く、日本支部の骨太な怪奇報告書。",
    "scp-3355-jp": "日常の街角に突如現れる美容室。現代都市伝説のような不気味さが冴える。",
    "scp-1995-jp": "日本の伝承「牛御前」を財団の視点で再構築した、迫力ある和風怪異。",
    "scp-804-jp": "童話や戒めの匂いをまとった不穏なルール。静かに怖さが積み上がる。",
    "scp-1343-jp": "古い家系と土地の因縁を丁寧に描く、和風オカルト好きに刺さる長編寄り作。",
    "scp-513-jp": "川の向こう岸という境界のモチーフが胸に迫る、情緒ある日本支部怪談。",
    "scp-686-jp": "日常に紛れ込む「しるし」の不気味さ。気づいた瞬間から目が離せない。",
    "scp-777-jp": "昔話の気配を漂わせながら現代の収容へと接続する、味のある民俗SCP。",
    "scp-1602-jp": "馴染み深い童歌を題材にした、ユーモアと不気味さの紙一重を楽しむ一本。",

    # NEW: SCP-EX
    "scp-014-jp-ex": "「異常ではなかった」と分かった瞬間に胸が締め付けられる、JP-EX屈指の名作。",
    "scp-500-jp-ex": "「特効薬」の正体を巡る切ない反転。短いながら忘れられない読後感。",
    "scp-3000-jp-ex": "遥かな時間のスケールで正常と異常を問い直す、知的なJP-EX作品。",
    "scp-233-jp-ex": "静かな事務記録の向こうに人の人生が浮かび上がる、しみじみ沁みる一編。",
    "scp-3001-jp-ex": "医療記録の改竄から見えてくる現実の影。シリアスな読み味のあるEX。",
    "scp-1000-jp-ex": "星を見上げる人類の歩みと重なる、ロマンと余韻に満ちたJP-EX。",
    "scp-2996-jp-ex": "「幽霊」と記録された現象の正体とは。身近な視点で納得させられる好編。",
    "scp-711-ex": "未来から来た男を巡る、少し切なく鮮やかな着地の翻訳SCP-EX。",
    "scp-3554-jp-ex": "Dクラス職員の呼び名を巡る、ハッとさせられる視点転換のJP-EX。",
    "scp-4734-ex": "タイトルの優しさと現実的なオチの対比が印象に残る翻訳EX。",

    # NEW: SCP-001 proposals
    "k-cal-s-proposal": "引き継ぎ文書の体裁で財団の根幹に迫る、構成が美しいJP-001提言。",
    "okaka-onigiri-s-proposal-ii": "「隔絶」をテーマに壮大な世界観を紡ぐ、重厚な日本支部の001提言。",
    "kyougoku-s-proposal": "妖怪・民俗のモチーフを001番のスケールへ昇華させた異色のJP提言。",
    "amamiel-sanks-s-proposal": "終末と夢を巡る幻想的な筆致が際立つ、余韻の深いJP-001提言。",
    "ikkeby-v-s-proposal": "複数の証言と視点から一つの真実に迫る、知的なJP-001提言。",
    "kwana-s-proposal": "壮大な艦橋のイメージで財団の役割を描き出す、SF色豊かな001提言。",
    "fattyacid-s-proposal": "長大な物語の果てに待つ到達点。腰を据えて読みたいJP-001大作。",
    "scp-001-ex": "「良い子」の機械が下した判断とは。簡潔で刺さる英語圏の異色001提言。",
    "djkaktus-s-proposal-iii": "O5評議会を巡る壮大な叙事詩。ウロボロス・サイクルを代表する超大作。",
    "tuftos-proposal": "深紅の王という神話的存在を哲学的に解き明かす、英語圏001の必読作。",

    # NEW: GoI showcase
    "g-b-0183": "日本生類創研の販売カタログ書式。企業パンフ風の語り口と不気味さの対比が絶妙。",
    "koigarezaki-news-1224": "超常社会のニュースを報じる恋昏崎新聞社の記事。世界観のリアルさが際立つ。",
    "scp-1006-jp": "カバーストーリーと報道の裏側を鮮やかに描く、恋昏崎新聞社関連の人気作。",
    "scp-1710-jp": "世界オカルト連合と財団が交錯する、豪快な発想と構成のJP名作。",
    "scp-1833-jp": "東弊重工やGOCも絡む重層的な異常。複数団体の存在感を味わえる。",
    "scp-1500-jp": "日本の伝統行事と東弊重工・犀賀派の思惑が交差する、読み応えある一編。",
    "scp-1111-jp": "日本支部固有の歴史組織「蒐集院」の重みを知るための必読Thaumiel。",
    "scp-756-jp": "高級異常商社MC&Dらしい「便利な品」と、その代償を描くスマートな一本。",
    "scp-2217": "壊れた神の教会と財団の共闘を描く、壮大なスケールの翻訳名作。",
    "the-birth-of-a-miracle": "ハーマン・フラーの不気味なサーカスを舞台にした、幻想的なGoIフォーマット。",
    "ambrose-the-end-of-the-world": "異常な高級料理店アンブローズ・レストランのメニュー表。設定の遊び心が楽しい。",

    # NEW: Canon gateways
    "broken-masquerade-hub": "「もし異常の存在が世界中にバレたら？」を描く、最も親しみやすい人気カノン。",
    "1998-hub": "超常技術が公然と社会に溶け込んだもう一つの現代を描く、日本支部発の大人気カノン。",
    "end-of-death-hub": "「ある日突然、誰も死ねなくなったら」を徹底的に掘り下げる衝撃のカノン。",
    "antimemetics-division-hub": "「記憶に残らない敵」と戦う反ミーム部門の連作。SCP屈指のSFスリラー。",
    "canon-jp-2": "「もし財団が正義の味方ではなく支配者だったら」を描く、日本支部定番の異色カノン。",
    "polar-light": "静謐な空気感と連作の繋がりが美しい、日本支部の人気シェアード・ワールド。",
    "taisho150-hub": "大正時代がそのまま続いた異世界日本を舞台にする、ロマンあふれるJPカノン。",
    "undertokyo-hub": "東京の地下に広がるもう一つの都市と怪異を描く、冒険心くすぐるJPカノン。",
    "kaiki-meimeiden-hub": "古今の怪異譚を連作で紡ぐ、日本的な怪談の趣が強いカノンハブ。",
    "on-guard-43-hub": "個性豊かな職員たちが織りなす群像劇が魅力の、現代英語圏で絶大な人気を誇るカノン。",
    "third-law-hub": "魔法と科学が融合した「奇跡論」の世界を描く、サイバーパンク×オカルトの定番カノン。",
    "no-return-hub": "分岐した2つの未来を並行して描く、近年の大規模シェアード・ワールド。",
    "site-17-hub": "冷徹な管理施設サイト-17の裏側を掘り下げる、ダークで重厚な連作群。",
    "admonition": "財団の傲慢が引き起こす巨大異常を描く、ハイコンセプトSF連作シリーズ。",

    # NEW: Keter / Thaumiel / K-class
    "scp-1450-jp": "極限まで削ぎ落とした手順書から危機の大きさが伝わる、鋭い短編Keter。",
    "scp-2317": "セキュリティクリアランスが上がるごとに真実が明かされる、Keter構造の傑作。",
    "scp-030-jp": "現代インフラを脅かす日本生類創研製の脅威。リアリティある初期JPのKeter。",
    "scp-3309": "記事の削除そのものを物語へ組み込んだ、メタ構造と切なさが光るThaumiel。",
    "scp-1153-jp": "誰かの別れと世界の維持を静かに重ねる、心に残る日本支部のThaumiel。",
    "scp-1374-jp": "「大団円」の題名が鮮やかに反転する、日本支部K-クラスの名作。",
    "scp-1370-jp": "楽園の喪失と世界の変容を描く、スケールの大きなJP終末報告書。",
    "scp-1690-jp": "循環と終焉のモチーフが鋭く噛み合う、切れ味のあるK-クラス作品。",
    "scp-1917-jp": "印象的なタイトルと切迫した記録が胸を打つ、ドラマティックな終末譚。",
    "scp-1280-jp": "現実性の概念「ヒューム値」を軸に描く、SF感たっぷりのK-クラス入門作。",
    "scp-1000": "伝説の「ビッグフット」に壮大な裏設定を与えた、初期から愛される名作。",
    "scp-3797": "「たった1度だけ撃てる未来の銃」というロマンあふれる時間SF・Thaumiel。",
    "scp-3999-jp": "物語の続きを巡るApollyonクラス。日本支部らしいメタ発想が炸裂する。",

    # NEW: Science & medical
    "scp-500": "あらゆる病を治す赤い錠剤。数が限られているからこその実験記録が面白い古典。",
    "scp-049": "「悪疫」を治療しようとするペスト医師。丁寧なインタビュー記録が象徴的な定番。",
    "scp-008": "古典的なゾンビ感染症を財団流の冷徹なバイオハザード文書に落とし込んだ初期作。",
    "scp-217": "生体を少しずつ歯車へ変えていくウイルス。スチームパンク的な不気味さが光る。",
    "scp-610": "シベリアの隔離地域に広がる変異感染症。探査記録の緊張感で知られる名作。",
    "scp-1025": "読んだ病気の症状が現れる百科事典。シンプルな発想と心理の揺れが巧み。",
    "scp-3199": "人類の遺伝子にまつわる不気味な生物兵器。生物学的な描写のリアルさが際立つ。",
    "scp-086-jp": "身近な感染症ホラーにひねりを効かせた、サクッと読める日本支部のKeter。",
    "scp-890-jp": "培養肉という現代バイオ技術を仏教説話と結びつけた、独創的なJP名作。",
    "scp-2299-jp": "「正常であること」への恐怖を医学・心理の切り口で描く、読み応えある一作。",
    "scp-004-jp": "絶対に矛盾を生まない電卓。数学と論理のパズルが好きな人におすすめ。",
    "scp-010-jp": "未来から来たパソコンを巡る技術記録。ガジェット好きの心をくすぐるJP作。",
}


def main() -> None:
    discovery = json.loads(DISCOVERY_JA.read_text(encoding="utf-8"))
    by_id = {article["id"]: article for article in discovery["articles"]}

    food_ids = set(next(t["articleIds"] for t in THEMES if t["id"] == "food-and-drink"))
    seen_theme_ids = set()
    seen_labels = set()
    used_article_ids = set()

    for theme in THEMES:
        tid = theme["id"]
        assert tid not in seen_theme_ids, f"duplicate theme id: {tid}"
        assert theme["label"] not in seen_labels, f"duplicate label: {theme['label']}"
        seen_theme_ids.add(tid)
        seen_labels.add(theme["label"])

        aids = theme["articleIds"]
        assert 10 <= len(aids) <= 20, f"{tid} count out of range: {len(aids)}"
        assert len(aids) == len(set(aids)), f"{tid} has duplicate articleIds"

        if tid != "food-and-drink":
            overlap = food_ids.intersection(aids)
            assert not overlap, f"{tid} overlaps food-and-drink: {overlap}"

        missing = [aid for aid in aids if aid not in by_id]
        assert not missing, f"{tid} has IDs missing from discovery-ja.json: {missing}"

        notes = theme.get("articleNotes", {})
        for aid in aids:
            used_article_ids.add(aid)
            if aid not in notes:
                assert aid in ARTICLE_REASONS and ARTICLE_REASONS[aid].strip(), (
                    f"missing editorial reason for {aid} in {tid}"
                )

    # Keep only reasons actually referenced by themes (minus food-and-drink which uses articleNotes)
    filtered_reasons = {
        aid: ARTICLE_REASONS[aid]
        for aid in sorted(used_article_ids)
        if aid in ARTICLE_REASONS
    }

    payload = {
        "schemaVersion": 2,
        "locale": "ja",
        "updatedAt": date.today().isoformat(),
        "categories": CATEGORIES,
        "references": REFERENCES,
        "ui": {
            "number_locale": "ja-JP",
            "article_word": "記事",
            "character_word": "文字",
            "minute_word": "分",
            "approx_prefix": "約",
            "under_minute": "1分未満",
            "share_button": "この選書を共有",
            "share_copied": "URLをコピーしました",
            "guide_link": "解説・詳細",
            "error": "テーマ別の記事を読み込めませんでした。時間をおいて再読み込みしてください。",
        },
        "articleReasons": filtered_reasons,
        "themes": THEMES,
    }

    TARGET.write_text(
        json.dumps(payload, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    print(
        f"wrote {TARGET.name}: {len(THEMES)} themes, "
        f"{len(used_article_ids)} unique articles, "
        f"{len(filtered_reasons)} editorial reasons + {len(FOOD_NOTES)} attributed food notes"
    )


if __name__ == "__main__":
    main()
