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
        self.assertEqual(len(urls), 11 * 17)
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
        for redirect in ("privacy-en.html", "terms-en.html"):
            self.assertFalse(any(loc.endswith(redirect) for loc in locs), redirect)
        # Every URL entry has all 17 hreflang alternates + x-default (18 total)
        for u in urls:
            alts = u.findall("xhtml:link", ns)
            self.assertEqual(len(alts), 18)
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
            ("reading-ja.html", ["食べもの・飲みもの", "ホラー", "SCP-001 提言", 'class="reading-list-articles"', 'class="reading-list-reason"', "scp-173"]),
            ("reading.html", ["Start here", 'class="reading-list-articles"', "scp-173"]),
            ("reading-ko.html", ["한국어 창작 대표작", 'class="reading-list-articles"', "namu.wiki/w/SCP-"]),
            ("reading-de.html", ['class="reading-list-articles"', "youtube.com/watch?v="]),
        ]:
            html = (ROOT / name).read_text(encoding="utf-8")
            with self.subTest(page=name):
                for snippet in expected_snippets:
                    self.assertIn(snippet, html)


if __name__ == "__main__":
    unittest.main()
