import json
import re
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PRODUCT_PREFIXES = ("index", "discover", "reading", "recommend", "links", "features", "support")


class SeoTests(unittest.TestCase):
    def test_robots_txt_allows_site_blocks_internal_routes_and_links_sitemap(self) -> None:
        robots = (ROOT / "robots.txt").read_text(encoding="utf-8")
        self.assertIn("User-agent: *", robots)
        self.assertIn("Allow: /", robots)
        self.assertIn("Disallow: /open/", robots)
        self.assertIn("Disallow: /launch/", robots)
        self.assertIn("Sitemap: https://scpdocs.link/sitemap.xml", robots)

    def test_sitemap_xml_is_valid_with_hreflang_and_excludes_redirects(self) -> None:
        tree = ET.parse(ROOT / "sitemap.xml")
        ns = {
            "sm": "http://www.sitemaps.org/schemas/sitemap/0.9",
            "xhtml": "http://www.w3.org/1999/xhtml",
        }
        urls = tree.findall("sm:url", ns)
        self.assertEqual(len(urls), 11 * 17 + 3 * 2)
        locs = [u.findtext("sm:loc", default="", namespaces=ns) for u in urls]
        self.assertIn("https://scpdocs.link/", locs)
        self.assertIn("https://scpdocs.link/index-ja.html", locs)
        self.assertIn("https://scpdocs.link/links-ja.html", locs)
        self.assertIn("https://scpdocs.link/links-ko.html", locs)
        self.assertIn("https://scpdocs.link/discover-zh-hans.html", locs)
        self.assertIn("https://scpdocs.link/recommend-de.html", locs)
        self.assertIn("https://scpdocs.link/features-vi.html", locs)
        self.assertIn("https://scpdocs.link/terms-tr.html", locs)
        self.assertIn("https://scpdocs.link/rating-safety-id.html", locs)
        self.assertIn("https://scpdocs.link/reading-ja.html", locs)
        self.assertIn("https://scpdocs.link/guide-classes-ja.html", locs)
        self.assertIn("https://scpdocs.link/guide-glossary-ja.html", locs)
        self.assertIn("https://scpdocs.link/guide-goi-ja.html", locs)
        self.assertIn("https://scpdocs.link/guide-classes.html", locs)
        for redirect in ("privacy-en.html", "terms-en.html"):
            self.assertFalse(any(loc.endswith(redirect) for loc in locs), redirect)
        # Every 17-locale URL has 18 alternates (17 + x-default); bilingual guides have 3 (en + ja + x-default)
        for u in urls:
            loc = u.findtext("sm:loc", default="", namespaces=ns)
            alts = u.findall("xhtml:link", ns)
            expected_alts = 3 if "/guide-" in loc else 18
            self.assertEqual(len(alts), expected_alts, loc)
            hreflangs = {a.attrib.get("hreflang") for a in alts}
            self.assertIn("x-default", hreflangs)

    def test_every_product_page_has_single_visible_h1_og_image_and_valid_json_ld(self) -> None:
        product_pages = [
            p for p in sorted(ROOT.glob("*.html")) if p.name.startswith(PRODUCT_PREFIXES)
        ]
        self.assertGreaterEqual(len(product_pages), 60)
        for path in product_pages:
            html = path.read_text(encoding="utf-8")
            with self.subTest(page=path.name):
                h1s = re.findall(r"<h1\b[^>]*>.*?</h1>", html, re.DOTALL)
                self.assertEqual(len(h1s), 1)
                self.assertNotIn("visually-hidden", h1s[0])
                self.assertIn('property="og:image"', html)
                self.assertIn('name="twitter:card" content="summary_large_image"', html)
                lds = re.findall(r'<script type="application/ld\+json">(.*?)</script>', html, re.DOTALL)
                self.assertEqual(len(lds), 1)
                parsed = json.loads(lds[0])
                self.assertEqual(parsed.get("@context"), "https://schema.org")
                self.assertNotIn("aggregateRating", lds[0])

    def test_specific_json_ld_schemas_match_page_types(self) -> None:
        idx_ja = json.loads(
            re.search(r'<script type="application/ld\+json">(.*?)</script>', (ROOT / "index-ja.html").read_text(encoding="utf-8")).group(1)
        )
        types = {node["@type"] for node in idx_ja["@graph"]}
        self.assertEqual(types, {"WebSite", "MobileApplication"})

        links_ja = json.loads(
            re.search(r'<script type="application/ld\+json">(.*?)</script>', (ROOT / "links-ja.html").read_text(encoding="utf-8")).group(1)
        )
        self.assertEqual(links_ja["@type"], "CollectionPage")
        self.assertGreaterEqual(len(links_ja["mainEntity"]["itemListElement"]), 5)

        support_ja = json.loads(
            re.search(r'<script type="application/ld\+json">(.*?)</script>', (ROOT / "support-ja.html").read_text(encoding="utf-8")).group(1)
        )
        self.assertEqual(support_ja["@type"], "FAQPage")
        self.assertGreaterEqual(len(support_ja["mainEntity"]), 4)

    def test_reading_pages_pre_render_themes_and_articles_statically_for_seo(self) -> None:
        for name, expected_snippets in [
            ("reading-ja.html", ["食べもの・飲みもの", "ホラー", "SCP-001 提言", "reading-list-articles", 'class="reading-list-reason"', "scp-173"]),
            ("reading.html", ["Start here", "reading-list-articles", "scp-173"]),
            ("reading-ko.html", ["한국어 창작 대표작", "reading-list-articles", "namu.wiki/w/SCP-"]),
            ("reading-de.html", ["reading-list-articles", "youtube.com/watch?v="]),
        ]:
            html = (ROOT / name).read_text(encoding="utf-8")
            with self.subTest(page=name):
                for snippet in expected_snippets:
                    self.assertIn(snippet, html)

    def test_evergreen_guides_and_internal_links_eliminate_orphan_pages(self) -> None:
        for name, expected in [
            ("guide-classes-ja.html", ["Safe", "Euclid", "Keter", "Thaumiel", "scp/ja/scp-173.html", "reading/ja/class-keter-thaumiel.html"]),
            ("guide-glossary-ja.html", ["Dクラス", "記憶処理", "認識災害", "反ミーム", "K-クラス"]),
            ("guide-goi-ja.html", ["世界オカルト連合", "蛇の手", "日本生類創研", "蒐集院", "reading/ja/goi-showcase.html"]),
            ("guide-classes.html", ["Safe", "Euclid", "Keter", "Thaumiel", "scp/scp-173.html", "reading/en/keter_thaumiel.html"]),
            ("guide-glossary.html", ["D-Class", "Amnestics", "Cognitohazard", "K-Class"]),
            ("guide-goi.html", ["Global Occult Coalition", "Serpent", "reading/en/world.html"]),
            ("links-ja.html", ["scp/ja/scp-173.html", "guide-classes-ja.html", "guide-glossary-ja.html", "guide-goi-ja.html"]),
            ("links.html", ["scp/scp-173.html", "guide-classes.html", "guide-glossary.html", "guide-goi.html"]),
            ("links-ko.html", ["scp/ko/scp-173.html"]),
            ("reading-ja.html", ["scp/ja/scp-173.html", "reading/ja/scp-001.html", "reading/ja/not-scary.html", "guide-classes-ja.html"]),
            ("reading.html", ["scp/scp-173.html", "reading/en/scp001.html", "guide-classes.html"]),
            ("index-ja.html", ["guide-classes-ja.html", "guide-glossary-ja.html", "guide-goi-ja.html"]),
            ("index.html", ["guide-classes.html", "guide-glossary.html", "guide-goi.html"]),
        ]:
            html = (ROOT / name).read_text(encoding="utf-8")
            with self.subTest(page=name):
                for snippet in expected:
                    self.assertIn(snippet, html)

    def test_static_scp_and_reading_pages_build_with_related_links_and_notes(self) -> None:
        import sys
        import tempfile
        sys.path.insert(0, str(ROOT / "scripts"))
        from build_scp_pages import build_scp_pages

        data_root = ROOT.parent / "data-scp-docs" / "list"
        if not data_root.is_dir():
            self.skipTest("local data-scp-docs not present")
        with tempfile.TemporaryDirectory() as tmp:
            site_root = Path(tmp)
            unique_scps, total_pages = build_scp_pages(data_root, site_root)
            self.assertGreaterEqual(unique_scps, 2000)
            self.assertGreaterEqual(total_pages, 4000)
            # Check 40 reading shelf pages exist
            self.assertEqual(len(list((site_root / "reading" / "ja").glob("*.html"))), 24)
            self.assertEqual(len(list((site_root / "reading" / "en").glob("*.html"))), 16)
            # Check JA /scp/ page has curator summary, shelf link, related SCPs, and class guide link
            scp173_ja = (site_root / "scp" / "ja" / "scp-173.html").read_text(encoding="utf-8")
            self.assertIn("scp-summary-callout", scp173_ja)
            self.assertIn("reading/ja/first-steps.html", scp173_ja)
            self.assertIn("近い作品", scp173_ja)
            self.assertIn("guide-classes-ja.html#", scp173_ja)
            # Check reading shelf page links to /scp/ja/
            not_scary = (site_root / "reading" / "ja" / "not-scary.html").read_text(encoding="utf-8")
            self.assertIn("../../scp/ja/scp-999.html", not_scary)
            self.assertIn("怖くない・癒やし系おすすめSCP", not_scary)
            # Check sitemap-scp.xml includes both /reading/ and /scp/
            sm = (site_root / "sitemap-scp.xml").read_text(encoding="utf-8")
            self.assertIn("https://scpdocs.link/reading/ja/scp-001.html", sm)
            self.assertIn("https://scpdocs.link/reading/en/scp001.html", sm)
            self.assertIn("https://scpdocs.link/scp/ja/scp-173.html", sm)
            # Check BreadcrumbList on /scp/ and /reading/ uses 'item' (Google Search Console requirement)
            for sample_html in (scp173_ja, not_scary):
                for raw_ld in re.findall(r'<script type="application/ld\+json">(.*?)</script>', sample_html, re.DOTALL):
                    doc = json.loads(raw_ld)
                    bc = doc.get("breadcrumb") if isinstance(doc, dict) else None
                    if bc and bc.get("@type") == "BreadcrumbList":
                        for idx, elem in enumerate(bc["itemListElement"], start=1):
                            self.assertEqual(elem["position"], idx)
                            self.assertTrue(elem.get("name"))
                            self.assertTrue(str(elem.get("item", "")).startswith("https://"))
                            self.assertNotIn("url", elem)

    def test_all_root_breadcrumb_lists_include_valid_item_urls(self) -> None:
        def collect_breadcrumbs(node: object, out: list[dict]) -> None:
            if isinstance(node, dict):
                if node.get("@type") == "BreadcrumbList":
                    out.append(node)
                for value in node.values():
                    collect_breadcrumbs(value, out)
            elif isinstance(node, list):
                for item in node:
                    collect_breadcrumbs(item, out)

        total_breadcrumbs = 0
        for path in sorted(ROOT.glob("*.html")):
            html = path.read_text(encoding="utf-8")
            for raw_ld in re.findall(r'<script type="application/ld\+json">(.*?)</script>', html, re.DOTALL):
                parsed = json.loads(raw_ld)
                bcs: list[dict] = []
                collect_breadcrumbs(parsed, bcs)
                for bc in bcs:
                    total_breadcrumbs += 1
                    elements = bc.get("itemListElement") or []
                    self.assertGreaterEqual(len(elements), 2, path.name)
                    for idx, elem in enumerate(elements, start=1):
                        with self.subTest(page=path.name, position=idx):
                            self.assertEqual(elem.get("@type"), "ListItem")
                            self.assertEqual(elem.get("position"), idx)
                            self.assertTrue(str(elem.get("name") or "").strip())
                            self.assertTrue(str(elem.get("item") or "").startswith("https://"))
                            self.assertNotIn("url", elem)
        self.assertGreaterEqual(total_breadcrumbs, 100)


if __name__ == "__main__":
    unittest.main()
