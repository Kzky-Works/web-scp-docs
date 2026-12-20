import json
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
LOCALES = [
    "en", "ja", "fr", "ru", "ko", "es", "pl", "cs", "de", "it", "pt-br",
    "th", "vi", "zh-hans", "zh-hant", "tr", "id",
]


class RecommendationListTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.recommendations = json.loads(
            (ROOT / "assets" / "recommendations-ja.json").read_text(encoding="utf-8")
        )
        catalog = json.loads(
            (ROOT / "assets" / "discovery-ja.json").read_text(encoding="utf-8")
        )
        cls.catalog_by_id = {article["id"]: article for article in catalog["articles"]}
        cls.catalog_ids = set(cls.catalog_by_id)

    def test_has_at_least_twenty_four_distinct_themes_with_categories_and_notes(self):
        themes = self.recommendations["themes"]
        categories = {c["id"] for c in self.recommendations.get("categories", [])}
        reasons = self.recommendations.get("articleReasons", {})
        self.assertGreaterEqual(len(themes), 24)
        self.assertTrue({"all", "entry", "mood", "world", "motif"}.issubset(categories))
        self.assertEqual(len({theme["id"] for theme in themes}), len(themes))
        self.assertEqual(len({theme["label"] for theme in themes}), len(themes))
        for theme in themes:
            with self.subTest(theme=theme["id"]):
                self.assertIn(theme.get("category"), categories - {"all"})
                notes = theme.get("articleNotes", {})
                for aid in theme["articleIds"]:
                    reason = (notes.get(aid) or {}).get("reason") or reasons.get(aid) or ""
                    self.assertTrue(reason.strip(), f"missing editorial reason for {aid} in {theme['id']}")

    def test_each_theme_has_ten_to_twenty_catalog_articles(self):
        for theme in self.recommendations["themes"]:
            with self.subTest(theme=theme["id"]):
                article_ids = theme["articleIds"]
                self.assertGreaterEqual(len(article_ids), 10)
                self.assertLessEqual(len(article_ids), 20)
                self.assertEqual(len(article_ids), len(set(article_ids)))
                self.assertEqual(
                    [article_id for article_id in article_ids if article_id not in self.catalog_ids],
                    [],
                )
                for article_id in article_ids:
                    article = self.catalog_by_id[article_id]
                    self.assertTrue(article["url"].startswith("https://"))
                    self.assertTrue(article["openUrl"].startswith("open/?"))

    def test_new_food_theme_has_reviewed_nonduplicated_articles(self):
        theme = next(t for t in self.recommendations["themes"] if t["id"] == "food-and-drink")
        existing = {i for t in self.recommendations["themes"] if t["id"] != theme["id"] for i in t["articleIds"]}
        self.assertEqual(len(theme["articleIds"]), 10)
        self.assertFalse(existing.intersection(theme["articleIds"]))
        for article_id in theme["articleIds"]:
            note = theme["articleNotes"][article_id]
            self.assertTrue(note["reason"])
            self.assertTrue(note["author"])
            self.assertEqual(note["originalUrl"], f"https://scp-wiki.wikidot.com/{article_id}")
            self.assertEqual(note["license"], "CC BY-SA 3.0")

    def test_recommendation_sources_are_named_https_links(self):
        references = self.recommendations["references"]
        self.assertGreaterEqual(len(references), 3)
        for reference in references:
            with self.subTest(reference=reference["label"]):
                self.assertTrue(reference["label"].strip())
                self.assertTrue(reference["url"].startswith("https://"))

    def test_lists_have_an_independent_page(self):
        html = (ROOT / "reading-ja.html").read_text(encoding="utf-8")
        self.assertIn('id="reading-theme-list"', html)
        self.assertIn('id="reading-list-panel"', html)
        self.assertIn('id="reading-list-total"', html)
        self.assertIn('src="assets/reading-lists.js"', html)

    def test_search_and_home_only_show_prominent_list_entry(self):
        discover = (ROOT / "discover-ja.html").read_text(encoding="utf-8")
        home = (ROOT / "index-ja.html").read_text(encoding="utf-8")
        self.assertNotIn('id="reading-theme-list"', discover)
        self.assertIn('class="home-route-entry" href="reading-ja.html"', discover)
        self.assertLess(discover.index('href="reading-ja.html"'), discover.index('class="discovery-console search-console"'))
        self.assertIn('class="v3-tool" href="reading-ja.html"', home)

    def test_detailed_search_and_theme_reading_have_equal_weight(self):
        for filename in ["discover-ja.html"]:
            with self.subTest(filename=filename):
                html = (ROOT / filename).read_text(encoding="utf-8")
                self.assertEqual(html.count('class="home-route-entry"'), 2)
                self.assertIn("条件を指定して詳しく探す", html)
                self.assertIn("テーマで読む", html)

    def test_japanese_generator_preserves_the_home_entry(self):
        source = (ROOT / "scripts" / "generate_pages.py").read_text(encoding="utf-8")
        self.assertIn('class="home-route-entry" href="reading-ja.html"', source)


class LocalizedRecommendationListTests(unittest.TestCase):
    def test_every_locale_has_an_independent_page_and_entry(self):
        for locale in LOCALES:
            suffix = "" if locale == "en" else f"-{locale}"
            reading = ROOT / f"reading{suffix}.html"
            index = ROOT / ("index.html" if locale == "en" else f"index-{locale}.html")
            with self.subTest(locale=locale):
                self.assertTrue(reading.exists())
                reading_html = reading.read_text(encoding="utf-8")
                self.assertIn('id="reading-category-bar"', reading_html)
                self.assertIn('id="reading-theme-list"', reading_html)
                self.assertIn('class="reading-share-btn"', reading_html)
                self.assertIn(f'data-reading-assets="{locale}"', reading_html)
                self.assertIn(f'href="reading{suffix}.html"', index.read_text(encoding="utf-8"))

    def test_every_non_japanese_locale_has_sixteen_curated_themes_without_adult_entries(self):
        signatures = set()
        excluded_tags = {"adult", "_adult", "成人内容", "成人內容", "r-18", "nsfw", "削除通知"}
        for locale in [value for value in LOCALES if value != "ja"]:
            with self.subTest(locale=locale):
                payload = json.loads((ROOT / "assets" / f"recommendations-{locale}.json").read_text(encoding="utf-8"))
                themes = payload["themes"]
                categories = {c["id"] for c in payload.get("categories", [])}
                article_ids = {article["id"] for article in payload["articles"]}
                self.assertEqual(len(themes), 16)
                self.assertTrue({"all", "entry", "mood", "world", "motif"}.issubset(categories))
                self.assertGreaterEqual(len(payload["references"]), 3)
                for article in payload["articles"]:
                    self.assertFalse(article["id"].startswith(("adult:", "fragment:")))
                    self.assertFalse(any(t.lower() in excluded_tags for t in article.get("tags", [])))
                for theme in themes:
                    self.assertIn(theme.get("category"), categories - {"all"})
                    self.assertGreaterEqual(len(theme["articleIds"]), 10)
                    self.assertLessEqual(len(theme["articleIds"]), 20)
                    self.assertEqual(len(theme["articleIds"]), len(set(theme["articleIds"])))
                    self.assertTrue(set(theme["articleIds"]).issubset(article_ids))
                    self.assertTrue(theme["label"].strip())
                    self.assertTrue(theme["description"].strip())
                signatures.add(tuple(theme["id"] for theme in themes))
        self.assertGreaterEqual(len(signatures), 10)


if __name__ == "__main__":
    unittest.main()
