"""Integrity and 4.5.3 data-protection tests for the taste-based SCP picker assets and pages."""
from __future__ import annotations

import json
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
LOCALES = [
    "en", "ja", "fr", "ru", "ko", "es", "pl", "cs", "de",
    "it", "pt-br", "th", "vi", "zh-hans", "zh-hant", "tr", "id",
]
FORBIDDEN_TOP_KEYS = {"labelWeights", "tagWeights", "entries", "sealed", "keys", "profileTable"}
FORBIDDEN_ARTICLE_KEYS = {"labelWeights", "tagWeights", "profile", "codes", "vector", "raw"}


class TasteIndexTests(unittest.TestCase):
    def test_all_17_taste_indices_exist_and_contain_no_raw_profile_data(self):
        for loc in LOCALES:
            path = ROOT / "assets" / f"taste-{loc}.json"
            self.assertTrue(path.exists(), f"Missing {path.name}")
            data = json.loads(path.read_text(encoding="utf-8"))

            self.assertFalse(FORBIDDEN_TOP_KEYS & set(data.keys()), f"Forbidden top-level key in {path.name}")
            self.assertEqual(data.get("locale"), loc)
            seeds = data.get("seeds") or []
            elements = data.get("elements") or {}
            articles = data.get("articles") or {}

            self.assertGreaterEqual(len(seeds), 100, f"Too few seeds in {path.name}")
            self.assertGreaterEqual(len(elements), 20, f"Too few element buckets in {path.name}")
            self.assertGreaterEqual(len(articles), 150, f"Too few referenced articles in {path.name}")

            # Every referenced seed & near ID must resolve in articles
            for seed in seeds:
                self.assertIn(seed["id"], articles, f"Seed {seed['id']} missing from articles in {path.name}")
                for nid in seed.get("near") or []:
                    self.assertIn(nid, articles, f"Near {nid} missing from articles in {path.name}")

            # No raw profile vectors or adult entries leak into public articles
            for aid, art in articles.items():
                self.assertFalse(FORBIDDEN_ARTICLE_KEYS & set(art.keys()), f"Forbidden article key in {path.name}:{aid}")
                tags_lower = {str(t).lower() for t in (art.get("tags") or [])}
                self.assertNotIn("adult", tags_lower, f"Adult article leaked in {path.name}:{aid}")

    def test_all_17_recommend_pages_use_taste_catalog_and_not_legacy_quiz_copy(self):
        for loc in LOCALES:
            page = ROOT / ("recommend.html" if loc == "en" else f"recommend-{loc}.html")
            self.assertTrue(page.exists(), f"Missing {page.name}")
            html = page.read_text(encoding="utf-8")
            self.assertIn(f'data-taste-catalog="assets/taste-{loc}.json"', html)
            self.assertNotIn("16,900本以上", html)
            self.assertNotIn("3-QUESTION SCP PICKER", html)
            self.assertNotIn("3問でおすすめSCP診断", html)


if __name__ == "__main__":
    unittest.main()
