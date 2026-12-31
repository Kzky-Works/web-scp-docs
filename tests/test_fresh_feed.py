import json
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LOCALES = [
    "en", "ja", "fr", "ru", "ko", "es", "pl",
    "cs", "de", "it", "pt-BR", "th", "vi", "zh-Hans", "zh-Hant", "tr", "id",
]


class FreshFeedTests(unittest.TestCase):
    def test_fresh_feed_json_covers_all_17_locales_cleanly(self) -> None:
        doc = json.loads((ROOT / "assets" / "fresh-feed.json").read_text(encoding="utf-8"))
        self.assertEqual(set(doc["locales"]), set(LOCALES))
        for locale in LOCALES:
            data = doc["locales"][locale]
            with self.subTest(locale=locale):
                self.assertEqual(len(data["new"]), 6)
                self.assertEqual(set(data["newByBranch"]), {"local", "en_main", "other"})
                for branch_key in ("local", "en_main", "other"):
                    self.assertGreaterEqual(len(data["newByBranch"][branch_key]), 6)
                self.assertEqual(len(data["trending"]), 6)
                self.assertEqual(len(data["daily"]), 3)
                for bucket in ("new", "trending", "daily"):
                    for item in data[bucket]:
                        self.assertTrue(item["url"].startswith("https://"))
                        self.assertTrue(item["openUrl"].startswith("open/?"))
                        self.assertNotIn(":", item["id"])
                        self.assertNotIn("削除通知", item.get("tags", []))

    def test_every_home_page_embeds_three_tab_fresh_feed(self) -> None:
        for locale in LOCALES:
            suffix = "" if locale == "en" else f"-{locale.lower()}"
            page = ROOT / f"index{suffix}.html"
            html = page.read_text(encoding="utf-8")
            with self.subTest(page=page.name):
                self.assertIn('class="fresh-feed-section"', html)
                self.assertIn('id="fresh-tab-new"', html)
                self.assertIn('id="fresh-tab-trending"', html)
                self.assertIn('id="fresh-tab-daily"', html)
                self.assertIn('id="fresh-branch-select"', html)
                self.assertIn('id="fresh-branch-panel-local"', html)
                self.assertIn('id="fresh-branch-panel-en"', html)
                self.assertIn('id="fresh-branch-panel-other"', html)
                self.assertIn('<script src="assets/fresh-feed.js" defer></script>', html)
                self.assertGreaterEqual(html.count('class="art-row fresh-row'), 20)

    def test_rss_feeds_are_valid_xml_and_linked(self) -> None:
        for rss_name, page_name in [("feed.xml", "index.html"), ("feed-ja.xml", "index-ja.html")]:
            with self.subTest(rss=rss_name):
                tree = ET.fromstring((ROOT / rss_name).read_text(encoding="utf-8"))
                items = tree.findall("./channel/item")
                self.assertGreaterEqual(len(items), 9)
                html = (ROOT / page_name).read_text(encoding="utf-8")
                self.assertIn(f'type="application/rss+xml"', html)
                self.assertIn(rss_name, html)


if __name__ == "__main__":
    unittest.main()
