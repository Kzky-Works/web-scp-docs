#!/usr/bin/env python3
"""Build safe, pre-aggregated assets/taste-<locale>.json indexes for all 17 locales.

Reads the sealed global article profile locally via app-scp-docs's seal_global_data
helper (developer Mac only — NEVER copies keys, raw profile vectors, numeric label
codes, or weights into web-scp-docs, strictly honoring PIPELINE_ja.md 4.5.3).

Outputs ONLY:
  - seeds: top ~200 recognizable readable SCPs -> top 8 semantically closest IDs (4.5.2 MMR)
  - elements: semantic content chips (fear, aftertaste, mood, theme, format, reading, standing)
    -> top matching readable IDs (never raw 14-axis profiles)
  - articles: standard public metadata for the referenced IDs only
"""
from __future__ import annotations

import base64
import hashlib
import html
import json
import math
import re
import subprocess
import sys
from collections import defaultdict
from datetime import date
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
PROJECT_ROOT = ROOT.parent
DATA_ROOT = PROJECT_ROOT / "data-scp-docs" / "list"
PIPELINE_ROOT = PROJECT_ROOT / "app-scp-docs" / "DataPipeline"
ASSET_ROOT = ROOT / "assets"

from build_reading_catalogs import (  # noqa: E402
    EXCLUDED_CATALOG_TAGS,
    EXCLUDED_ID_PREFIXES,
    detect_object_class,
    is_excluded,
    route_url,
)

LOCALE_BRANCH = {
    "en": ("en", "manifest_scp-foundation.json", "manifest_scp-international.json"),
    "ja": ("jp", "manifest_scp-jp.json", "manifest_scp-main.json"),
    "fr": ("fr", "manifest_scp-fr.json", "manifest_scp-main.json"),
    "ru": ("ru", "manifest_scp-ru.json", "manifest_scp-main.json"),
    "ko": ("ko", "manifest_scp-ko.json", "manifest_scp-main.json"),
    "es": ("es", "manifest_scp-es.json", "manifest_scp-main.json"),
    "pl": ("pl", "manifest_scp-pl.json", "manifest_scp-main.json"),
    "cs": ("cs", "manifest_scp-cs.json", "manifest_scp-main.json"),
    "de": ("de", "manifest_scp-de.json", "manifest_scp-main.json"),
    "it": ("it", "manifest_scp-it.json", "manifest_scp-main.json"),
    "pt-br": ("pt", "manifest_scp-pt.json", "manifest_scp-main.json"),
    "th": ("th", "manifest_scp-th.json", "manifest_scp-main.json"),
    "vi": ("vn", "manifest_scp-vn.json", "manifest_scp-main.json"),
    "zh-hans": ("cn", "manifest_scp-cn.json", "manifest_scp-main.json"),
    "zh-hant": ("zh-tr", "manifest_scp-zh-tr.json", "manifest_scp-main.json"),
    "tr": ("tr", "manifest_scp-tr.json", "manifest_scp-main.json"),
    "id": ("id", "manifest_scp-id.json", "manifest_scp-main.json"),
}

CJK_LOCALES = {"ja", "ko", "zh-hans", "zh-hant"}

# Matches DiscoveryElement.swift semantic rules (numeric codes are used ONLY during local build, never exported)
LABEL_ELEMENTS: dict[str, set[int]] = {
    "fear.none": {101},
    "fear.slight": {102},
    "fear.scary": {103, 104},
    "fear.psychological": {203},
    "fear.body": {202, 205},
    "aftertaste.warm": {302},
    "aftertaste.refreshing": {301},
    "aftertaste.bittersweet": {303},
    "aftertaste.thought": {304},
    "aftertaste.hopeless": {305, 306},
    "aftertaste.twist": {501},
    "mood.heartwarming": {407},
    "mood.humorous": {405},
    "mood.melancholic": {404},
    "mood.whimsical": {406},
    "mood.absurd": {408},
    "mood.dark": {403},
    "theme.time": {701},
    "theme.space": {702},
    "theme.memory": {703},
    "theme.reality": {705},
    "theme.cosmos": {720},
    "theme.machine": {708},
    "theme.animals": {717},
    "theme.family": {711},
    "theme.food": {716},
    "theme.legend": {722},
    "theme.myth": {721},
    "format.exploration": {1302},
    "format.interview": {1303},
    "format.experiment": {1304},
    "format.unusual": {1308, 1309},
    "reading.easy": {1401},
}

FEATURED_SEEDS_PREF = {
    "ja": ["scp-173", "scp-040-jp", "scp-3001", "scp-999", "scp-5000", "scp-2521", "scp-087", "scp-1762"],
    "en": ["scp-173", "scp-3001", "scp-5000", "scp-999", "scp-087", "scp-093", "scp-1762", "scp-3008"],
    "ko": ["scp-779-ko", "scp-173", "scp-3001", "scp-999", "scp-5000", "scp-087", "scp-1762", "scp-3008"],
    "zh-hans": ["scp-cn-2000", "scp-cn-1109", "scp-173", "scp-3001", "scp-999", "scp-5000", "scp-087", "scp-1762"],
    "zh-hant": ["scp-173", "scp-3001", "scp-999", "scp-5000", "scp-087", "scp-1762", "scp-3008", "scp-093"],
}

MAX_SEEDS = 180
NEAR_PER_SEED = 8
MAX_PER_ELEMENT = 140
DIVERSITY_PENALTY = 0.25


def _load_profile_table() -> dict[str, Any]:
    sealed_path = DATA_ROOT / "en" / "article_profile_global.sealed.json"
    keys_path = PIPELINE_ROOT / "config" / "global_data_keys.json"
    # Unseal strictly in memory using Node's built-in crypto+zlib (never writes raw table or keys to web-scp-docs)
    node_code = r"""
const fs = require('fs');
const crypto = require('crypto');
const zlib = require('zlib');
const [sealedPath, keysPath] = process.argv.slice(1);
const env = JSON.parse(fs.readFileSync(sealedPath, 'utf8'));
const keys = JSON.parse(fs.readFileSync(keysPath, 'utf8'));
const key = Buffer.from(keys.keys[String(env.keyVersion)], 'base64');
const box = Buffer.from(env.sealed, 'base64');
const nonce = box.subarray(0, 12);
const tag = box.subarray(box.length - 16);
const ciphertext = box.subarray(12, box.length - 16);
const dec = crypto.createDecipheriv('aes-256-gcm', key, nonce);
dec.setAAD(Buffer.from('article_profile_global.json'));
dec.setAuthTag(tag);
const packed = Buffer.concat([dec.update(ciphertext), dec.final()]);
process.stdout.write(zlib.inflateRawSync(packed));
"""
    res = subprocess.run(
        ["node", "-e", node_code, str(sealed_path), str(keys_path)],
        check=True,
        capture_output=True,
    )
    return json.loads(res.stdout.decode("utf-8"))


def _build_vectors(table: dict[str, Any]) -> tuple[dict[str, dict[int, float]], dict[str, dict[int, float]]]:
    """Precompute unit-normalized label & tag vectors per PIPELINE_ja.md 4.5.2."""
    label_weights = {int(k): float(v) for k, v in table["labelWeights"].items()}
    tag_weights = [float(v) for v in table["tagWeights"]]
    label_vecs: dict[str, dict[int, float]] = {}
    tag_vecs: dict[str, dict[int, float]] = {}

    for key, row in table["entries"].items():
        codes, tag_ids = row[0], row[1]
        # 4.5.2: 2nd+ code in same field gets * 0.75
        seen_fields: set[int] = set()
        lv: dict[int, float] = {}
        for code in codes:
            w = label_weights.get(code)
            if not w:
                continue
            field = code // 100
            if field in seen_fields:
                w *= 0.75
            else:
                seen_fields.add(field)
            lv[code] = w
        lnorm = math.sqrt(sum(v * v for v in lv.values()))
        if lnorm > 0:
            label_vecs[key] = {c: v / lnorm for c, v in lv.items()}
        else:
            label_vecs[key] = {}

        tv = {tid: tag_weights[tid] for tid in tag_ids if 0 <= tid < len(tag_weights) and tag_weights[tid] > 0}
        tnorm = math.sqrt(sum(v * v for v in tv.values()))
        if tnorm > 0:
            tag_vecs[key] = {t: v / tnorm for t, v in tv.items()}
        else:
            tag_vecs[key] = {}

    return label_vecs, tag_vecs


def _dot(a: dict[int, float], b: dict[int, float]) -> float:
    if not a or not b:
        return 0.0
    if len(a) > len(b):
        a, b = b, a
    return sum(v * b[k] for k, v in a.items() if k in b)


def _closeness(ka: str, kb: str, lvecs: dict[str, dict[int, float]], tvecs: dict[str, dict[int, float]]) -> float:
    return 0.4 * _dot(lvecs.get(ka, {}), lvecs.get(kb, {})) + 0.6 * _dot(tvecs.get(ka, {}), tvecs.get(kb, {}))


def _load_branch_readable_reports(locale: str) -> list[dict[str, Any]]:
    branch, native_file, secondary_file = LOCALE_BRANCH[locale]
    files = [
        (native_file, f"SCP-{branch.upper()}" if branch != "en" else "SCP"),
        (secondary_file, "翻訳SCP" if locale == "ja" else "SCP"),
        ("manifest_scp-int.json", "SCP-INT"),
    ]
    seen_ids: set[str] = set()
    rows: list[dict[str, Any]] = []
    for filename, kind_label in files:
        fpath = DATA_ROOT / branch / filename
        if not fpath.is_file():
            continue
        payload = json.loads(fpath.read_text(encoding="utf-8"))
        metadata = payload.get("metadata", {})
        for entry in payload.get("entries", []):
            aid = str(entry.get("i", "")).strip().lower()
            title = str(entry.get("t", "")).strip()
            url = str(entry.get("u", "")).strip()
            if not aid or not title or not url.startswith(("http://", "https://")) or aid in seen_ids:
                continue
            if url.startswith("http://"):
                url = "https://" + url.removeprefix("http://")
            meta = metadata.get(aid, {})
            tags = [str(t) for t in meta.get("g", []) if isinstance(t, str)]
            if is_excluded(aid, tags):
                continue
            orig_branch = str(meta.get("r") or branch).strip().lower()
            raw_img = str(meta.get("img") or "").strip()
            if raw_img.startswith("http://"):
                raw_img = "https://" + raw_img.removeprefix("http://")
            if not raw_img.startswith("https://") or raw_img.split("?", 1)[0].lower().endswith("/local--files/nav:side/blank.png"):
                raw_img = ""
            raw_desc = re.sub(r"\s+", " ", html.unescape(str(meta.get("desc") or ""))).strip()
            if len(raw_desc) > 120:
                raw_desc = raw_desc[:119].rstrip() + "…"
            seen_ids.add(aid)
            rows.append({
                "id": aid,
                "origKey": f"{orig_branch}:{aid}",
                "isNative": orig_branch == branch,
                "title": title,
                "url": url,
                "openUrl": route_url(url),
                "kind": kind_label,
                "objectClass": detect_object_class(tags),
                "characters": int(meta.get("cc") or 0),
                "score": int(meta.get("os") or 0),
                "tags": [t for t in tags if not t.startswith("_") and len(t) <= 24][:4],
                "img": raw_img or None,
                "desc": raw_desc or None,
            })
    return rows


def _load_ja_reasons() -> dict[str, str]:
    path = ASSET_ROOT / "recommendations-ja.json"
    if not path.is_file():
        return {}
    rec = json.loads(path.read_text(encoding="utf-8"))
    out = {k.lower(): str(v) for k, v in (rec.get("articleReasons") or {}).items() if v}
    for theme in rec.get("themes") or []:
        for aid, note in (theme.get("articleNotes") or {}).items():
            if isinstance(note, dict) and note.get("reason"):
                out[aid.lower()] = str(note["reason"])
    return out


def _build_locale_taste(
    locale: str,
    entries: dict[str, Any],
    lvecs: dict[str, dict[int, float]],
    tvecs: dict[str, dict[int, float]],
    ja_reasons: dict[str, str],
    total_global_reports: int,
) -> dict[str, Any]:
    rows = _load_branch_readable_reports(locale)
    # Keep only articles with a verified profile entry, non-negative score, and not requires_prior
    matched: list[dict[str, Any]] = []
    for r in rows:
        prow = entries.get(r["origKey"])
        if not prow:
            continue
        if r["score"] < 0 or prow[3] == 1:
            continue
        r["_codes"] = set(prow[0])
        r["_rank"] = int(prow[2])
        matched.append(r)

    by_id = {r["id"]: r for r in matched}
    # Inverted index for fast candidate retrieval during seed nearness search
    by_code: dict[int, list[dict[str, Any]]] = defaultdict(list)
    by_tag_idx: dict[int, list[dict[str, Any]]] = defaultdict(list)
    for r in matched:
        for c in r["_codes"]:
            by_code[c].append(r)
        for tid in entries[r["origKey"]][1]:
            by_tag_idx[tid].append(r)

    # Pick recognizable seeds: featured first, then blend of native top + translation top
    featured_pref = FEATURED_SEEDS_PREF.get(locale, FEATURED_SEEDS_PREF["en"])
    featured_ids = [sid for sid in featured_pref if sid in by_id][:8]
    native_ranked = sorted([r for r in matched if r["isNative"]], key=lambda r: (r["score"], r["_rank"], r["id"]), reverse=True)
    all_ranked = sorted(matched, key=lambda r: (r["score"], r["_rank"], r["id"]), reverse=True)

    seed_rows: list[dict[str, Any]] = []
    seen_seeds: set[str] = set()
    for sid in featured_ids:
        seen_seeds.add(sid)
        seed_rows.append(by_id[sid])
    # Mix local originals and global classics cleanly
    for group in (native_ranked[:60], all_ranked[:MAX_SEEDS * 2]):
        for r in group:
            if len(seed_rows) >= MAX_SEEDS:
                break
            if r["id"] not in seen_seeds:
                seen_seeds.add(r["id"])
                seed_rows.append(r)

    # Compute top 8 near picks per seed using 4.5.2 closeness + MMR diversity penalty (0.25)
    seeds_out: list[dict[str, Any]] = []
    referenced_ids: set[str] = set()

    for seed in seed_rows:
        sk = seed["origKey"]
        # Gather candidate pool sharing at least one tag or rare label (fast & exact)
        cand_map: dict[str, dict[str, Any]] = {}
        for tid in entries[sk][1]:
            for cand in by_tag_idx[tid]:
                if cand["id"] != seed["id"]:
                    cand_map[cand["id"]] = cand
        if len(cand_map) < 80:
            for c in seed["_codes"]:
                if c >= 300:  # skip very broad fear_level/none buckets
                    for cand in by_code[c]:
                        if cand["id"] != seed["id"]:
                            cand_map[cand["id"]] = cand

        scored = []
        for cand in cand_map.values():
            sim = _closeness(sk, cand["origKey"], lvecs, tvecs)
            if sim <= 0.05:
                continue
            scored.append((sim + 0.08 * (cand["_rank"] / 100.0), sim, cand))
        scored.sort(key=lambda x: (x[0], x[2]["score"], x[2]["id"]), reverse=True)
        pool = scored[:120]

        chosen: list[dict[str, Any]] = []
        max_to_chosen = [0.0] * len(pool)
        while len(chosen) < NEAR_PER_SEED and pool:
            best_idx = max(range(len(pool)), key=lambda i: pool[i][0] - DIVERSITY_PENALTY * max_to_chosen[i])
            _, _, pick = pool.pop(best_idx)
            max_to_chosen.pop(best_idx)
            chosen.append(pick)
            pk = pick["origKey"]
            for i in range(len(pool)):
                c = _closeness(pk, pool[i][2]["origKey"], lvecs, tvecs)
                if c > max_to_chosen[i]:
                    max_to_chosen[i] = c

        if len(chosen) < 3:
            continue
        near_ids = [c["id"] for c in chosen]
        seeds_out.append({"id": seed["id"], "near": near_ids})
        referenced_ids.add(seed["id"])
        referenced_ids.update(near_ids)

    # Pre-aggregate top readable IDs for each semantic element (no raw codes exported)
    is_cjk = locale in CJK_LOCALES
    short_max = 4500 if is_cjk else 8000
    med_max = 12000 if is_cjk else 20000

    elements_out: dict[str, list[str]] = {}
    for elem_id, code_set in LABEL_ELEMENTS.items():
        hits = [r for r in matched if r["_codes"] & code_set]
        hits.sort(key=lambda r: (r["_rank"], r["score"], r["id"]), reverse=True)
        ids = [r["id"] for r in hits[:MAX_PER_ELEMENT]]
        elements_out[elem_id] = ids
        referenced_ids.update(ids)

    # Reading length buckets
    length_rules = {
        "reading.short": lambda r: 0 < r["characters"] <= short_max,
        "reading.medium": lambda r: short_max < r["characters"] <= med_max,
        "reading.long": lambda r: r["characters"] > med_max,
    }
    for elem_id, pred in length_rules.items():
        hits = [r for r in matched if pred(r)]
        hits.sort(key=lambda r: (r["_rank"], r["score"], r["id"]), reverse=True)
        ids = [r["id"] for r in hits[:MAX_PER_ELEMENT]]
        elements_out[elem_id] = ids
        referenced_ids.update(ids)

    # Standing buckets (exact DiscoveryElement.swift ranges: classic 90..100, hidden 50..84)
    standing_rules = {
        "standing.classic": lambda r: r["_rank"] >= 90,
        "standing.hidden": lambda r: 50 <= r["_rank"] < 85,
    }
    for elem_id, pred in standing_rules.items():
        hits = [r for r in matched if pred(r)]
        hits.sort(key=lambda r: (r["score"], r["_rank"], r["id"]), reverse=True)
        ids = [r["id"] for r in hits[:MAX_PER_ELEMENT]]
        elements_out[elem_id] = ids
        referenced_ids.update(ids)

    # Build compact public article metadata map for referenced IDs only
    articles_out: dict[str, dict[str, Any]] = {}
    for aid in sorted(referenced_ids):
        r = by_id.get(aid)
        if not r:
            continue
        rec: dict[str, Any] = {
            "id": r["id"],
            "title": r["title"],
            "url": r["url"],
            "openUrl": r["openUrl"],
            "kind": r["kind"],
            "characters": r["characters"],
            "score": r["score"],
            "tags": r["tags"],
        }
        if r["objectClass"]:
            rec["objectClass"] = r["objectClass"]
        if r.get("img"):
            rec["img"] = r["img"]
        if r.get("desc"):
            rec["desc"] = r["desc"]
        if locale == "ja" and r["id"] in ja_reasons:
            rec["reason"] = ja_reasons[r["id"]]
        articles_out[aid] = rec

    featured_final = [s["id"] for s in seeds_out[:8]]
    return {
        "schemaVersion": 1,
        "locale": locale,
        "updatedAt": date.today().isoformat(),
        "totalGlobalReports": total_global_reports,
        "featuredSeeds": featured_final,
        "seeds": seeds_out,
        "elements": elements_out,
        "articles": articles_out,
    }


def main() -> None:
    table = _load_profile_table()
    entries = table["entries"]
    total_global = len(entries)
    print(f"Loaded sealed article profile locally: {total_global:,} global reports")
    lvecs, tvecs = _build_vectors(table)
    ja_reasons = _load_ja_reasons()

    for locale in LOCALE_BRANCH:
        payload = _build_locale_taste(locale, entries, lvecs, tvecs, ja_reasons, total_global)
        out_path = ASSET_ROOT / f"taste-{locale}.json"
        out_path.write_text(json.dumps(payload, ensure_ascii=False, separators=(",", ":")) + "\n", encoding="utf-8")
        kb = out_path.stat().st_size / 1024
        print(
            f"wrote {out_path.name:20s}: {len(payload['seeds']):3d} seeds, "
            f"{len(payload['articles']):4d} articles ({kb:5.1f} KB)"
        )


if __name__ == "__main__":
    main()
