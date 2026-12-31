import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class SiteImprovementsTests(unittest.TestCase):
    def test_a1_smart_app_banner_on_all_root_html_and_launch(self) -> None:
        meta = '<meta name="apple-itunes-app" content="app-id=6765882660" />'
        # google*.html は Search Console の所有権確認ファイル（ページではない）
        root_pages = sorted(p for p in ROOT.glob("*.html") if not p.name.startswith("google"))
        self.assertGreaterEqual(len(root_pages), 90)
        for path in [*root_pages, ROOT / "launch" / "index.html"]:
            with self.subTest(page=path.relative_to(ROOT).as_posix()):
                self.assertIn(meta, path.read_text(encoding="utf-8"))

    def test_a2_header_has_four_tabs_language_name_and_menu_drawer(self) -> None:
        import re
        for name, lang_label in [
            ("index-ja.html", "日本語"),
            ("links-ja.html", "日本語"),
            ("index.html", "English"),
            ("links.html", "English"),
            ("index-de.html", "Deutsch"),
        ]:
            html = (ROOT / name).read_text(encoding="utf-8")
            with self.subTest(page=name):
                self.assertIn(f"<summary>{lang_label}</summary>", html)
                self.assertIn('class="hdr-menu-btn"', html)
                nav_match = re.search(r'<nav class="nav"[^>]*>(.*?)</nav>', html, re.S)
                self.assertIsNotNone(nav_match)
                self.assertEqual(len(re.findall(r"<a\b", nav_match.group(1))), 4)

    def test_a3_unfilled_adsense_slots_hidden_cleanly(self) -> None:
        css = (ROOT / "assets" / "styles.css").read_text(encoding="utf-8")
        js = (ROOT / "assets" / "ads.js").read_text(encoding="utf-8")
        self.assertIn('.ad-slot:has(ins.adsbygoogle[data-ad-status="unfilled"])', css)
        self.assertNotIn("ad-slot-pending", css)
        self.assertNotIn("ad-slot-pending", js)
        self.assertIn("MutationObserver", js)
        self.assertIn('"unfilled"', js)

    def test_a4_footer_links_latest_version_changelog(self) -> None:
        index_pages = sorted(ROOT.glob("index*.html"))
        links_pages = sorted(ROOT.glob("links*.html"))
        self.assertEqual(len(index_pages), 17)
        self.assertEqual(len(links_pages), 17)
        for path in links_pages:
            html = path.read_text(encoding="utf-8")
            with self.subTest(page=path.name):
                self.assertIn("6.3.2", html)

    def test_a5_links_pages_include_app_showcase_and_ad_only_sidebar(self) -> None:
        for name, shots in [
            ("links-ja.html", ("assets/images/home-ja.png", "assets/images/reader-ja.png")),
            ("links.html", ("assets/images/home-en.png", "assets/images/reader-en.png")),
        ]:
            html = (ROOT / name).read_text(encoding="utf-8")
            with self.subTest(page=name):
                self.assertIn("links-app-showcase-inline", html)
                self.assertNotIn("links-app-showcase-sidebar", html)
                for shot in shots:
                    self.assertIn(shot, html)
                    self.assertTrue((ROOT / shot).exists())

    def test_b4_b6_b7_links_layout_polish(self) -> None:
        css = (ROOT / "assets" / "styles.css").read_text(encoding="utf-8")
        self.assertIn("word-break: auto-phrase", css)
        ja = (ROOT / "links-ja.html").read_text(encoding="utf-8")
        self.assertLess(ja.index('id="links-site-ja"'), ja.index('id="links-official-ja"'))

    def test_b2_compact_header_shrinks_logo_and_keeps_nav_visible(self) -> None:
        css = (ROOT / "assets" / "styles.css").read_text(encoding="utf-8")
        js = (ROOT / "assets" / "header-compact.js").read_text(encoding="utf-8")
        self.assertIn(".terminal-header.is-compact .site-brand img", css)
        self.assertNotIn(".terminal-header.is-compact .terminal-header-actions{display:none}", css)
        self.assertIn(".hdr-menu-btn", css)
        self.assertIn(".mobile-sheet", css)
        self.assertIn("is-compact", js)
        self.assertIn("site-drawer", js)
        for name in ("index-ja.html", "links-ja.html", "index.html", "links.html"):
            self.assertIn('<script src="assets/header-compact.js" defer></script>', (ROOT / name).read_text(encoding="utf-8"))

    def test_press_assets_remain_intact(self) -> None:
        for filename in (
            "scp-docs-6-2-0-tour.mp4",
            "scp-docs-fact-sheet.pdf",
            "scp-docs-new-in-6-2-0.png",
            "scp-docs-translation-comparison.png",
        ):
            self.assertTrue((ROOT / "press" / filename).is_file(), f"missing press/{filename}")

    def test_privacy_pages_keep_hand_written_disclosures(self) -> None:
        # generate_pages.py は既存の privacy*.html を上書きしない（上書きすると Firebase の計測などの開示が消える）。
        pages = [p for p in sorted(ROOT.glob("privacy*.html")) if p.name != "privacy-en.html"]  # privacy-en は転送だけ
        self.assertEqual(len(pages), 17)
        for path in pages:
            with self.subTest(page=path.name):
                self.assertIn('id="app-usage-analytics"', path.read_text(encoding="utf-8"))

    def test_home_images_preserve_aspect_ratio_and_header_omits_newest_tab(self) -> None:
        import re
        css = (ROOT / "assets" / "styles.css").read_text(encoding="utf-8")
        self.assertIn("img { max-width: 100%; height: auto; }", css)
        self.assertIn(".appb-shots img { width: 150px; height: auto;", css)
        for path in sorted(ROOT.glob("index*.html")):
            with self.subTest(page=path.name):
                html = path.read_text(encoding="utf-8")
                nav_match = re.search(r'<nav class="nav"[^>]*>.*?</nav>', html, re.S)
                self.assertIsNotNone(nav_match)
                self.assertNotIn("?sort=newest", nav_match.group(0))


if __name__ == "__main__":
    unittest.main()
