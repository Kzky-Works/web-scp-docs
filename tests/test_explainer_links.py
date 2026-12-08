import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class ExplainerLinksTests(unittest.TestCase):
    def test_explainer_index_has_only_verified_direct_urls(self) -> None:
        doc = json.loads((ROOT / "assets" / "explainer-index.json").read_text(encoding="utf-8"))
        entries = doc["entries"]
        self.assertGreaterEqual(len(entries), 2000)
        self.assertIn("aniwota", entries["scp-173"])
        self.assertIn("pixiv", entries["scp-173"])
        self.assertIn("namuwiki", entries["scp-173"])
        self.assertIn("moegirl", entries["scp-173"])
        self.assertIn("aniwota", entries["scp-040-jp"])
        self.assertIn("pixiv", entries["scp-040-jp"])
        self.assertIn("scpdeclassified", entries["scp-3001"])
        self.assertIn("yt_exploring", entries["scp-3001"])
        self.assertIn("yt_404studio", entries["scp-3001"])
        self.assertIn("yt_volgun", entries["scp-093"])
        self.assertIn("yt_de_official", entries["scp-001"])
        self.assertIn("yt_it_ferdinand", entries["scp-001"])
        self.assertIn("yt_fr_archives", entries["scp-001"])
        self.assertIn("yt_ru_protocols", entries["scp-001"])
        self.assertIn("yt_pl_piofli", entries["scp-001"])

        for aid, record in entries.items():
            for source, value in record.items():
                urls = [item["url"] for item in value] if source == "curated" else [value]
                for url in urls:
                    self.assertTrue(url.startswith("https://"), f"{aid}:{source}")
                    self.assertNotIn("/search?", url, f"search URL forbidden: {aid}:{source}:{url}")
                    self.assertNotIn("dic.nicovideo.jp/s/", url, f"search URL forbidden: {aid}:{source}:{url}")

    def test_no_search_explainer_urls_in_pages_or_helper(self) -> None:
        forbidden = (
            "aniwotawiki/search?keyword=",
            "dic.pixiv.net/search?query=",
            "dic.nicovideo.jp/s/",
            "r/SCPDeclassified/search/",
            "@TheExploringSeries/search?query=",
        )
        for path in [
            ROOT / "assets" / "explainer-links.js",
            ROOT / "index-ja.html",
            ROOT / "index.html",
            ROOT / "links-ja.html",
            ROOT / "links.html",
        ]:
            text = path.read_text(encoding="utf-8")
            with self.subTest(path=path.name):
                for needle in forbidden:
                    self.assertNotIn(needle, text)

    def test_links_directory_pages_exist_with_sidebar_adsense_and_lookup(self) -> None:
        for filename, expected_markers in [
            (
                "links-ja.html",
                [
                    'class="layout-wide has-sidebar"',
                    'id="explainer-lookup-form"',
                    'src="assets/explainer-links.js"',
                    "w.atwiki.jp/aniwotawiki/pages/28674.html",
                    "dic.pixiv.net/a/SCP%E8%B2%A1%E5%9B%A3",
                    "dic.nicovideo.jp/a/SCP+Foundation",
                    "reddit.com/r/SCPDeclassified/",
                    "youtube.com/@TheExploringSeries",
                    "youtube.com/@404studio_scp",
                    "youtube.com/@SallySCP",
                    "namu.wiki/w/SCP",
                    "zh.moegirl.org.cn/SCP",
                    "links-submit-box",
                    'data-ad-slot="8208148022"',
                ],
            ),
            (
                "links.html",
                [
                    'class="layout-wide has-sidebar"',
                    'id="explainer-lookup-form"',
                    'src="assets/explainer-links.js"',
                    "reddit.com/r/SCPDeclassified/",
                    "youtube.com/@TheExploringSeries",
                    "youtube.com/@TheVolgun",
                    "namu.wiki/w/SCP",
                    "zh.moegirl.org.cn/SCP",
                    "links-submit-box",
                    "scp-wiki.wikidot.com/guide-for-newcomers",
                    'data-ad-slot="8208148022"',
                ],
            ),
        ]:
            html = (ROOT / filename).read_text(encoding="utf-8")
            with self.subTest(page=filename):
                for marker in expected_markers:
                    self.assertIn(marker, html)

    def test_interactive_pages_load_explainer_links_helper(self) -> None:
        for filename in (
            "discover-ja.html", "discover.html",
            "reading-ja.html", "reading.html",
            "reading-ko.html", "reading-zh-hans.html", "reading-zh-hant.html",
            "reading-de.html", "reading-it.html", "reading-fr.html", "reading-ru.html", "reading-pl.html",
            "reading-cs.html", "reading-tr.html", "reading-vi.html",
            "recommend-ja.html", "recommend.html",
        ):
            html = (ROOT / filename).read_text(encoding="utf-8")
            with self.subTest(page=filename):
                self.assertIn('<script src="assets/explainer-links.js" defer></script>', html)


if __name__ == "__main__":
    unittest.main()
