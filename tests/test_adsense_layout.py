import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
ADSENSE_CLIENT = "ca-pub-6247409434954317"
SIDEBAR_SLOT = "8208148022"
MID_SLOT = "6344402014"
BOTTOM_SLOT = "8233692049"


HOME_V3_PAGES = {p.name for p in ROOT.glob("index*.html")}


class AdSenseLayoutTests(unittest.TestCase):
    def test_ads_txt_matches_publisher_id(self) -> None:
        ads_txt = (ROOT / "ads.txt").read_text(encoding="utf-8").strip()
        self.assertEqual(
            ads_txt,
            "google.com, pub-6247409434954317, DIRECT, f08c47fec0942fa0",
        )

    def test_content_pages_use_two_column_sticky_sidebar_and_adsense(self) -> None:
        pages = [
            *sorted(ROOT.glob("index*.html")),
            *sorted(ROOT.glob("reading*.html")),
            *sorted(ROOT.glob("features*.html")),
            *sorted(ROOT.glob("support*.html")),
            *sorted(ROOT.glob("discover*.html")),
            *sorted(ROOT.glob("links*.html")),
        ]
        self.assertEqual(len(pages), 17 * 6)
        for page in pages:
            html = page.read_text(encoding="utf-8")
            with self.subTest(page=page.name):
                self.assertIn('href="https://x.com/SCPdocs"', html)
                self.assertIn(f'client={ADSENSE_CLIENT}', html)
                self.assertIn('<script src="assets/ads.js" defer></script>', html)
                if page.name in HOME_V3_PAGES:
                    # Home v3 (2026-12-12): one column, ads in content only.
                    self.assertNotIn('class="site-sidebar"', html)
                    continue
                self.assertIn('class="layout-wide has-sidebar"', html)
                self.assertIn('class="site-shell"', html)
                self.assertIn('class="site-sidebar"', html)
                self.assertIn(f'client={ADSENSE_CLIENT}', html)
                self.assertIn(f'data-ad-slot="{SIDEBAR_SLOT}"', html)
                self.assertIn('<script src="assets/ads.js" defer></script>', html)

    def test_in_content_slots_are_wired(self) -> None:
        index_ja = (ROOT / "index-ja.html").read_text(encoding="utf-8")
        index_en = (ROOT / "index.html").read_text(encoding="utf-8")
        for html in (index_ja, index_en):
            self.assertIn(f'data-ad-slot="{MID_SLOT}"', html)
            self.assertIn(f'data-ad-slot="{BOTTOM_SLOT}"', html)

    def test_legal_pages_stay_ad_free_single_column(self) -> None:
        legal_pages = [
            *sorted(ROOT.glob("privacy*.html")),
            *sorted(ROOT.glob("terms*.html")),
            *sorted(ROOT.glob("rating-safety*.html")),
        ]
        for page in legal_pages:
            if page.name in {"privacy-en.html", "terms-en.html"}:
                continue
            html = page.read_text(encoding="utf-8")
            with self.subTest(page=page.name):
                self.assertNotIn("adsbygoogle", html)
                self.assertNotIn('class="site-sidebar"', html)
                self.assertNotIn('class="ad-slot', html)

    def test_every_localized_privacy_page_discloses_google_adsense(self) -> None:
        pages = [p for p in sorted(ROOT.glob("privacy*.html")) if p.name != "privacy-en.html"]
        self.assertEqual(len(pages), 17)
        for page in pages:
            html = page.read_text(encoding="utf-8")
            with self.subTest(page=page.name):
                self.assertIn("Google AdSense", html)
                self.assertIn('id="website-advertising"', html)


if __name__ == "__main__":
    unittest.main()
