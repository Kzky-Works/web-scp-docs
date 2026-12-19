from __future__ import annotations

import json
import sys
import tempfile
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import build_scp_pages as subject


class BuildScpPagesTests(unittest.TestCase):
    def test_generates_en_ja_ko_pages_and_valid_sitemap_without_body_copy(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            tmp_path = Path(tmp)
            data_root = tmp_path / "list"
            (data_root / "en").mkdir(parents=True)
            (data_root / "jp").mkdir(parents=True)
            (data_root / "ko").mkdir(parents=True)
            (data_root / "en" / "manifest_scp-foundation.json").write_text(
                json.dumps({
                    "entries": [{"i": "scp-173", "t": "The Sculpture", "u": "https://scp-wiki.wikidot.com/scp-173"}],
                    "metadata": {"scp-173": {"os": 1000, "cc": 2500, "g": ["euclid", "scp", "horror"]}},
                }),
                encoding="utf-8",
            )
            (data_root / "jp" / "manifest_scp-main.json").write_text(
                json.dumps({
                    "entries": [{"i": "scp-173", "t": "彫刻 - オリジナル", "u": "https://scp-jp.wikidot.com/scp-173"}],
                    "metadata": {"scp-173": {"os": 800, "cc": 2400, "g": ["euclid", "ホラー"]}},
                }),
                encoding="utf-8",
            )
            (data_root / "ko" / "manifest_scp-main.json").write_text(
                json.dumps({
                    "entries": [{"i": "scp-173", "t": "조각상", "u": "https://scpko.wikidot.com/scp-173"}],
                    "metadata": {"scp-173": {"os": 500, "cc": 2100, "g": ["euclid"]}},
                }),
                encoding="utf-8",
            )
            explainer_file = tmp_path / "explainer-index.json"
            explainer_file.write_text(
                json.dumps({
                    "entries": {
                        "scp-173": {
                            "aniwota": "https://w.atwiki.jp/aniwotawiki/pages/35330.html",
                            "scpdeclassified": "https://redd.it/at3uoj",
                            "namuwiki": "https://namu.wiki/w/SCP-173",
                        },
                        "adult:bad-entry": {
                            "aniwota": "https://example.com/bad",
                        },
                    }
                }),
                encoding="utf-8",
            )

            site_root = tmp_path / "site"
            unique_scps, total_pages = subject.build_scp_pages(data_root, site_root, explainer_file)

            self.assertEqual(unique_scps, 1)
            self.assertEqual(total_pages, 3)
            self.assertFalse((site_root / "scp" / "adult:bad-entry.html").exists())

            en_html = (site_root / "scp" / "scp-173.html").read_text(encoding="utf-8")
            ja_html = (site_root / "scp" / "ja" / "scp-173.html").read_text(encoding="utf-8")
            ko_html = (site_root / "scp" / "ko" / "scp-173.html").read_text(encoding="utf-8")
            self.assertIn("The Sculpture", en_html)
            self.assertIn("https://scp-wiki.wikidot.com/scp-173", en_html)
            self.assertIn("BreadcrumbList", en_html)
            self.assertIn("彫刻 - オリジナル", ja_html)
            self.assertIn("アニヲタWiki(仮)", ja_html)
            self.assertIn("조각상", ko_html)
            self.assertIn("나무위키", ko_html)

            tree = ET.parse(site_root / "sitemap-scp.xml")
            ns = {"sm": "http://www.sitemaps.org/schemas/sitemap/0.9"}
            urls = tree.findall("sm:url", ns)
            self.assertEqual(len(urls), 3)


if __name__ == "__main__":
    unittest.main()
