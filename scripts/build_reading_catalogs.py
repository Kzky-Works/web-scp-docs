#!/usr/bin/env python3
"""Build localized recommendations-<locale>.json catalogs for all 16 non-Japanese locales.

Uses real multilingual tag matching, normalized object classes, manifest kinds
(SCP-001, SCP-EX, Tales, Canons, GoIs, Jokes, Recent), and curated iconic IDs,
while excluding adult/NSFW/system entries consistently with discovery catalogs.
"""
from __future__ import annotations

import base64
import hashlib
import json
from datetime import date
from pathlib import Path
from typing import Any, Iterable

from reading_locale_copy import (
    CATEGORY_LABELS,
    READING_LOCALES,
    READING_UI_EXTRAS,
    THEME_CATEGORIES,
    THEME_COPY,
)


ROOT = Path(__file__).resolve().parents[1]
DATA_ROOT = ROOT.parent / "data-scp-docs" / "list"
ASSET_ROOT = ROOT / "assets"
ITEMS_PER_THEME = 12

EXCLUDED_ID_PREFIXES = (
    "adult:", "fragment:", "component:", "theme:", "system:", "forum:",
    "nav:", "css:", "sandbox:", "draft:", "deleted:", "archived:",
)

EXCLUDED_CATALOG_TAGS = {
    "adult", "_adult", "成人内容", "成人內容", "r-18", "nsfw",
    "削除通知", "deletion-notice", "in-deletion", "удаление",
    "удалено", "삭제절차", "en-attente-de-suppression",
}

NATIVE_MANIFEST = {
    "en": "manifest_scp-foundation.json", "fr": "manifest_scp-fr.json",
    "ru": "manifest_scp-ru.json", "ko": "manifest_scp-ko.json",
    "es": "manifest_scp-es.json", "pl": "manifest_scp-pl.json",
    "cs": "manifest_scp-cs.json", "de": "manifest_scp-de.json",
    "it": "manifest_scp-it.json", "pt": "manifest_scp-pt.json",
    "th": "manifest_scp-th.json", "vn": "manifest_scp-vn.json",
    "cn": "manifest_scp-cn.json", "zh-tr": "manifest_scp-zh-tr.json",
    "tr": "manifest_scp-tr.json", "id": "manifest_scp-id.json",
}

MANIFEST_KIND = {
    "manifest_tales.json": "tale",
    "manifest_canons.json": "canon",
    "manifest_gois.json": "goi",
    "manifest_jokes.json": "joke",
    "manifest_recent.json": "recent",
    "manifest_scp001-proposals.json": "scp001",
    "manifest_scp-ex.json": "explained",
    "manifest_scp-int.json": "translation",
    "manifest_scp-international.json": "translation",
}

OBJECT_CLASS_MAP = {
    "safe": "safe", "sûr": "safe", "класс:безопасный": "safe", "안전": "safe",
    "seguro": "safe", "bezpieczne": "safe", "sicher": "safe", "güvenli": "safe", "aman": "safe",
    "euclid": "euclid", "euclide": "euclid", "класс:евклид": "euclid", "유클리드": "euclid",
    "euclídeo": "euclid", "öklid": "euclid",
    "keter": "keter", "класс:кетер": "keter", "케테르": "keter",
    "thaumiel": "thaumiel", "класс:таумиэль": "thaumiel", "타우미엘": "thaumiel",
    "neutralized": "neutralized", "neutralisé": "neutralized", "класс:нейтрализованный": "neutralized",
    "무효": "neutralized", "neutralizado": "neutralized", "zneutralizowane": "neutralized",
    "neutralisiert": "neutralized", "etkisiz-hale-getirildi": "neutralized",
    "explained": "explained", "expliqué": "explained", "класс:обоснованный": "explained",
    "해명": "explained", "explicado": "explained", "zrozumiane": "explained", "erklärt": "explained",
    "pending": "pending", "apollyon": "apollyon", "класс:аполлион": "apollyon",
    "archon": "archon", "ticonderoga": "ticonderoga", "esoteric-class": "esoteric-class",
}

# Multilingual tag sets for real thematic curation across all 16 branches
THEME_TAGS = {
    "horror": {
        "horror", "body-horror", "psychological-horror", "creepypasta", "corpse", "predatory", "hostile",
        "horreur", "cadavre", "prédateur", "hostile",
        "жанр:хоррор", "ужасы", "свойство:труп", "аномалия:хищник",
        "공포", "시체", "포식성", "적대적",
        "terror", "cadáver", "depredador", "groza", "zwłoki", "drapieżne",
        "horor", "mrtvola", "körperhorror", "leiche", "feindselig",
        "恐怖", "尸体", "敵對", "屍體", "捕食", "สยองขวัญ", "kinh-dị", "korku", "horor",
    },
    "mind": {
        "memetic", "antimemetic", "cognitohazard", "infohazard", "mind-affecting", "hallucination", "memory-affecting",
        "mémétique", "antimémétique", "danger-sensitif", "danger-informatif", "esprit", "hallucination",
        "аномалия:меметический", "аномалия:антимеметический", "аномалия:пси_воздействие", "аномалия:инфоугроза",
        "밈", "항밈", "인식재해", "정보재해", "정신조작", "기억조작",
        "memético", "antimemético", "cognitopeligro", "infopeligro", "psique-alterador",
        "memetyczne", "umysłowe", "ovlivňující-mysl", "memetisch", "kognitionsgefahr",
        "afeta-mente", "bilişsel-tehlike", "ảnh-hưởng-tâm-trí", "pengaruhi-nalar",
        "模因", "逆模因", "认知危害", "信息危害", "精神影响", "認知危害", "資訊危害", "精神影響",
    },
    "scifi": {
        "extraterrestrial", "temporal", "spatial", "extradimensional", "quantum", "paradox", "futuristic", "sci-fi", "science-fiction",
        "extraterrestre", "temporel", "spatial", "extradimensionnel",
        "аномалия:временной", "аномалия:пространственный", "аномалия:внеземной", "аномалия:экстрамерный",
        "외계", "시간", "공간", "외부차원", "역설",
        "pozaziemskie", "czasowe", "przestrzenne", "extraterrestrisch", "zeitlich", "räumlich",
        "星际", "时间", "空间", "超维度", "時間", "空間", "超維度", "地球外",
    },
    "creatures": {
        "animal", "canine", "feline", "avian", "insect", "reptilian", "aquatic", "biological", "species",
        "animal", "canin", "félin", "oiseau", "insecte", "reptile", "aquatique",
        "свойство:животное", "свойство:биологический",
        "동물", "생물학", "포유류", "조류", "파충류", "곤충",
        "zwierzę", "zvíře", "tier", "biologisch", "animale", "động-vật", "hayvan", "hewan",
        "动物", "生物性", "動物", "貓科", "犬科",
    },
    "medical": {
        "medical", "contagion", "virus", "bacteria", "biological", "genetic", "parasitic", "neurological", "skeletal", "blood",
        "médical", "contagion", "virus", "bactérie", "parasite", "génétique", "sang",
        "аномалия:инфекция", "аномалия:биологический", "свойство:медицинский",
        "의학", "전염성", "바이러스", "생물학", "기생", "유전",
        "médico", "contagio", "medyczne", "zakaźne", "medizinisch", "ansteckend", "biologico",
        "医学", "传染性", "病毒", "医学性", "醫學", "傳染性", "生物学",
    },
    "food": {
        "food", "gustatory", "liquid", "plant", "kitchen",
        "nourriture", "gustatif", "liquide",
        "свойство:пища", "свойство:еда", "свойство:жидкость",
        "음식", "미각", "액체",
        "comida", "alimento", "jedzenie", "jídlo", "nahrung", "cibo", "食物", "食品", "makanan", "yiyecek",
    },
    "history": {
        "historical", "military", "political", "artifact", "document", "religious", "antique",
        "historique", "militaire", "artefact", "religieux",
        "свойство:исторический", "свойство:артефакт", "свойство:религиозный",
        "역사", "군사", "유물", "종교",
        "histórico", "artefacto", "historyczne", "historické", "historisch", "storico",
        "历史", "历史性", "历史记录", "歷史", "文物", "宗教",
    },
    "folklore": {
        "folklore", "mythological", "religious", "ritual", "ghost", "spectral", "fae", "forest", "rural", "magic", "thaumaturgy",
        "folklore", "mythologique", "rituel", "fantôme", "magie", "forêt",
        "свойство:фольклор", "свойство:религиозный", "свойство:ритуал",
        "민속", "신화", "유령", "의식", "마법", "기적술",
        "folclore", "mitológico", "folklor", "mytologie", "mythologisch", "ritual",
        "民俗", "神话", "仪式", "鬼魂", "民俗學", "神話", "奇术", "ตำนาน", "dân-gian", "cerita-rakyat",
    },
    "interactive": {
        "meta", "format-screw", "interactive", "document", "online", "computer", "electronic", "website", "media",
        "méta", "document", "informatique", "électronique", "média",
        "свойство:мета", "свойство:документ", "свойство:электронный", "свойство:компьютер",
        "메타", "문서", "컴퓨터", "전자", "온라인",
        "metaficción", "electrónico", "elektroniczne", "komputer", "elektronisch", "meta",
        "meta", "文件", "电脑", "电子", "网络", "格式错乱", "文件", "電腦", "網路",
    },
    "campus": {
        "building", "location", "school", "educational", "city", "urban", "domestic", "toy", "game", "online",
        "bâtiment", "lieu", "ville", "jouet", "jeu",
        "свойство:локация", "свойство:здание", "свойство:город", "свойство:игрушка",
        "건물", "위치", "도시", "장난감", "게임", "학교",
        "ubicación", "edificio", "lokacja", "budynek", "ort", "gebäude", "luogo",
        "建筑", "地点", "城市", "玩具", "游戏", "校园", "建築", "地點", "日常",
    },
    "funny": {
        "comedy", "joke", "absurd", "humour", "humor", "comédie", "юмор", "шуточный",
        "코미디", "농담", "comedia", "komedia", "komödie", "umorismo", "搞笑", "喜剧", "幽默",
    },
}

ICONIC = {
    "starter": ["scp-173", "scp-049", "scp-055", "scp-076", "scp-087", "scp-093", "scp-096", "scp-3008", "scp-348", "scp-682", "scp-914", "scp-999"],
    "horror": ["scp-087", "scp-096", "scp-106", "scp-1981", "scp-2316", "scp-2718", "scp-2852", "scp-3001", "scp-3999", "scp-4666", "scp-783", "scp-1733"],
    "emotional": ["scp-348", "scp-1281", "scp-1762", "scp-2265", "scp-2295", "scp-3001", "scp-4999", "scp-5031", "scp-6001", "scp-1287", "scp-1230", "scp-2420"],
    "mind": ["scp-055", "scp-2521", "scp-2316", "scp-2718", "scp-3002", "scp-3309", "scp-3519", "scp-3936", "scp-3125", "scp-4000", "scp-5000", "scp-5999"],
    "scifi": ["scp-093", "scp-2000", "scp-2624", "scp-2935", "scp-3001", "scp-3000", "scp-3200", "scp-4823", "scp-5000", "scp-6001", "scp-7000", "scp-7999"],
    "safe_gentle": ["scp-999", "scp-529", "scp-131", "scp-2295", "scp-348", "scp-111", "scp-5031", "scp-458", "scp-1230", "scp-2420", "scp-3338", "scp-3375"],
    "creatures": ["scp-999", "scp-529", "scp-131", "scp-111", "scp-682", "scp-939", "scp-5031", "scp-2295", "scp-3375", "scp-1762", "scp-1000", "scp-3199"],
    "medical": ["scp-500", "scp-049", "scp-008", "scp-217", "scp-610", "scp-1025", "scp-427", "scp-016", "scp-150", "scp-3199", "scp-2000", "scp-2295"],
    "food": ["scp-294", "scp-261", "scp-458", "scp-504", "scp-871", "scp-330", "scp-109", "scp-124", "scp-807", "scp-1689", "scp-348", "scp-426"],
    "keter_thaumiel": ["scp-682", "scp-2521", "scp-2317", "scp-106", "scp-3008", "scp-4999", "scp-2000", "scp-3000", "scp-3936", "scp-3309", "scp-2140", "scp-179"],
    "interactive": ["scp-2521", "scp-426", "scp-2316", "scp-3999", "scp-3002", "scp-3309", "scp-4000", "scp-2718", "scp-1875", "scp-5999", "scp-3125", "scp-2140"],
    "history": ["scp-140", "scp-1000", "scp-2000", "scp-186", "scp-1981", "scp-2217", "scp-3456", "scp-4000", "scp-093", "scp-1730", "scp-2935", "scp-2624"],
    "folklore": ["scp-4000", "scp-1000", "scp-3456", "scp-4666", "scp-2521", "scp-3000", "scp-2852", "scp-3998", "scp-1936", "scp-860", "scp-093", "scp-783"],
    "explained": ["scp-8900-ex", "scp-1841-ex", "scp-711-ex", "scp-4734-ex", "scp-2600-ex", "scp-3000-ex", "scp-1851-ex", "scp-001-ex", "scp-1548-ex", "scp-920-ex"],
}


def route_url(url: str) -> str:
    route_id = hashlib.sha256(url.encode("utf-8")).hexdigest()[:24]
    source = base64.urlsafe_b64encode(url.encode("utf-8")).decode("ascii").rstrip("=")
    return f"open/?id={route_id}&source={source}"


def is_excluded(article_id: str, tags: list[str]) -> bool:
    if article_id.startswith(EXCLUDED_ID_PREFIXES):
        return True
    for tag in tags:
        if tag.lower() in EXCLUDED_CATALOG_TAGS:
            return True
    return False


def detect_object_class(tags: list[str]) -> str | None:
    for tag in tags:
        mapped = OBJECT_CLASS_MAP.get(tag.lower())
        if mapped:
            return mapped
    return None


def load_manifest(branch: str, filename: str, kind: str) -> list[dict[str, Any]]:
    path = DATA_ROOT / branch / filename
    if not path.exists():
        return []
    payload = json.loads(path.read_text(encoding="utf-8"))
    metadata = payload.get("metadata", {})
    rows = []
    for entry in payload.get("entries", []):
        article_id = str(entry.get("i", "")).strip().lower()
        title = str(entry.get("t", "")).strip()
        url = str(entry.get("u", "")).strip()
        if not article_id or not title or not url.startswith(("http://", "https://")):
            continue
        if url.startswith("http://"):
            url = "https://" + url.removeprefix("http://")
        meta = metadata.get(article_id, {})
        tags = [str(value) for value in meta.get("g", []) if isinstance(value, str)]
        if is_excluded(article_id, tags):
            continue
        rows.append({
            "id": article_id,
            "title": title,
            "url": url,
            "openUrl": route_url(url),
            "kindKey": kind,
            "score": int(meta.get("os") or 0),
            "characters": int(meta.get("cc") or 0),
            "tags": tags[:8],
            "_all_tags": {t.lower() for t in tags},
            "objectClass": detect_object_class(tags),
            "createdAt": int(meta["ct"]) if meta.get("ct") is not None else None,
        })
    return rows


def ranked(rows: Iterable[dict[str, Any]]) -> list[dict[str, Any]]:
    return sorted(rows, key=lambda item: (item["score"], item.get("createdAt") or 0, item["id"]), reverse=True)


def unique(rows: Iterable[dict[str, Any]]) -> list[dict[str, Any]]:
    seen = set()
    result = []
    for row in rows:
        if row["id"] in seen:
            continue
        seen.add(row["id"])
        result.append(row)
    return result


def mix(*groups: list[dict[str, Any]]) -> list[dict[str, Any]]:
    output = []
    longest = max((len(group) for group in groups), default=0)
    for index in range(longest):
        for group in groups:
            if index < len(group):
                output.append(group[index])
    return unique(output)


def by_tags(rows: list[dict[str, Any]], tag_key: str, *, exclude_keys: tuple[str, ...] = ()) -> list[dict[str, Any]]:
    want = THEME_TAGS[tag_key]
    avoid: set[str] = set()
    for ek in exclude_keys:
        avoid |= THEME_TAGS[ek]
    matched = [
        row for row in rows
        if (row["_all_tags"] & want) and not (row["_all_tags"] & avoid)
    ]
    return ranked(matched)


def build_pools(branch: str) -> tuple[dict[str, list[dict[str, Any]]], dict[str, dict[str, Any]]]:
    native = ranked(load_manifest(branch, NATIVE_MANIFEST[branch], "native"))
    main_name = "manifest_scp-foundation.json" if branch == "en" else "manifest_scp-main.json"
    translations = ranked(load_manifest(branch, main_name, "native" if branch == "en" else "translation"))
    extras: dict[str, list[dict[str, Any]]] = {}
    for filename, kind in MANIFEST_KIND.items():
        extras.setdefault(kind, []).extend(load_manifest(branch, filename, kind))
    extras = {kind: ranked(unique(rows)) for kind, rows in extras.items()}

    all_rows = unique(native + translations + sum(extras.values(), []))
    by_id = {row["id"]: row for row in all_rows}
    popular = mix(native[:40], translations[:40])
    iconic = {
        key: [by_id[article_id] for article_id in ids if article_id in by_id]
        for key, ids in ICONIC.items()
    }
    fallback = popular + ranked(all_rows)

    horror_avoid = THEME_TAGS["horror"]
    safe_pool = ranked(
        row for row in all_rows
        if row.get("objectClass") == "safe" and not (row["_all_tags"] & horror_avoid)
    )
    keter_pool = ranked(row for row in all_rows if row.get("objectClass") == "keter")
    thaumiel_pool = ranked(row for row in all_rows if row.get("objectClass") == "thaumiel")
    scp001_pool = unique(
        extras.get("scp001", [])
        + ranked(row for row in all_rows if "proposal" in row["id"] or "001" in row["_all_tags"])
    )
    explained_pool = unique(
        extras.get("explained", [])
        + ranked(row for row in all_rows if row.get("objectClass") == "explained" or row["id"].endswith("-ex"))
    )

    # Interleave native + translation tag matches so local originals shine alongside classics
    def tagged_pool(tag_key: str, iconic_key: str | None = None) -> list[dict[str, Any]]:
        nat_hits = by_tags(native, tag_key)
        all_hits = by_tags(all_rows, tag_key)
        ico = iconic.get(iconic_key, []) if iconic_key else []
        return unique(mix(ico, nat_hits, all_hits))

    pools = {
        "starter": unique(iconic["starter"] + popular),
        "community": popular,
        "local": native,
        "local_more": native[12:] + native[:12],
        "horror": tagged_pool("horror", "horror"),
        "short": ranked(row for row in all_rows if 600 <= row["characters"] <= 6500),
        "long": ranked(row for row in all_rows if row["characters"] >= 16000),
        "emotional": unique(iconic["emotional"] + mix(native, translations)),
        "mind": tagged_pool("mind", "mind"),
        "scifi": tagged_pool("scifi", "scifi"),
        "tales": extras.get("tale", []),
        "world": mix(extras.get("canon", []), extras.get("goi", [])),
        "underread": ranked(row for row in all_rows if 4 <= row["score"] <= 45),
        "funny": unique(extras.get("joke", []) + tagged_pool("funny")),
        "history": tagged_pool("history", "history"),
        "folklore": tagged_pool("folklore", "folklore"),
        "interactive": tagged_pool("interactive", "interactive"),
        "campus": tagged_pool("campus"),
        "recent": extras.get("recent", []),
        "scp001": scp001_pool,
        "explained": unique(iconic["explained"] + explained_pool),
        "keter_thaumiel": unique(mix(iconic["keter_thaumiel"], thaumiel_pool, keter_pool)),
        "safe_gentle": unique(iconic["safe_gentle"] + safe_pool),
        "creatures": tagged_pool("creatures", "creatures"),
        "medical": tagged_pool("medical", "medical"),
        "food": tagged_pool("food", "food"),
    }

    for key, rows in pools.items():
        pools[key] = unique(rows + fallback)[:ITEMS_PER_THEME]
    return pools, by_id


def build_locale(locale: str, spec: dict[str, Any]) -> dict[str, Any]:
    pools, by_id = build_pools(spec["branch"])
    themes = []
    selected_ids = []
    for theme_id in spec["theme_order"]:
        label, title, description = THEME_COPY[locale][theme_id]
        article_ids = [row["id"] for row in pools[theme_id]]
        themes.append({
            "id": theme_id,
            "category": THEME_CATEGORIES[theme_id],
            "label": label,
            "title": title,
            "description": description or spec["choose_copy"],
            "articleIds": article_ids,
        })
        selected_ids.extend(article_ids)

    articles = []
    for article_id in dict.fromkeys(selected_ids):
        article = dict(by_id[article_id])
        article.pop("createdAt", None)
        article.pop("_all_tags", None)
        if article.get("objectClass") is None:
            article.pop("objectClass", None)
        articles.append(article)

    ui = {key: spec[key] for key in ["number_locale", "article_word", "error", "kind_labels"]}
    ui.update(READING_UI_EXTRAS[locale])

    categories = [
        {"id": cat_id, "label": cat_label}
        for cat_id, cat_label in CATEGORY_LABELS[locale]
    ]

    return {
        "schemaVersion": 2,
        "locale": locale,
        "updatedAt": date.today().isoformat(),
        "categories": categories,
        "references": [{"label": label, "url": url} for label, url in spec["references"]],
        "ui": ui,
        "themes": themes,
        "articles": articles,
    }


def main() -> None:
    for locale, spec in READING_LOCALES.items():
        if locale == "ja":
            continue
        payload = build_locale(locale, spec)
        target = ASSET_ROOT / f"recommendations-{locale.lower()}.json"
        target.write_text(json.dumps(payload, ensure_ascii=False, separators=(",", ":")) + "\n", encoding="utf-8")
        print(f"wrote {locale:7s}: {len(payload['themes'])} themes, {len(payload['articles'])} articles")


if __name__ == "__main__":
    main()
