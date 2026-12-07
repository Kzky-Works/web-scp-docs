import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class ExplainerLinksTests(unittest.TestCase):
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
                    "scp-wiki.wikidot.com/guide-for-newcomers",
                    'data-ad-slot="8208148022"',
                ],
            ),
        ]:
            html = (ROOT / filename).read_text(encoding="utf-8")
            with self.subTest(page=filename):
                for marker in expected_markers:
                    self.assertIn(marker, html)

    def test_ja_and_en_home_cards_embed_explainer_links(self) -> None:
        ja = (ROOT / "index-ja.html").read_text(encoding="utf-8")
        self.assertIn('class="explainer-links"', ja)
        self.assertIn("w.atwiki.jp/aniwotawiki/", ja)
        self.assertIn("dic.pixiv.net/", ja)
        self.assertIn("dic.nicovideo.jp/s/", ja)
        self.assertIn('href="links-ja.html"', ja)

        en = (ROOT / "index.html").read_text(encoding="utf-8")
        self.assertIn('class="explainer-links"', en)
        self.assertIn("reddit.com/r/SCPDeclassified/search/", en)
        self.assertIn("youtube.com/@TheExploringSeries/search", en)
        self.assertIn('href="links.html"', en)

    def test_interactive_pages_load_explainer_links_helper(self) -> None:
        for filename in (
            "discover-ja.html", "discover.html",
            "reading-ja.html", "reading.html",
            "recommend-ja.html", "recommend.html",
        ):
            html = (ROOT / filename).read_text(encoding="utf-8")
            with self.subTest(page=filename):
                self.assertIn('<script src="assets/explainer-links.js" defer></script>', html)


if __name__ == "__main__":
    unittest.main()
