#!/usr/bin/env python3
from __future__ import annotations

import argparse
import base64
import hashlib
import html
import json
import re
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[1]
DATA_ROOT = ROOT.parent / "data-scp-docs" / "list"
DEFAULT_BRANCH_DIR = DATA_ROOT / "jp"
DEFAULT_OUTPUT = ROOT / "assets" / "discovery-ja.json"

MANIFESTS = {
    "manifest_scp-jp.json": "SCP-JP",
    "manifest_scp-main.json": "翻訳SCP",
    "manifest_scp-int.json": "SCP-INT",
    "manifest_tales.json": "Tale",
    "manifest_canons.json": "Canon",
    "manifest_gois.json": "GoI",
    "manifest_jokes.json": "Joke SCP",
    "manifest_scp-ex.json": "SCP-EX",
    "manifest_scp001-proposals.json": "SCP-001提言",
    "manifest_collaboration.json": "共同制作",
}

EN_MANIFESTS = {
    "manifest_scp-foundation.json": "SCP",
    "manifest_scp-international.json": "SCP-INT",
    "manifest_tales.json": "Tale",
    "manifest_canons.json": "Canon",
    "manifest_gois.json": "GoI",
    "manifest_jokes.json": "Joke SCP",
    "manifest_scp-ex.json": "SCP-EX",
    "manifest_scp001-proposals.json": "SCP-001 Proposal",
    "manifest_collaboration.json": "Collaboration",
}


def _branch_manifests(branch_code: str, branch_label: str) -> dict[str, str]:
    return {
        f"manifest_scp-{branch_code}.json": branch_label,
        "manifest_scp-main.json": "SCP",
        "manifest_scp-int.json": "SCP-INT",
        "manifest_tales.json": "Tale",
        "manifest_canons.json": "Canon",
        "manifest_gois.json": "GoI",
        "manifest_jokes.json": "Joke SCP",
        "manifest_scp-ex.json": "SCP-EX",
        "manifest_scp001-proposals.json": "SCP-001",
        "manifest_collaboration.json": "Collaboration",
    }


STRUCTURAL_TAGS = {
    "jp", "en", "scp", "tale", "ハブ", "メタデータ", "合作", "合同編集",
    "注目記事", "注目の翻訳記事", "ページタイプ", "著者ページ",
}

EN_STRUCTURAL_TAGS = {
    "en", "scp", "tale", "hub", "metadata", "_cc", "_licensebox", "_image",
    "_adult", "_listpages", "co-authored", "featured", "author", "goi-format",
    "canon", "supplement", "collaboration", "international", "in-rewrite",
}

COMMON_STRUCTURAL_TAGS = EN_STRUCTURAL_TAGS | {
    "o", "oo", "ooo", "fr", "ru", "ko", "es", "pl", "cs", "de", "it", "pt", "pt-br",
    "th", "vn", "vi", "cn", "zh", "zh-tr", "tr", "id", "jp", "int",
    "conte", "이야기", "relato", "opowieść", "racconto", "conto", "truyện", "故事", "hikaye",
    "tłumaczenie", "oryginał", "übersetzt", "traduzido", "terjemahan", "原创", "原創", "翻譯",
    "korekce", "české", "deutsch", "goi格式", "合著", "структура:объект", "структура:рассказ",
    "структура:_одобрено_амс", "филиал:en", "филиал:ru", "филиал:jp", "филиал:fr", "филиал:de",
    "филиал:es", "филиал:it", "филиал:ko", "филиал:pl", "филиал:cn", "филиал:int",
    "_bild", "_imagem", "_o", "düzenlenecek", "vertont", "seri-tr", "scp-th", "scp-id", "kisah-id",
}

EERIE_TAGS = {
    "ホラー", "クリーピーパスタ", "認識災害", "精神影響", "記憶影響",
    "死体", "敵対的", "捕食", "幻覚", "情報災害",
}

EN_EERIE_TAGS = {
    "horror", "creepypasta", "cognitohazard", "mind-affecting", "memetic",
    "corpse", "hostile", "predatory", "hallucination", "infohazard", "body-horror",
    "psychological-horror",
}

GLOBAL_EERIE_TAGS = EN_EERIE_TAGS | {
    # fr
    "horreur", "danger-sensitif", "cognitodanger", "mémétique", "esprit", "cadavre", "hostile", "prédateur", "hallucination", "danger-informatif",
    # ru
    "аномалия:пси_воздействие", "аномалия:меметический", "аномалия:когнитивная_угроза", "аномалия:инфоугроза", "аномалия:галлюцинации", "аномалия:агрессивный", "свойство:труп", "жанр:хоррор",
    # ko
    "공포", "인식재해", "정신조작", "기억조작", "밈", "시체", "적대적", "포식", "환각", "정보재해",
    # es
    "psique-alterador", "cognitopeligro", "memético", "cadáver", "hostil", "depredador", "alucinación", "infopeligro",
    # pl
    "umysłowe", "memetyczne", "zagrożenie-poznawcze", "zwłoki", "wrogie", "drapieżne", "halucynacje", "zagrożenie-informacyjne",
    # cs
    "ovlivňující-mysl", "kognitohazard", "memetické", "mrtvola", "nepřátelské", "dravé", "halucinace", "infohazard",
    # de
    "bewusstseinsbeeinflussend", "kognitogefahr", "memetisch", "leiche", "feindselig", "räuberisch", "halluzination", "infogefahr",
    # it
    "alterazione-mentale", "pericolo-cognitivo", "memetico", "cadavere", "ostile", "predatorio", "allucinazione", "pericolo-informativo",
    # pt-BR
    "afeta-mente", "perigo-cognitivo", "memético", "cadáver", "hostil", "predatório", "alucinação", "perigo-informativo",
    # vi
    "ảnh-hưởng-tâm-trí", "nhận-thức-độc", "lan-truyền-nhận-thức", "xác-chết", "thù-địch", "săn-mồi", "ảo-giác", "thông-tin-độc", "kinh-dị",
    # zh-Hans / zh-Hant
    "恐怖", "精神影响", "精神影響", "认知危害", "認知危害", "模因", "记忆影响", "記憶影響", "尸体", "屍體", "敌意", "敵意", "掠食性", "幻觉", "幻覺", "信息危害", "資訊危害",
    # tr
    "bilişsel-tehlike", "zihin-etkileyici", "memetik", "ceset", "düşmanca", "yırtıcı", "halüsinasyon", "bilgi-tehlikesi",
    # id
    "pengaruhi-nalar", "bahaya-kognitif", "memetik", "mayat", "bermusuhan", "predator", "halusinasi", "bahaya-info",
    # th
    "ส่งผลต่อจิตใจ", "อันตรายทางการรับรู้", "มีม", "ศพ", "เป็นศัตรู", "นักล่า", "ภาพหลอน",
}

STRANGE_TAGS = {
    "異次元", "現実改変", "時間", "空間", "概念", "反ミーム", "ミーム",
    "ポータル", "夢界", "超次元",
}

EN_STRANGE_TAGS = {
    "extradimensional", "reality-bending", "temporal", "spatial", "conceptual",
    "antimemetic", "memetic", "portal", "dream", "meta", "paradox", "pataphysics",
}

GLOBAL_STRANGE_TAGS = EN_STRANGE_TAGS | {
    # fr
    "extradimensionnel", "réalité", "temporel", "spatial", "conceptuel", "antimémétique", "portail", "méta", "paradoxe",
    # ru
    "аномалия:экстрамерный", "аномалия:пространственный", "аномалия:временной", "аномалия:искажение_реальности", "аномалия:антимеметический", "аномалия:портал", "аномалия:концепция", "аномалия:мета",
    # ko
    "외부차원", "현실조작", "시간", "공간", "개념", "항밈", "포탈", "꿈", "메타", "역설",
    # es
    "extradimensional", "manipulador-de-realidad", "temporal", "espacial", "conceptual", "antimemético", "portal", "paradoja",
    # pl
    "ekstrawymiarowe", "rzeczywistość", "czasowe", "przestrzenne", "konceptualne", "antymemetyczne", "portal", "paradoks",
    # cs
    "extradimenzionální", "měnící-realitu", "časové", "prostorové", "konceptuální", "antimemetické", "portál", "paradox",
    # de
    "extradimensional", "realitätsverändernd", "zeitlich", "räumlich", "konzeptuell", "antimemetisch", "portal", "paradoxon",
    # it
    "extradimensionale", "alterazione-della-realtà", "temporale", "spaziale", "concettuale", "antimemetico", "portale", "paradosso",
    # pt-BR
    "extradimensional", "distorção-de-realidade", "temporal", "espacial", "conceitual", "antimemético", "portal", "paradoxo",
    # vi
    "ngoại-chiều", "bẻ-cong-thực-tại", "thời-gian", "không-gian", "khái-niệm", "phản-nhận-thức", "cổng", "nghịch-lý",
    # zh-Hans / zh-Hant
    "超维度", "超維度", "现实扭曲", "現實扭曲", "时间影响", "時間影響", "空间影响", "空間影響", "概念", "逆模因", "传送门", "傳送門", "梦境", "夢境", "meta", "悖论", "悖論",
    # tr
    "boyut-dışı", "gerçeklik-bükücü", "zamansal", "mekansal", "kavramsal", "antimemetik", "portal", "paradoks",
    # id
    "ekstradimensional", "pembengkok-realitas", "temporal", "spasial", "konseptual", "antimemetik", "portal", "paradoks",
}

WORLD_TAGS = {
    "世界オカルト連合", "日本生類創研", "壊れた神の教会", "蒐集院", "サーキック",
    "東弊重工", "パラウォッチ", "オネイロイ", "are-we-cool-yet", "mc&d",
}

EN_WORLD_TAGS = {
    "global-occult-coalition", "broken-god", "sarkic", "are-we-cool-yet",
    "marshall-carter-and-dark", "chaos-insurgency", "serpents-hand",
    "dr-wondertainment", "anderson", "prometheus", "gamers-against-weed",
    "parawatch", "fifthist", "oneiroi", "three-moons-initiative", "factory",
    "manna-charitable-foundation", "black-queen", "herman-fuller",
}

GLOBAL_WORLD_TAGS = EN_WORLD_TAGS | {
    "coi", "goi", "goc", "mc&d", "awcy", "sarkicisme", "église-du-dieu-brisé", "main-du-serpent", "insurrection-du-chaos",
    "связанная_организация:гок", "связанная_организация:црб", "связанная_организация:повстанцы_хаоса", "связанная_организация:длань_змея",
    "세계오컬트연합", "부서진신교단", "사르킥", "혼돈의반란", "뱀의손",
    "全球超自然联盟", "全球超自然聯盟", "破碎之神教会", "破碎之神教會", "欲肉教", "慾肉教", "混沌分裂者", "蛇之手", "工厂", "工廠",
}

LOCALE_CONFIGS: dict[str, dict[str, Any]] = {
    "ja": {
        "branch": "jp",
        "output": ROOT / "assets" / "discovery-ja.json",
        "source": "SCP Docs public JP catalog snapshot",
        "url_prefixes": ("https://scp-jp.wikidot.com/",),
        "manifests": MANIFESTS,
        "structural_tags": STRUCTURAL_TAGS,
        "eerie_tags": EERIE_TAGS,
        "strange_tags": STRANGE_TAGS,
        "world_tags": WORLD_TAGS,
        "featured_tags": {"注目記事", "注目の翻訳記事"},
    },
    "en": {
        "branch": "en",
        "output": ROOT / "assets" / "discovery-en.json",
        "source": "SCP Docs public EN catalog snapshot",
        "url_prefixes": ("https://scp-wiki.wikidot.com/", "https://scp-int.wikidot.com/"),
        "manifests": EN_MANIFESTS,
        "structural_tags": EN_STRUCTURAL_TAGS,
        "eerie_tags": EN_EERIE_TAGS,
        "strange_tags": EN_STRANGE_TAGS,
        "world_tags": EN_WORLD_TAGS,
        "featured_tags": {"featured"},
    },
}

_EXTRA_BRANCH_SPECS: list[tuple[str, str, str, str]] = [
    ("fr", "fr", "SCP-FR", "https://fondationscp.wikidot.com/"),
    ("ru", "ru", "SCP-RU", "https://scpfoundation.net/"),
    ("ko", "ko", "SCP-KO", "https://scpko.wikidot.com/"),
    ("es", "es", "SCP-ES", "https://lafundacionscp.wikidot.com/"),
    ("pl", "pl", "SCP-PL", "https://scp-pl.wikidot.com/"),
    ("cs", "cs", "SCP-CS", "https://scp-cs.wikidot.com/"),
    ("de", "de", "SCP-DE", "https://scp-wiki-de.wikidot.com/"),
    ("it", "it", "SCP-IT", "https://fondazionescp.wikidot.com/"),
    ("pt-br", "pt", "SCP-PT", "https://scp-pt-br.wikidot.com/"),
    ("th", "th", "SCP-TH", "https://scp-th.wikidot.com/"),
    ("vi", "vn", "SCP-VN", "https://scp-vn.wikidot.com/"),
    ("zh-hans", "cn", "SCP-CN", "https://scp-wiki-cn.wikidot.com/"),
    ("zh-hant", "zh-tr", "SCP-ZH", "https://scp-zh-tr.wikidot.com/"),
    ("tr", "tr", "SCP-TR", "https://scpvakfi.wikidot.com/"),
    ("id", "id", "SCP-ID", "https://scp-id.wikidot.com/"),
]

for _loc, _branch, _label, _prefix in _EXTRA_BRANCH_SPECS:
    LOCALE_CONFIGS[_loc] = {
        "branch": _branch,
        "output": ROOT / "assets" / f"discovery-{_loc}.json",
        "source": f"SCP Docs public {_branch.upper()} catalog snapshot",
        "url_prefixes": (_prefix,),
        "manifests": _branch_manifests(_branch, _label),
        "structural_tags": COMMON_STRUCTURAL_TAGS,
        "eerie_tags": GLOBAL_EERIE_TAGS,
        "strange_tags": GLOBAL_STRANGE_TAGS,
        "world_tags": GLOBAL_WORLD_TAGS,
        "featured_tags": {"featured", "注目記事", "精品"},
    }

MODE_ORDER = ("popular", "short", "long", "eerie", "strange", "world", "hidden", "recent")

OBJECT_CLASS_TAGS = (
    "safe", "euclid", "keter", "thaumiel", "neutralized", "explained",
    "pending", "apollyon", "archon", "ticonderoga", "decommissioned",
    "esoteric-class",
)

LOCALIZED_OBJECT_CLASS_MAP: dict[str, str] = {
    # fr
    "sûr": "safe", "euclide": "euclid", "neutralisé": "neutralized", "expliqué": "explained", "en-attente": "pending", "classe-ésotérique": "esoteric-class",
    # ru
    "класс:безопасный": "safe", "класс:евклид": "euclid", "класс:кетер": "keter", "класс:таумиэль": "thaumiel",
    "класс:нейтрализованный": "neutralized", "класс:обоснованный": "explained", "класс:аполлион": "apollyon",
    "класс:архонт": "archon", "класс:внесистемный": "esoteric-class", "класс:ожидает_классификации": "pending",
    # ko
    "안전": "safe", "유클리드": "euclid", "케테르": "keter", "타우미엘": "thaumiel",
    "무효": "neutralized", "해명": "explained", "아폴리온": "apollyon", "아르콘": "archon", "난해한-등급": "esoteric-class", "보류": "pending",
    # es
    "seguro": "safe", "neutralizado": "neutralized", "explicado": "explained", "pendiente": "pending", "clase-esotérica": "esoteric-class",
    # pl
    "bezpieczne": "safe", "zneutralizowane": "neutralized", "zrozumiane": "explained", "oczekujące": "pending", "ezoteryczna": "esoteric-class",
    # cs
    "bezpečné": "safe", "neutralizované": "neutralized", "vysvětlené": "explained",
    # de
    "sicher": "safe", "neutralisiert": "neutralized", "erklärt": "explained", "ausstehend": "pending", "esoterisch": "esoteric-class",
    # it
    "sicuro": "safe", "neutralizzato": "neutralized", "spiegato": "explained",
    # pt-BR
    "euclídeo": "euclid", "pendente": "pending", "classe-esotérica": "esoteric-class",
    # tr
    "güvenli": "safe", "öklid": "euclid", "etkisizleştirilmiş": "neutralized", "açıklanmış": "explained", "beklemede": "pending",
    # id
    "aman": "safe", "dinetralkan": "neutralized", "dijelaskan": "explained", "tertunda": "pending",
    # vi
    "an-toàn": "safe", "vô-hiệu-hóa": "neutralized", "đã-giải-thích": "explained",
}


EXCLUDED_ID_PREFIXES = (
    "adult:", "fragment:", "component:", "theme:", "system:", "forum:",
    "nav:", "deleted:", "draft:", "sandbox:",
)

EXCLUDED_CATALOG_TAGS = {
    "adult", "_adult", "成人内容", "成人內容", "r-18", "nsfw",
    "削除通知", "deletion-notice", "in-deletion",
}

BLANK_THUMB_SUFFIX = "/local--files/nav:side/blank.png"


def _clean_img_url(raw: Any) -> str | None:
    if not isinstance(raw, str):
        return None
    url = raw.strip()
    if not url:
        return None
    if url.startswith("http://"):
        url = "https://" + url.removeprefix("http://")
    if not url.startswith("https://"):
        return None
    path_part = url.split("?", 1)[0].split("#", 1)[0].lower()
    if path_part.endswith(BLANK_THUMB_SUFFIX):
        return None
    return url


def _clean_desc(raw: Any, max_len: int = 120) -> str | None:
    if not isinstance(raw, str):
        return None
    text = re.sub(r"\s+", " ", html.unescape(raw)).strip()
    if not text:
        return None
    if len(text) > max_len:
        return text[: max_len - 1].rstrip() + "…"
    return text


def _route_url(url: str) -> str:
    route_id = hashlib.sha256(url.encode("utf-8")).hexdigest()[:24]
    source = base64.urlsafe_b64encode(url.encode("utf-8")).decode("ascii").rstrip("=")
    return f"open/?id={route_id}&source={source}"


def _display_tags(tags: list[str], structural_tags: set[str] | None = None) -> list[str]:
    excluded = STRUCTURAL_TAGS if structural_tags is None else structural_tags
    visible = [tag for tag in tags if tag not in excluded and not tag.startswith("_") and len(tag) <= 28]
    return visible[:10]


def _object_class(tags: set[str]) -> str | None:
    for tag in OBJECT_CLASS_TAGS:
        if tag in tags:
            return tag
    for tag in tags:
        mapped = LOCALIZED_OBJECT_CLASS_MAP.get(tag)
        if mapped:
            return mapped
    return None


def _modes(
    kind: str,
    score: int,
    characters: int,
    created_at: int | None,
    tags: set[str],
    *,
    locale: str = "ja",
) -> list[str]:
    cfg = LOCALE_CONFIGS[locale]
    modes: list[str] = []
    if locale in {"en", "ja", "zh-hans"}:
        popular_threshold, min_mode_score, hidden_min, hidden_max = 100, 20, 15, 80
    elif locale == "ru":
        # scpfoundation.net uses a 1-5 rating scale.
        popular_threshold, min_mode_score, hidden_min, hidden_max = 4, 3, 2, 3
    elif locale in {"cs", "id", "th", "tr"}:
        popular_threshold, min_mode_score, hidden_min, hidden_max = 15, 3, 3, 14
    else:
        popular_threshold, min_mode_score, hidden_min, hidden_max = 30, 5, 5, 29
    if score >= popular_threshold:
        modes.append("popular")
    if 1_000 <= characters <= 6_500 and score >= min_mode_score:
        modes.append("short")
    if characters >= 20_000 and score >= min_mode_score:
        modes.append("long")
    if score >= min_mode_score and tags & cfg["eerie_tags"]:
        modes.append("eerie")
    if score >= min_mode_score and tags & cfg["strange_tags"]:
        modes.append("strange")
    if score >= min_mode_score and (kind in {"Tale", "Canon", "GoI"} or tags & cfg["world_tags"]):
        modes.append("world")
    if hidden_min <= score <= hidden_max and not tags & cfg["featured_tags"]:
        modes.append("hidden")
    if created_at is not None:
        modes.append("recent")
    return modes


def load_candidates(branch_dir: Path, *, locale: str = "ja") -> tuple[list[dict[str, Any]], list[str]]:
    cfg = LOCALE_CONFIGS[locale]
    articles: dict[str, dict[str, Any]] = {}
    generated_at: list[str] = []

    for filename, kind in cfg["manifests"].items():
        path = branch_dir / filename
        if not path.exists():
            continue
        payload = json.loads(path.read_text(encoding="utf-8"))
        if payload.get("generatedAt"):
            generated_at.append(str(payload["generatedAt"]))
        metadata = payload.get("metadata", {})
        for entry in payload.get("entries", []):
            article_id = str(entry.get("i", "")).lower()
            title = html.unescape(str(entry.get("t", ""))).strip()
            url = str(entry.get("u", "")).strip()
            if url.startswith("http://"):
                url = "https://" + url.removeprefix("http://")
            if not article_id or not title or not url.startswith(cfg["url_prefixes"]):
                continue
            if article_id.startswith(EXCLUDED_ID_PREFIXES):
                continue
            meta = metadata.get(article_id, {})
            score = int(meta.get("os") or 0)
            characters = int(meta.get("cc") or 0)
            created_at = int(meta["ct"]) if meta.get("ct") is not None else None
            raw_tags = [str(tag) for tag in meta.get("g", []) if isinstance(tag, str)]
            tag_set = set(raw_tags)
            if tag_set & EXCLUDED_CATALOG_TAGS or any(t.lower() in EXCLUDED_CATALOG_TAGS for t in raw_tags):
                continue
            modes = _modes(kind, score, characters, created_at, tag_set, locale=locale)
            candidate = {
                "id": article_id,
                "title": title,
                "url": url,
                "openUrl": _route_url(url),
                "kind": kind,
                "score": score,
                "characters": characters,
                "tags": _display_tags(raw_tags, cfg["structural_tags"]),
                "modes": modes,
            }
            branch_code = str(meta.get("r") or "").strip().lower()
            if branch_code:
                candidate["branch"] = branch_code
            img_url = _clean_img_url(meta.get("img"))
            if img_url:
                candidate["img"] = img_url
            desc_text = _clean_desc(meta.get("desc"))
            if desc_text:
                candidate["_desc"] = desc_text
            object_class = _object_class(tag_set)
            if object_class:
                candidate["objectClass"] = object_class
            if created_at is not None:
                candidate["createdAt"] = created_at
            existing = articles.get(url)
            if existing is None or score > existing["score"]:
                articles[url] = candidate

    return list(articles.values()), generated_at


def build_catalog(branch_dir: Path, *, locale: str = "ja", include_desc_map: bool = False) -> dict[str, Any]:
    cfg = LOCALE_CONFIGS[locale]
    candidates, generated_at = load_candidates(branch_dir, locale=locale)
    articles = sorted(candidates, key=lambda article: (article["kind"], article["id"]))
    desc_map: dict[str, str] = {}
    for article in articles:
        d = article.pop("_desc", None)
        if d and article["id"] not in desc_map:
            desc_map[article["id"]] = d
    mode_counts = {
        mode: sum(mode in article["modes"] for article in articles)
        for mode in MODE_ORDER
    }
    kind_counts = {
        kind: sum(article["kind"] == kind for article in articles)
        for kind in dict.fromkeys(cfg["manifests"].values())
    }
    object_class_counts = {
        object_class: sum(article.get("objectClass") == object_class for article in articles)
        for object_class in OBJECT_CLASS_TAGS
    }
    branch_counts_raw: dict[str, int] = {}
    for article in articles:
        b = article.get("branch")
        if b:
            branch_counts_raw[b] = branch_counts_raw.get(b, 0) + 1
    branch_counts = dict(sorted(branch_counts_raw.items(), key=lambda kv: (-kv[1], kv[0])))
    result: dict[str, Any] = {
        "schemaVersion": 2,
        "catalogGeneratedAt": max(generated_at) if generated_at else None,
        "source": cfg["source"],
        "articleCount": len(articles),
        "kindCounts": kind_counts,
        "branchCounts": branch_counts,
        "objectClassCounts": object_class_counts,
        "modeCounts": mode_counts,
        "articles": articles,
    }
    if include_desc_map:
        result["_descMap"] = desc_map
    return result


def main() -> None:
    parser = argparse.ArgumentParser(description="Build lightweight article-discovery catalogs.")
    parser.add_argument("--lang", default="ja", help="Locale code (e.g. ja, en, fr, zh-hans) or 'all'")
    parser.add_argument("--data-root", type=Path, default=DATA_ROOT)
    parser.add_argument("--branch-dir", type=Path, default=None)
    parser.add_argument("--output", type=Path, default=None)
    parser.add_argument("--output-dir", type=Path, default=None)
    args = parser.parse_args()

    req = args.lang.lower()
    if req == "all":
        locales = list(LOCALE_CONFIGS)
    elif req in LOCALE_CONFIGS:
        locales = [req]
    else:
        raise SystemExit(f"Unsupported --lang {args.lang!r}; expected 'all' or one of {sorted(LOCALE_CONFIGS)}")

    for locale in locales:
        cfg = LOCALE_CONFIGS[locale]
        branch_dir = args.branch_dir if (args.branch_dir and len(locales) == 1) else (args.data_root / cfg["branch"])
        if args.output and len(locales) == 1:
            output = args.output
        elif args.output_dir:
            output = args.output_dir / f"discovery-{locale}.json"
        else:
            output = cfg["output"]
        catalog = build_catalog(branch_dir, locale=locale, include_desc_map=True)
        desc_map = catalog.pop("_descMap", {})
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(
            json.dumps(catalog, ensure_ascii=False, separators=(",", ":")) + "\n",
            encoding="utf-8",
        )
        desc_output = output.parent / f"discovery-desc-{locale}.json"
        desc_output.write_text(
            json.dumps(desc_map, ensure_ascii=False, separators=(",", ":")) + "\n",
            encoding="utf-8",
        )
        print(f"wrote {len(catalog['articles'])} articles ({locale}) + {len(desc_map)} descs to {output}")


if __name__ == "__main__":
    main()
