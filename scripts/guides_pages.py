"""Evergreen SEO reference guides (Object Classes, Glossary, Groups of Interest) in JA & EN.

Provides original, spoiler-free reference content that answers high-volume
beginner/search queries and connects readers into curated reading shelves,
/scp/ detail pages, catalog filters, and the SCP Docs iOS app.
Never mirrors official wiki article bodies; always cites official wikis as authoritative.
"""
from __future__ import annotations

import json
from html import escape

from scp_link_index import scp_page_href

APP_STORE_URL = "https://apps.apple.com/app/scp-docs/id6765882660"

GUIDE_META = {
    "guide-classes": {
        "ja": {
            "title": "SCP オブジェクトクラス一覧・図鑑（Safe・Euclid・Keter・Thaumielほか） — SCP Docs",
            "description": "SCP財団のオブジェクトクラス（Safe・Euclid・Keter・Thaumiel・Apollyon・Neutralized・Explained等）の違いを「箱テスト」と代表SCP付きでわかりやすく解説。",
            "h1": "SCP オブジェクトクラス一覧・図鑑",
            "eyebrow": "SCP REFERENCE GUIDE / OBJECT CLASSES",
            "lede": "オブジェクトクラスは「危険度」ではなく「収容の難しさ」を表す分類です。定番の箱テストと代表SCPから、主要クラスの違いをひと目で整理しました。",
            "page_title": "オブジェクトクラス一覧",
            "short_label": "オブジェクトクラス図鑑",
            "short_desc": "Safe / Euclid / Keter / Thaumiel / Apollyon の違いを箱テストと代表作で整理。",
        },
        "en": {
            "title": "SCP Object Classes Guide (Safe, Euclid, Keter, Thaumiel & More) — SCP Docs",
            "description": "Clear guide to SCP Foundation Object Classes (Safe, Euclid, Keter, Thaumiel, Apollyon, Archon, Neutralized, Explained) with the Box Test and classic examples.",
            "h1": "SCP Object Classes Guide",
            "eyebrow": "SCP REFERENCE GUIDE / OBJECT CLASSES",
            "lede": "Object Classes measure how hard an anomaly is to contain — not how dangerous it is. Use the Locked Box Test and representative files to tell every major class apart.",
            "page_title": "Object Classes Guide",
            "short_label": "Object Classes Guide",
            "short_desc": "Safe, Euclid, Keter, Thaumiel & Apollyon explained via the Locked Box Test.",
        },
    },
    "guide-glossary": {
        "ja": {
            "title": "SCP 用語集・初心者ガイド（Dクラス・記憶処理・認識災害・反ミーム・K-クラス） — SCP Docs",
            "description": "SCP報告書を読むときに頻出する基本用語（Dクラス職員、O5評議会、機動部隊、記憶処理、認識災害、反ミーム、ヒューム値、K-クラスシナリオ等）をネタバレなしで解説。",
            "h1": "SCP 用語集・初心者ガイド",
            "eyebrow": "SCP REFERENCE GUIDE / GLOSSARY",
            "lede": "SCP報告書やTaleでよく登場する専門用語・設定ワードを、初見の方にもつかみやすくまとめました。気になる項目から関連する選書や代表SCPへ進めます。",
            "page_title": "SCP用語集・初心者ガイド",
            "short_label": "SCP用語集・初心者ガイド",
            "short_desc": "Dクラス・記憶処理・認識災害・反ミーム・ヒューム値・K-クラスを要点解説。",
        },
        "en": {
            "title": "SCP Glossary & Beginner's Guide (D-Class, Amnestics, Antimemetics, K-Class) — SCP Docs",
            "description": "Spoiler-free beginner's glossary of essential SCP Foundation terms: D-Class, O5 Council, MTFs, amnestics, cognitohazards, antimemetics, Humes, K-Class scenarios, and canons.",
            "h1": "SCP Glossary & Beginner's Guide",
            "eyebrow": "SCP REFERENCE GUIDE / GLOSSARY",
            "lede": "A clear, spoiler-free reference for recurring SCP Foundation terminology — from D-Class personnel and amnestics to cognitohazards, Hume levels, and K-Class scenarios.",
            "page_title": "SCP Glossary & Guide",
            "short_label": "SCP Glossary & Guide",
            "short_desc": "D-Class, amnestics, cognitohazards, antimemetics, Humes, and K-Class explained.",
        },
    },
    "guide-goi": {
        "ja": {
            "title": "SCP 要注意団体（GoI）一覧ガイド（GOC・蛇の手・日本生類創研・蒐集院ほか） — SCP Docs",
            "description": "SCP世界に登場する主要な要注意団体（世界オカルト連合・蛇の手・壊れた神の教会・MC&D・日本生類創研・蒐集院・恋昏崎新聞社・東弊重工など）の特徴と代表作を紹介。",
            "h1": "SCP 要注意団体（GoI）一覧ガイド",
            "eyebrow": "SCP REFERENCE GUIDE / GROUPS OF INTEREST",
            "lede": "異常に関与する組織はSCP財団だけではありません。破壊・共存・売買・研究など異なる目的を持つ主要14団体（海外・日本支部）と、最初の一本におすすめの記事を整理しました。",
            "page_title": "要注意団体（GoI）ガイド",
            "short_label": "要注意団体（GoI）ガイド",
            "short_desc": "GOC・蛇の手・日本生類創研・蒐集院・恋昏崎新聞社など主要14団体を解説。",
        },
        "en": {
            "title": "SCP Groups of Interest (GoI) Guide (GOC, Serpent's Hand, MC&D & More) — SCP Docs",
            "description": "Overview of major SCP Foundation Groups of Interest — Global Occult Coalition, Serpent's Hand, Chaos Insurgency, Church of the Broken God, Sarkic Cults, MC&D, and more.",
            "h1": "SCP Groups of Interest (GoI) Guide",
            "eyebrow": "SCP REFERENCE GUIDE / GROUPS OF INTEREST",
            "lede": "The SCP Foundation is not alone in dealing with the anomalous. Explore the goals, methods, and signature files of major Groups of Interest across the Foundation universe.",
            "page_title": "Groups of Interest Guide",
            "short_label": "Groups of Interest Guide",
            "short_desc": "GOC, Serpent's Hand, Chaos Insurgency, Broken God, MC&D & JP-branch groups.",
        },
    },
}

OBJECT_CLASSES = [
    {
        "id": "safe", "name_ja": "Safe（セーフ）", "name_en": "Safe", "tier": "primary",
        "box_ja": "箱に入れて放置しても、何も起きない。",
        "box_en": "Lock it in a box and leave it alone — nothing happens.",
        "desc_ja": "安全という意味ではなく、「収容手順を守っていれば確実に抑えられる」クラスです。起動すれば極めて危険な物体でも、保管が簡単なら Safe に分類されます。",
        "desc_en": "Safe does not mean harmless — it means containment is reliable and predictable. Even a lethal artifact can be Safe if leaving it locked away prevents activation.",
        "examples": [("scp-999", "くすぐりオバケ", "The Tickle Monster"), ("scp-914", "ぜんまい仕掛け", "The Clockworks"), ("scp-500", "万能薬", "Panacea"), ("scp-280-jp", "縮小する時空間異常", "SCP-280-JP")],
        "discover_oc": "safe",
    },
    {
        "id": "euclid", "name_ja": "Euclid（ユークリッド）", "name_en": "Euclid", "tier": "primary",
        "box_ja": "箱に入れて放置すると、何が起きるか完全には分からない。",
        "box_en": "Lock it in a box and leave it alone — you are not entirely sure what will happen.",
        "desc_ja": "SCP報告書で最も多い標準クラス。自律的に動く存在、知性を持つ生きものや人間型など、予測できない挙動への継続的な監視・対応が必要な対象に割り当てられます。",
        "desc_en": "The most common class in the archive. Assigned to anomalies requiring ongoing monitoring or care — especially autonomous, sapient, or living entities whose behavior cannot be fully predicted.",
        "examples": [("scp-173", "彫刻 - オリジナル", "The Sculpture"), ("scp-096", "シャイガイ", "The Shy Guy"), ("scp-087", "吹き抜けた階段", "The Stairwell"), ("scp-3008", "古いイケア", "A Perfectly Normal, Regular Old IKEA")],
        "discover_oc": "euclid",
    },
    {
        "id": "keter", "name_ja": "Keter（ケテル）", "name_en": "Keter", "tier": "primary",
        "box_ja": "箱に入れても、たびたび脱走・突破しようとする。",
        "box_en": "Lock it in a box and leave it alone — it will routinely escape or resist containment.",
        "desc_ja": "収容が非常に困難で、大規模な設備・厳格な手順・継続的なコストを要するクラスです。必ずしも攻撃的とは限らず、世界中に自然発生する無害な現象でも Keter になることがあります。",
        "desc_en": "Assigned to anomalies that are exceedingly difficult or costly to contain reliably. Not every Keter is hostile — some are benign phenomena that occur unpredictably worldwide.",
        "examples": [("scp-682", "不死身の爬虫類", "Hard-to-Destroy Reptile"), ("scp-2521", "●●|●●●●●|●●|●", "●●|●●●●●|●●|●"), ("scp-4999", "私たちを見守るもの", "Someone to Watch Over Us"), ("scp-100-jp", "屋根裏部屋の宇宙", "SCP-100-JP")],
        "discover_oc": "keter",
    },
    {
        "id": "thaumiel", "name_ja": "Thaumiel（タウミエル）", "name_en": "Thaumiel", "tier": "secondary",
        "box_ja": "それ自体が「箱」として他の異常を抑える。",
        "box_en": "It is the box itself — used to contain other anomalies.",
        "desc_ja": "財団が別のSCPを収容したり、世界の破滅から回復したりするために積極的に利用する「切り札」級の異常です。存在自体が高度な機密に指定されることが多くあります。",
        "desc_en": "Anomalies that the Foundation actively uses to contain other anomalies or protect baseline reality. Thaumiel files are frequently among the Foundation's most closely guarded secrets.",
        "examples": [("scp-2000", "機械仕掛けの神", "Deus Ex Machina"), ("scp-3000", "アナンタシェーシャ", "Anantashesha"), ("scp-2000-jp", "伝書使", "SCP-2000-JP"), ("scp-3936", "職務に忠実であれ", "Working as Intended")],
        "discover_oc": "thaumiel",
    },
    {
        "id": "neutralized", "name_ja": "Neutralized（ニュートラライズド）", "name_en": "Neutralized", "tier": "secondary",
        "box_ja": "もはや異常性を失い、ただの物・過去になった。",
        "box_en": "It is no longer anomalous — destroyed, deceased, or rendered inert.",
        "desc_ja": "破壊・死亡・性質の変化などによって異常性を完全に失ったオブジェクトに与えられる分類です。物語の結末や切ない余韻を描く名作が多く見られます。",
        "desc_en": "Anomalies that have lost their anomalous properties through destruction, death, or natural cessation. Many poignant, story-driven files carry this classification.",
        "examples": [("scp-1762", "ドラゴンの逝く場所", "Where The Dragons Went"), ("scp-3519", "静かなる日々", "These Quiet Days"), ("scp-548-jp", "歌う雨音", "SCP-548-JP"), ("scp-062-jp", "生存権", "SCP-062-JP")],
        "discover_oc": "neutralized",
    },
    {
        "id": "explained", "name_ja": "Explained（エクスプレインド / SCP-EX）", "name_en": "Explained (SCP-EX)", "tier": "secondary",
        "box_ja": "よく調べたら異常ではなく、科学や日常で説明できた。",
        "box_en": "Once thought anomalous, now understood through mainstream science or logic.",
        "desc_ja": "かつて異常として収容されていたものの、後の研究や時代の変化によって「普通の自然現象・社会現象」と判明した報告書です。皮肉や視点の反転が光る作品が揃っています。",
        "desc_en": "Former anomalies later understood as natural, scientific, or historical phenomena — often delivering sharp irony, tragedy, or a striking shift in perspective.",
        "examples": [("scp-8900-ex", "青い、青い空", "Sky Blue Sky")],
        "discover_oc": "explained",
    },
    {
        "id": "apollyon", "name_ja": "Apollyon（アポリオン）", "name_en": "Apollyon", "tier": "esoteric",
        "box_ja": "どんな箱にも入らず、世界の終末を避けられない。",
        "box_en": "No box can hold it — containment is impossible and catastrophe looms.",
        "desc_ja": "そもそも収容が不可能であり、世界規模の破滅（K-クラスシナリオ）を引き起こす、あるいはすでに引き起こしつつある最上位の特殊クラスです。",
        "desc_en": "An esoteric class reserved for anomalies that cannot be contained by any known means and actively threaten an imminent world-ending scenario.",
        "examples": [("scp-3999", "私は私に起きることすべての中心にいる", "I Am At The Center of Everything That Happens To Me")],
        "discover_oc": "apollyon",
    },
    {
        "id": "archon", "name_ja": "Archon（アルコン）", "name_en": "Archon", "tier": "esoteric",
        "box_ja": "箱に入れられるが、入れない方が世界のためになる。",
        "box_en": "It could be put in a box, but containing it would cause worse harm.",
        "desc_ja": "理論上は収容できるものの、収容してしまうと社会や現実へさらに深刻な悪影響が出るため、財団があえて「収容しない」判断を下した特殊クラスです。",
        "desc_en": "Anomalies that theoretically could be contained, yet are deliberately left uncontained because isolating them would cause greater damage to reality or humanity.",
        "examples": [("scp-404-jp", "Not Found", "SCP-404-JP")],
        "discover_oc": "archon",
    },
    {
        "id": "ticonderoga", "name_ja": "Ticonderoga（タイコンデロガ）", "name_en": "Ticonderoga", "tier": "esoteric",
        "box_ja": "箱には入れられないが、放置しても問題が起きない。",
        "box_en": "Cannot be boxed, yet needs no containment because it causes no harm.",
        "desc_ja": "物理的・規模的に収容できないものの、放置しても人類や正常性の維持に支障がないため監視のみにとどめられる特殊クラスです。",
        "desc_en": "Anomalies that cannot be physically contained, but do not require active containment because they pose no threat to normalcy.",
        "examples": [("scp-444-jp", "█████[アクセス不許可]", "SCP-444-JP")],
        "discover_oc": "ticonderoga",
    },
]

GLOSSARY_TERMS = [
    ("scp-foundation", "SCP財団（Secure, Contain, Protect）", "SCP Foundation (Secure, Contain, Protect)",
     "異常な物体・生物・現象を一般社会から秘匿し、「確保（Secure）・収容（Contain）・保護（Protect）」する架空の秘密組織。共同創作プロジェクト全体の舞台設定です。",
     "A fictional clandestine organization dedicated to Securing, Containing, and Protecting humanity from anomalous objects, entities, and phenomena.",
     "reading/ja/first-steps.html", "reading/en/starter.html"),
    ("containment-procedures", "特別収容プロトコル", "Special Containment Procedures",
     "報告書の冒頭に置かれる「その異常をどう管理・隔離するか」の手順書。本文を読む前に収容ルールから異常の輪郭を推測するのもSCPならではの楽しみです。",
     "The opening section of an SCP report detailing how the Foundation isolates or manages an anomaly — often hinting at its nature before the description begins.",
     "reading/ja/first-steps.html", "reading/en/starter.html"),
    ("object-class", "オブジェクトクラス", "Object Class",
     "Safe・Euclid・Keter・Thaumiel など、収容の難易度や性質を示す標準ラベル。「危険度」ではなく「収容しやすさ」の目安である点が重要です。",
     "Standard labels (Safe, Euclid, Keter, Thaumiel, etc.) indicating containment difficulty rather than raw danger.",
     "guide-classes-ja.html", "guide-classes.html"),
    ("d-class", "Dクラス職員（Disposable）", "D-Class Personnel",
     "危険を伴う実験や収容作業に従事する使い捨て扱いの被験者クラス。多くの記事で「D-9341」のように番号で表記されます。",
     "Expendable test subjects assigned to hazardous containment duties and anomaly testing, typically identified by numerical designations.",
     "reading/ja/horror.html", "reading/en/horror.html"),
    ("o5-council", "O5評議会（監督評議会）", "O5 Council (Overseer Council)",
     "財団の最高意思決定機関。通常13名（O5-1〜O5-13）で構成され、正体や経歴は最高機密。重大なSCP-001提言や終末シナリオの背後に登場します。",
     "The secretive thirteen-member executive board at the top of the Foundation, holding ultimate authority over classified files and containment ethics.",
     "reading/ja/scp-001.html", "reading/en/scp001.html"),
    ("mtf", "機動部隊（MTF / Mobile Task Force）", "Mobile Task Force (MTF)",
     "特定分野の異常対処に特化した精鋭チーム。「九尾の狐（イプシロン-11）」「レッド・ライト・ハンド（アルファ-1）」など任務ごとの専門部隊が存在します。",
     "Specialized field units trained for specific anomalous threats — from containment breaches to cognitohazards, exploration, and urban response.",
     "reading/ja/long-reads.html", "reading/en/long.html"),
    ("amnestics", "記憶処理（クラスA〜F）", "Amnestics",
     "一般市民や職員から異常に関する記憶を消去・上書きする薬剤や処置。正常性（ヴェール）を維持するための基本手段として頻繁に登場します。",
     "Drugs or procedures used to erase or alter memories of anomalous events so the public remains unaware of the anomalous world.",
     "reading/ja/mind-bending.html", "reading/en/mind.html"),
    ("cognitohazard", "認識災害（Cognitohazard）", "Cognitohazard",
     "視覚・聴覚・嗅覚などの五感で知覚するだけで異常な影響が発動する性質。「見たら終わり」「聞いたら変化する」タイプのSCPに多く使われます。",
     "An anomaly triggered simply by perceiving it through one of the five senses — sight, sound, touch, smell, or taste.",
     "reading/ja/mind-bending.html", "reading/en/mind.html"),
    ("infohazard", "情報災害（Infohazard）", "Infohazard",
     "その存在について「知る」「語る」「記録する」こと自体が異常を引き起こす性質。文章の書き方そのものに制約がかかる傑作が多く生まれています。",
     "An anomaly triggered when information about it is known, spoken, or recorded — often forcing unusual document formats.",
     "reading/ja/format-surprises.html", "reading/en/mind.html"),
    ("memetic-antimemetic", "ミーム／反ミーム", "Memetic & Antimemetic",
     "ミームは人から人へ感染・伝播する異常な情報、反ミームは「記憶や認識から自然に滑り落ちて忘れられる」情報。反ミーム部門の連作は屈指の人気ジャンルです。",
     "Memetics spread compulsively from mind to mind; antimemetics actively erase or hide themselves from memory and perception.",
     "reading/ja/mind-bending.html", "reading/en/mind.html"),
    ("reality-hume", "現実改変・ヒューム値・スクラントン現実錨（SRA）", "Reality Bending, Humes & Scranton Reality Anchors",
     "物理法則を書き換える能力を「現実改変」、現実の強さを測る架空単位を「ヒューム値」、周囲の現実を安定させる装置を「スクラントン現実錨」と呼びます。",
     "Reality benders alter physical laws; Hume levels measure local baseline reality strength, while Scranton Reality Anchors stabilize warped zones.",
     "reading/ja/time-space.html", "reading/en/scifi.html"),
    ("k-class", "K-クラスシナリオ（世界終焉シナリオ）", "K-Class End-of-the-World Scenarios",
     "世界や人類の存続に関わる大破局の分類。XK（世界終焉）、CK（現実再構築）、NK（灰色の粘液）、ZK（現実不全）など多彩なバリエーションがあります。",
     "Foundation classifications for existential catastrophes — such as XK (End-of-the-World), CK (Reality Restructuring), and ZK (Reality Failure).",
     "reading/ja/k-class-apocalypse.html", "reading/en/keter_thaumiel.html"),
    ("goi", "要注意団体（GoI / Group of Interest）", "Group of Interest (GoI)",
     "財団以外にも異常に関わる外部組織の総称。世界オカルト連合（GOC）、蛇の手、日本生類創研、恋昏崎新聞社など独自の書式記事（GoIフォーマット）も人気です。",
     "External organizations interacting with anomalies — from rivals and governments to cults, artists, and anomalous merchants.",
     "guide-goi-ja.html", "guide-goi.html"),
    ("canon-tale", "カノン・Tale（テイル）", "Canons & Tales",
     "報告書ではなく小説形式で描く読み物が「Tale」、共通の世界設定のもとに複数作家が書き継ぐ連作群が「カノン」です。SCPには唯一の公式設定はなく「カノンは存在しない」が合言葉です。",
     "Tales are narrative prose stories set in the SCP universe; Canons are shared thematic settings written by multiple authors. There is no single mandatory canon.",
     "reading/ja/canon-gateways.html", "reading/en/world.html"),
    ("scp-001", "SCP-001 提言", "SCP-001 Proposals",
     "欠番である「001番」には複数の「提言（Proposal）」が並存しています。どれが真実でどれが偽装かは読者の解釈に委ねられており、大作・名作の宝庫です。",
     "Rather than one single SCP-001, the slot holds multiple competing Proposals exploring the Foundation's origins and deepest secrets.",
     "reading/ja/scp-001.html", "reading/en/scp001.html"),
    ("redaction", "黒塗り（████）・[データ削除済]", "Redactions & [DATA EXPUNGED]",
     "機密保護のために伏せられた箇所を示す表現。余白を読者の想像力に委ねることで、不気味さや臨場感を高める演出としても機能します。",
     "Censored details in containment files that reinforce clinical secrecy while leaving space for reader imagination.",
     "reading/ja/with-explainers.html", "reading/en/starter.html"),
]

GOI_LIST = [
    ("goc", "世界オカルト連合（GOC）", "Global Occult Coalition (GOC)", "国際・破壊派", "International · Destruction",
     "国連傘下の超常機関。異常を収容する財団に対し、脅威となる超常存在（パラ脅威）の破壊・排除を基本方針とします。財団とは対立も協力も行います。",
     "A United Nations coalition of occult organizations focused on protecting humanity by destroying paranormal threats rather than containing them.",
     [("scp-1710-jp", "ショパン・ゴジラ", "SCP-1710-JP")], "世界オカルト連合"),
    ("serpents-hand", "蛇の手（The Serpent's Hand）", "The Serpent's Hand", "国際・共存派", "International · Coexistence",
     "異次元の巨大書庫「放浪者の図書館」を拠点とする緩やかな運動体。異常な存在にも人権と自由があると考え、財団の収容主義を批判します。",
     "A decentralized movement based in the extrademensional Wanderers' Library advocating for the rights of sapient anomalies and open knowledge.",
     [("scp-2521", "●●|●●●●●|●●|●", "SCP-2521")], "蛇の手"),
    ("chaos-insurgency", "カオス・インサージェンシー", "Chaos Insurgency", "国際・離反組織", "International · Splinter Group",
     "かつて財団から離反した部隊を起源とする謎の武装組織。異常オブジェクトを兵器・道具として奪取・運用し、財団施設を襲撃します。",
     "A hostile splinter faction descended from rogue Foundation personnel that steals and weaponizes anomalies toward opaque strategic goals.",
     [("scp-093", "紅海の円盤", "Red Sea Object")], "カオス・インサージェンシー"),
    ("broken-god", "壊れた神の教会", "Church of the Broken God", "国際・宗教団体", "International · Religion",
     "機械の神「メカーネ」を信仰し、砕け散った神の部品を集めて再構築しようとする宗教勢力。異常な機械・時計仕掛けの遺物と深く関わります。",
     "A religious movement worshipping the mechanical deity Mekhane, seeking to gather anomalous clockwork relics and rebuild their shattered god.",
     [("scp-217", "時計仕掛けのウイルス", "The Clockwork Virus"), ("scp-2217", "鎚と鑕", "Hammer and Anvil")], "壊れた神の教会"),
    ("sarkic", "サーキック・カルト", "Sarkic Cults", "国際・生体魔術", "International · Fleshcraft",
     "肉体の変容・生体魔術（カルキストの教え）を操る古代起源の宗教・宗派群。壊れた神の教会とは歴史的な宿敵関係にあります。",
     "Ancient religious traditions practicing flesh-shaping and biological thaumaturgy, historically locked in ideological conflict with the Church of the Broken God.",
     [("scp-610", "にくにくしいもの", "The Flesh that Hates")], "サーキック"),
    ("mcd", "マーシャル・カーター＆ダーク（MC&D）", "Marshall, Carter, and Dark Ltd.", "国際・超常商社", "International · Commerce",
     "富裕層向けに異常な美術品・体験・アイテムを高額で売買する会員制の高級クラブ兼商社。倫理よりも利益を重視する冷徹なビジネスが特徴です。",
     "An exclusive club and brokerage selling rare anomalous luxuries, experiences, and artifacts to the ultra-wealthy.",
     [("scp-756-jp", "便利なパスポート", "SCP-756-JP")], "mc&d"),
    ("wondertainment", "ワンダーテインメント博士", "Dr. Wondertainment", "国際・異常玩具", "International · Toys",
     "子ども向けの不思議な玩具・ゲーム・生物を製造する謎の存在または企業。悪意はないものの、結果として危険な異常を引き起こすこともしばしばです。",
     "An enigmatic toymaker producing whimsical, reality-bending children's products that range from delightful to inadvertently hazardous.",
     [("scp-111", "ドラゴンカタツムリ™", "Dragon-Snails™")], "ワンダーテインメント博士"),
    ("herman-fuller", "ハーマン・フラーの不気味なサーカス", "Herman Fuller's Circus of the Disquieting", "国際・興行団", "International · Circus",
     "各地に現れては消える異常な見世物興行団。不思議な演者や幻想的な演目の裏に、過酷な舞台裏や人間ドラマが潜んでいます。",
     "A traveling anomalous circus showcasing impossible performers and curiosities, blending wonder with dark backstage drama.",
     [("scp-2852", "従兄弟のジョニー", "Cousin Johnny")], "ハーマン・フラー"),
    ("ambrose", "アンブローズ・レストラン", "Ambrose Restaurants", "国際・超常飲食", "International · Dining",
     "異常食材や異世界の調理法で客をもてなす超常レストランチェーン。メニュー表形式で書かれる GoI フォーマットが人気です。",
     "A multinational anomalous restaurant chain serving impossible cuisines, famous for its creative menu-style GoI format articles.",
     [("scp-294", "コーヒー自動販売機", "The Coffee Machine")], "アンブローズ・レストラン"),
    ("joicle", "日本生類創研（JOICLE）", "Japan Organisms Improvement and Creation Laboratory (JOICLE)", "日本支部・バイオ研究", "JP Branch · Biotech",
     "日本支部を代表する異常バイオ研究企業。「販売カタログ」形式の GoI フォーマットや、生きもの・食品系の独自SCPで絶大な存在感を放ちます。",
     "A signature Japanese-branch anomalous biotech corporation known for product-catalog GoI formats and unsettling bio-engineered organisms.",
     [("scp-444-jp", "█████[アクセス不許可]", "SCP-444-JP"), ("scp-240-jp", "0匹のイナゴ", "SCP-240-JP")], "日本生類創研"),
    ("shushuin", "蒐集院（しゅうしゅういん）", "The Shūshū-in", "日本支部・歴史組織", "JP Branch · Historical",
     "近代以前の日本で怪異や霊物を管理していた歴史組織。のちに財団日本支部へ吸収され、和風怪談・伝承系SCPの重要なバックボーンになっています。",
     "A historical Japanese institution that managed anomalies prior to being absorbed into the SCP Foundation's Japanese branch.",
     [("scp-3000-jp", "常世の国", "SCP-3000-JP"), ("scp-1111-jp", "国体護持", "SCP-1111-JP")], "蒐集院"),
    ("koigarezaki", "恋昏崎新聞社", "Koigarezaki News", "日本支部・超常報道", "JP Branch · Journalism",
     "超常社会の出来事を記事にして報じる日本の新聞社。新聞紙面風のフォーマットで、財団の裏側や「1998年」カノン等の世界観を立体的に描きます。",
     "A Japanese-branch paranormal newspaper reporting on anomalous society, adding rich journalistic perspective to Foundation-universe events.",
     [("scp-1006-jp", "カバーストーリー", "SCP-1006-JP")], "恋昏崎新聞社"),
    ("tohei", "東弊重工", "Tohei Heavy Industries", "日本支部・超常重工", "JP Branch · Engineering",
     "異常技術を用いた機械・インフラ・兵器を開発する日本の重工業企業。SF・工学系のJP記事でたびたび名前が挙がります。",
     "A Japanese-branch anomalous heavy-industry conglomerate building esoteric machinery, infrastructure, and hardware.",
     [("scp-1500-jp", "和魂祭", "SCP-1500-JP")], "東弊重工"),
    ("kisaragi", "如月工務店", "Kisaragi Works", "日本支部・生活雑貨", "JP Branch · Craftworks",
     "建築や日用品にささやかな異常を仕込む不思議な工務店。切なさや温かみ、日常のちょっとした違和感を描く名作JP記事と深く関わります。",
     "A Japanese-branch anomalous workshop crafting everyday buildings and objects, frequently linked with poignant, domestic-scale anomalies.",
     [("scp-544-jp", "孤独な放送室", "SCP-544-JP")], "如月工務店"),
]


def guide_promo_strip(lang: str, *, depth: str = "") -> str:
    """Compact 3-card cross-link strip to the 3 evergreen guides (JA & EN)."""
    if lang not in {"ja", "en"}:
        return ""
    f = escape
    suffix = "-ja.html" if lang == "ja" else ".html"
    heading = "SCP入門・リファレンスガイド" if lang == "ja" else "SCP Reference Guides"
    kicker = "REFERENCE GUIDES"
    cards = []
    for key in ("guide-classes", "guide-glossary", "guide-goi"):
        meta = GUIDE_META[key][lang]
        href = f"{depth}{key}{suffix}"
        cards.append(
            f'          <a class="guide-strip-card" href="{f(href)}">'
            f'<strong>{f(meta["short_label"])} →</strong>'
            f'<span>{f(meta["short_desc"])}</span></a>'
        )
    return f"""      <section class="guide-strip" aria-label="{f(heading)}">
        <p class="section-label">{kicker}</p>
        <h2 class="guide-strip-heading">{f(heading)}</h2>
        <div class="guide-strip-grid">
{chr(10).join(cards)}
        </div>
      </section>"""


def _example_links_html(examples: list[tuple[str, str, str]], lang: str) -> str:
    f = escape
    chips = []
    for sid, title_ja, title_en in examples:
        title = title_ja if lang == "ja" else title_en
        href = scp_page_href(sid, lang) or (
            f"discover-ja.html?q={sid}" if lang == "ja" else f"discover.html?q={sid}"
        )
        chips.append(
            f'<a class="guide-scp-chip" href="{f(href)}"><strong>{f(sid.upper())}</strong><span>{f(title)}</span></a>'
        )
    return "".join(chips)


def build_guide_page(page_key: str, lang: str, *, layout_fn, ad_slot_fn) -> str:
    f = escape
    meta = GUIDE_META[page_key][lang]
    home = "index-ja.html" if lang == "ja" else "index.html"
    reading = "reading-ja.html" if lang == "ja" else "reading.html"
    discover = "discover-ja.html" if lang == "ja" else "discover.html"
    recommend = "recommend-ja.html" if lang == "ja" else "recommend.html"

    mid_ad = ad_slot_fn(
        "mid", variant="banner",
        name="ガイド中段・横長広告" if lang == "ja" else "Guide Mid Ad",
        size="レスポンシブ横長" if lang == "ja" else "Responsive Horizontal",
        aria_label="広告" if lang == "ja" else "Advertisement",
    )
    bottom_ad = ad_slot_fn(
        "bottom", variant="banner",
        name="ガイド下部・横長広告" if lang == "ja" else "Guide Footer Ad",
        size="レスポンシブ横長" if lang == "ja" else "Responsive Horizontal",
        aria_label="広告" if lang == "ja" else "Advertisement",
    )

    home_canonical = "https://scpdocs.link/index-ja.html" if lang == "ja" else "https://scpdocs.link/"
    extra_ld: list[dict] = [
        {
            "@context": "https://schema.org",
            "@type": "Article",
            "headline": meta["h1"],
            "description": meta["description"],
            "inLanguage": lang,
            "publisher": {"@type": "Organization", "name": "NutsWorks", "url": "https://scpdocs.link/"},
        },
        {
            "@context": "https://schema.org",
            "@type": "BreadcrumbList",
            "itemListElement": [
                {"@type": "ListItem", "position": 1, "name": "ホーム" if lang == "ja" else "Home", "item": home_canonical},
                {"@type": "ListItem", "position": 2, "name": "テーマで読む" if lang == "ja" else "Collections", "item": f"https://scpdocs.link/{reading}"},
                {"@type": "ListItem", "position": 3, "name": meta["page_title"], "item": f"https://scpdocs.link/{page_key}{'-ja' if lang == 'ja' else ''}.html"},
            ],
        },
    ]

    if page_key == "guide-classes":
        primary_cards = []
        other_cards = []
        for oc in OBJECT_CLASSES:
            name = oc["name_ja"] if lang == "ja" else oc["name_en"]
            box = oc["box_ja"] if lang == "ja" else oc["box_en"]
            desc = oc["desc_ja"] if lang == "ja" else oc["desc_en"]
            box_lbl = "箱テスト" if lang == "ja" else "Locked Box Test"
            ex_lbl = "代表的なSCP" if lang == "ja" else "Representative files"
            filter_lbl = f'{oc["discover_oc"].upper()} の記事一覧を見る →' if lang == "ja" else f'Browse {oc["discover_oc"].upper()} entries →'
            card = f"""        <article id="{f(oc['id'])}" class="guide-entry-card">
          <div class="guide-entry-head">
            <h3>{f(name)}</h3>
            <span class="guide-class-badge guide-class-{f(oc['id'])}">{f(oc['discover_oc'].upper())}</span>
          </div>
          <p class="guide-box-rule"><strong>{f(box_lbl)}:</strong> {f(box)}</p>
          <p>{f(desc)}</p>
          <div class="guide-examples">
            <span class="guide-examples-label">{f(ex_lbl)}</span>
            <div class="guide-scp-chips">{_example_links_html(oc['examples'], lang)}</div>
          </div>
          <p class="guide-card-foot"><a href="{discover}?oc={f(oc['discover_oc'])}">{f(filter_lbl)}</a></p>
        </article>"""
            if oc["tier"] == "primary":
                primary_cards.append(card)
            else:
                other_cards.append(card)

        sec1_h = "基本の3大クラス（Safe・Euclid・Keter）" if lang == "ja" else "The Three Primary Classes (Safe, Euclid, Keter)"
        sec2_h = "補助・特殊クラス（Thaumiel・Neutralized・Explained・Apollyon ほか）" if lang == "ja" else "Secondary & Esoteric Classes (Thaumiel, Neutralized, Explained, Apollyon & More)"
        shelf_cta = (
            '<div class="guide-cta-box">'
            '<h3>クラス別・定番から実際に読んでみる</h3>'
            '<p>「Keter・Thaumielの極致」「怖くない・癒やし」「解明済み（SCP-EX）」の選書リストから、クラスごとの違いを名作で体感できます。</p>'
            '<div class="guide-cta-links">'
            '<a class="btn-primary" href="reading/ja/class-keter-thaumiel.html"><span class="btn-main">Keter・Thaumiel 選書 →</span></a>'
            '<a class="btn-ghost" href="reading/ja/not-scary.html"><span class="btn-main">怖くない・癒やし選書</span></a>'
            '<a class="btn-ghost" href="reading/ja/explained-twist.html"><span class="btn-main">解明済み（SCP-EX）選書</span></a>'
            '</div></div>'
            if lang == "ja" else
            '<div class="guide-cta-box">'
            '<h3>Read iconic files by Object Class</h3>'
            '<p>Compare how classes feel in practice with our curated Keter &amp; Thaumiel, Gentle/Safe, and Explained (SCP-EX) reading shelves.</p>'
            '<div class="guide-cta-links">'
            '<a class="btn-primary" href="reading/en/keter_thaumiel.html"><span class="btn-main">Keter &amp; Thaumiel shelf →</span></a>'
            '<a class="btn-ghost" href="reading/en/safe_gentle.html"><span class="btn-main">Gentle / Safe shelf</span></a>'
            '<a class="btn-ghost" href="reading/en/explained.html"><span class="btn-main">Explained (SCP-EX) shelf</span></a>'
            '</div></div>'
        )
        content_html = f"""      <section class="guide-section" aria-labelledby="classes-primary">
        <h2 id="classes-primary" class="section-title-lg">{f(sec1_h)}</h2>
        <div class="guide-entry-list">
{chr(10).join(primary_cards)}
        </div>
      </section>
{mid_ad}
      <section class="guide-section" aria-labelledby="classes-secondary">
        <h2 id="classes-secondary" class="section-title-lg">{f(sec2_h)}</h2>
        <div class="guide-entry-list">
{chr(10).join(other_cards)}
        </div>
      </section>
{shelf_cta}"""
        extra_ld.append({
            "@context": "https://schema.org",
            "@type": "FAQPage",
            "mainEntity": [
                {
                    "@type": "Question",
                    "name": "Safeクラスは安全なSCPという意味ですか？" if lang == "ja" else "Does Safe mean an SCP is harmless?",
                    "acceptedAnswer": {
                        "@type": "Answer",
                        "text": "いいえ。オブジェクトクラスは危険度ではなく収容のしやすさを表します。放置すれば発動しない物体は、起動時に極めて危険でもSafeに分類されます。" if lang == "ja" else "No. Object Classes measure containment difficulty rather than danger. Even a deadly object can be Safe if locking it away reliably prevents activation.",
                    },
                },
                {
                    "@type": "Question",
                    "name": "KeterとApollyonの違いは何ですか？" if lang == "ja" else "What is the difference between Keter and Apollyon?",
                    "acceptedAnswer": {
                        "@type": "Answer",
                        "text": "Keterは収容が極めて困難ながら対策や手順で抑えようとするクラス、Apollyonはそもそも収容不可能で世界規模の破滅が避けられない最上位の特殊クラスです。" if lang == "ja" else "Keter anomalies are extremely hard to contain but still subject to containment protocols, whereas Apollyon anomalies cannot be contained at all and threaten global catastrophe.",
                    },
                },
            ],
        })

    elif page_key == "guide-glossary":
        term_cards = []
        for tid, ja_t, en_t, ja_d, en_d, ja_href, en_href in GLOSSARY_TERMS:
            title = ja_t if lang == "ja" else en_t
            desc = ja_d if lang == "ja" else en_d
            href = ja_href if lang == "ja" else en_href
            link_lbl = "関連する選書・ガイドを見る →" if lang == "ja" else "Explore related shelf or guide →"
            term_cards.append(
                f"""        <article id="{f(tid)}" class="guide-entry-card">
          <h3>{f(title)}</h3>
          <p>{f(desc)}</p>
          <p class="guide-card-foot"><a href="{f(href)}">{f(link_lbl)}</a></p>
        </article>"""
            )
        half = len(term_cards) // 2
        toc_links = "".join(
            f'<a href="#{f(tid)}">{f(ja_t.split("（")[0] if lang == "ja" else en_t.split(" (")[0])}</a>'
            for tid, ja_t, en_t, *_ in GLOSSARY_TERMS
        )
        toc_lbl = "用語クイックジャンプ" if lang == "ja" else "Jump to a term"
        content_html = f"""      <nav class="guide-toc" aria-label="{f(toc_lbl)}">
        <p class="section-label">{f(toc_lbl)}</p>
        <div class="guide-toc-links">{toc_links}</div>
      </nav>
      <section class="guide-section" aria-label="Glossary terms">
        <div class="guide-entry-list">
{chr(10).join(term_cards[:half])}
        </div>
      </section>
{mid_ad}
      <section class="guide-section" aria-label="More glossary terms">
        <div class="guide-entry-list">
{chr(10).join(term_cards[half:])}
        </div>
      </section>"""
        extra_ld.append({
            "@context": "https://schema.org",
            "@type": "FAQPage",
            "mainEntity": [
                {
                    "@type": "Question",
                    "name": f"{ja_t}とは？" if lang == "ja" else f"What is {en_t}?",
                    "acceptedAnswer": {"@type": "Answer", "text": ja_d if lang == "ja" else en_d},
                }
                for _, ja_t, en_t, ja_d, en_d, *_ in GLOSSARY_TERMS[:8]
            ],
        })

    else:  # guide-goi
        goi_cards = []
        for gid, ja_n, en_n, ja_b, en_b, ja_d, en_d, exs, ja_tag in GOI_LIST:
            name = ja_n if lang == "ja" else en_n
            badge = ja_b if lang == "ja" else en_b
            desc = ja_d if lang == "ja" else en_d
            ex_lbl = "関連する定番記事" if lang == "ja" else "Notable files"
            tag_href = f"discover-ja.html?tag={ja_tag}" if lang == "ja" else "discover.html?kind=GoI"
            tag_lbl = f"「{ja_tag}」タグの記事を探す →" if lang == "ja" else "Browse GoI articles in catalog →"
            goi_cards.append(
                f"""        <article id="{f(gid)}" class="guide-entry-card">
          <div class="guide-entry-head">
            <h3>{f(name)}</h3>
            <span class="guide-goi-badge">{f(badge)}</span>
          </div>
          <p>{f(desc)}</p>
          <div class="guide-examples">
            <span class="guide-examples-label">{f(ex_lbl)}</span>
            <div class="guide-scp-chips">{_example_links_html(exs, lang)}</div>
          </div>
          <p class="guide-card-foot"><a href="{f(tag_href)}">{f(tag_lbl)}</a></p>
        </article>"""
            )
        half = len(goi_cards) // 2
        goi_cta = (
            '<div class="guide-cta-box">'
            '<h3>要注意団体の名作をまとめて読む</h3>'
            '<p>日本生類創研・恋昏崎新聞社・蒐集院・世界オカルト連合・東弊重工などの代表作14本を選書リストにまとめています。</p>'
            '<div class="guide-cta-links">'
            '<a class="btn-primary" href="reading/ja/goi-showcase.html"><span class="btn-main">要注意団体（GoI）選書 14選 →</span></a>'
            '<a class="btn-ghost" href="reading/ja/canon-gateways.html"><span class="btn-main">カノン入門 14選</span></a>'
            '</div></div>'
            if lang == "ja" else
            '<div class="guide-cta-box">'
            '<h3>Dive into Canons &amp; Groups of Interest</h3>'
            '<p>Explore curated GoI formats and shared-universe canons in our dedicated reading collection.</p>'
            '<div class="guide-cta-links">'
            '<a class="btn-primary" href="reading/en/world.html"><span class="btn-main">Canons &amp; GoIs collection →</span></a>'
            '<a class="btn-ghost" href="discover.html?kind=GoI"><span class="btn-main">Search GoI files</span></a>'
            '</div></div>'
        )
        content_html = f"""      <section class="guide-section" aria-label="Groups of Interest">
        <div class="guide-entry-list">
{chr(10).join(goi_cards[:half])}
        </div>
      </section>
{mid_ad}
      <section class="guide-section" aria-label="More Groups of Interest">
        <div class="guide-entry-list">
{chr(10).join(goi_cards[half:])}
        </div>
      </section>
{goi_cta}"""

    other_guides = guide_promo_strip(lang)
    scope_note = (
        "※ 本ガイドはSCP財団の公式Wikiを読むための入門用リファレンスです。記事本文・著者表示・CC BY-SA 3.0 ライセンスの正本は各公式Wikiをご参照ください。"
        if lang == "ja" else
        "This guide is an original reader reference for exploring the official SCP Wikis. Full article texts, authorship, and CC BY-SA 3.0 licensing remain authoritative on the official wikis."
    )
    back_reading = "24のテーマ選書リストへ →" if lang == "ja" else "Browse all 16 reading collections →"
    back_quiz = "好みからSCPを選ぶ" if lang == "ja" else "Pick SCPs by Taste"

    ld_scripts = "\n".join(
        f'  <script type="application/ld+json">{json.dumps(obj, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")}</script>'
        for obj in extra_ld
    )

    body = f"""
    <main class="main-pad guide-page">
      <nav class="breadcrumb-nav" aria-label="Breadcrumb">
        <a href="{home}">{"ホーム" if lang == "ja" else "Home"}</a> / <a href="{reading}">{"テーマで読む" if lang == "ja" else "Collections"}</a> / <span>{f(meta['page_title'])}</span>
      </nav>
      <section class="hero search-catalog-hero" aria-labelledby="guide-title">
        <p class="section-label">{f(meta['eyebrow'])}</p>
        <h1 id="guide-title" class="hero-title">{f(meta['h1'])}</h1>
        <p class="hero-lede">{f(meta['lede'])}</p>
        <div class="scp-detail-actions">
          <a class="btn-primary" href="{reading}"><span class="btn-main">{f(back_reading)}</span></a>
          <a class="btn-ghost" href="{recommend}"><span class="btn-main">{f(back_quiz)}</span></a>
        </div>
      </section>
{content_html}
{other_guides}
      <p class="scope-note">{f(scope_note)}</p>
{bottom_ad}
    </main>
{ld_scripts}"""

    return layout_fn(
        page_key, lang,
        title=meta["title"],
        description=meta["description"],
        brand_line="Reference Guide",
        h1="SCP Docs",
        page_title=meta["page_title"],
        body=body,
        og_type="article",
        image=True,
    )
