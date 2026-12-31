from __future__ import annotations

import base64
import hashlib
import json
import sys
import tempfile
import unittest
from pathlib import Path
from urllib.parse import parse_qs, urlparse

SCRIPTS = Path(__file__).resolve().parents[1] / "scripts"
if str(SCRIPTS) not in sys.path:
    sys.path.insert(0, str(SCRIPTS))

import build_discovery_catalog as subject


class DiscoveryCatalogTests(unittest.TestCase):
    def test_mode_assignment_uses_real_reading_dimensions(self) -> None:
        modes = subject._modes(
            "Tale",
            score=150,
            characters=2_500,
            created_at=1_700_000_000,
            tags={"ホラー", "異次元"},
        )

        self.assertEqual(
            modes,
            ["popular", "short", "eerie", "strange", "world", "recent"],
        )

    def test_open_link_binds_the_route_id_to_the_official_url(self) -> None:
        url = "https://scp-jp.wikidot.com/scp-173"
        open_url = subject._route_url(url)
        query = parse_qs(urlparse(open_url).query)

        self.assertEqual(query["id"][0], hashlib.sha256(url.encode()).hexdigest()[:24])
        encoded = query["source"][0]
        decoded = base64.urlsafe_b64decode(encoded + "=" * (-len(encoded) % 4)).decode()
        self.assertEqual(decoded, url)

    def test_object_class_uses_known_tag(self) -> None:
        self.assertEqual(subject._object_class({"jp", "keter", "建造物"}), "keter")
        self.assertIsNone(subject._object_class({"jp", "建造物"}))

    def test_catalog_keeps_searchable_articles_without_discovery_modes(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            branch_dir = Path(directory)
            for filename in subject.MANIFESTS:
                entries = []
                metadata = {}
                if filename == "manifest_scp-jp.json":
                    entries = [
                        {"i": "scp-999-jp", "t": "検索できる記事", "u": "https://scp-jp.wikidot.com/scp-999-jp"},
                    ]
                    metadata = {
                        "scp-999-jp": {"os": 0, "cc": 120, "g": ["safe", "jp"]},
                    }
                (branch_dir / filename).write_text(
                    json.dumps({"generatedAt": "2026-08-30T00:00:00Z", "entries": entries, "metadata": metadata}),
                    encoding="utf-8",
                )

            catalog = subject.build_catalog(branch_dir)

        self.assertEqual(catalog["schemaVersion"], 2)
        self.assertEqual(catalog["articleCount"], 1)
        self.assertEqual(catalog["articles"][0]["id"], "scp-999-jp")
        self.assertEqual(catalog["articles"][0]["modes"], [])
        self.assertEqual(catalog["articles"][0]["objectClass"], "safe")

    def test_english_catalog_supports_scp_wiki_and_scp_int(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            branch_dir = Path(directory)
            for filename in subject.EN_MANIFESTS:
                entries = []
                metadata = {}
                if filename == "manifest_scp-foundation.json":
                    entries = [
                        {"i": "scp-173", "t": "The Sculpture", "u": "https://scp-wiki.wikidot.com/scp-173"},
                    ]
                    metadata = {
                        "scp-173": {"os": 1000, "cc": 2500, "ct": 1_200_000_000, "g": ["euclid", "scp", "horror", "_cc"]},
                    }
                elif filename == "manifest_scp-international.json":
                    entries = [
                        {"i": "scp-040-jp", "t": "There is a cat.", "u": "http://scp-int.wikidot.com/scp-040-jp"},
                    ]
                    metadata = {
                        "scp-040-jp": {"os": 120, "cc": 3100, "g": ["safe", "cognitohazard"]},
                    }
                (branch_dir / filename).write_text(
                    json.dumps({"generatedAt": "2026-12-06T00:00:00Z", "entries": entries, "metadata": metadata}),
                    encoding="utf-8",
                )

            catalog = subject.build_catalog(branch_dir, locale="en")

        self.assertEqual(catalog["articleCount"], 2)
        by_id = {article["id"]: article for article in catalog["articles"]}
        self.assertEqual(by_id["scp-173"]["kind"], "SCP")
        self.assertEqual(by_id["scp-173"]["tags"], ["euclid", "horror"])
        self.assertIn("eerie", by_id["scp-173"]["modes"])
        self.assertEqual(by_id["scp-040-jp"]["url"], "https://scp-int.wikidot.com/scp-040-jp")
        self.assertEqual(by_id["scp-040-jp"]["kind"], "SCP-INT")

    def test_catalog_excludes_adult_and_system_entries(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            branch_dir = Path(directory)
            (branch_dir / "manifest_scp-cn.json").write_text(
                json.dumps({
                    "generatedAt": "2026-12-19T00:00:00Z",
                    "entries": [
                        {"i": "scp-cn-2000", "t": "混沌理论", "u": "https://scp-wiki-cn.wikidot.com/scp-cn-2000"},
                        {"i": "adult:porn-hub-page", "t": "情色基金会 中心页", "u": "https://scp-wiki-cn.wikidot.com/adult:porn-hub-page"},
                        {"i": "scp-cn-9999", "t": "Adult Tagged", "u": "https://scp-wiki-cn.wikidot.com/scp-cn-9999"},
                        {"i": "fragment:test", "t": "Fragment", "u": "https://scp-wiki-cn.wikidot.com/fragment:test"},
                    ],
                    "metadata": {
                        "scp-cn-2000": {"os": 5000, "cc": 1400, "g": ["scp", "safe"]},
                        "adult:porn-hub-page": {"os": 3487, "cc": 500, "g": ["成人内容"]},
                        "scp-cn-9999": {"os": 100, "cc": 800, "g": ["_adult", "scp"]},
                        "fragment:test": {"os": 50, "cc": 200, "g": []},
                    },
                }),
                encoding="utf-8",
            )
            catalog = subject.build_catalog(branch_dir, locale="zh-hans")

        self.assertEqual([a["id"] for a in catalog["articles"]], ["scp-cn-2000"])

    def test_catalog_unescapes_html_entities_in_titles(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            branch_dir = Path(directory)
            (branch_dir / "manifest_scp-jp.json").write_text(
                json.dumps({
                    "generatedAt": "2026-12-31T00:00:00Z",
                    "entries": [
                        {
                            "i": "scp-1234-jp",
                            "t": "廃村:37 - 捜記&quot;美しきを見よ&quot; &amp; &#39;記録&#39;",
                            "u": "https://scp-jp.wikidot.com/scp-1234-jp",
                        },
                    ],
                    "metadata": {
                        "scp-1234-jp": {"os": 50, "cc": 2000, "g": ["safe", "jp"]},
                    },
                }),
                encoding="utf-8",
            )
            catalog = subject.build_catalog(branch_dir, locale="ja")

        self.assertEqual(catalog["articles"][0]["title"], '廃村:37 - 捜記"美しきを見よ" & \'記録\'')

    def test_catalog_includes_branch_clean_img_and_desc_map_and_drops_blank_thumb(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            branch_dir = Path(directory)
            (branch_dir / "manifest_scp-jp.json").write_text(
                json.dumps({
                    "generatedAt": "2026-12-31T00:00:00Z",
                    "entries": [
                        {"i": "scp-040-jp", "t": "ねこですよろしくおねがいします", "u": "https://scp-jp.wikidot.com/scp-040-jp"},
                        {"i": "scp-002-jp", "t": "ブランク画像テスト", "u": "https://scp-jp.wikidot.com/scp-002-jp"},
                    ],
                    "metadata": {
                        "scp-040-jp": {
                            "r": "jp", "os": 500, "cc": 2000, "g": ["safe", "jp"],
                            "img": "http://scp-jp.wdfiles.com/local--files/scp-040-jp/CE46.jpg",
                            "desc": "SCP-040-JPは&quot;ねこ&quot;です。   収容棟に収容されています。",
                        },
                        "scp-002-jp": {
                            "r": "jp", "os": 100, "cc": 1500, "g": ["euclid", "jp"],
                            "img": "https://scp-jp.wdfiles.com/local--files/nav:side/blank.png",
                        },
                    },
                }),
                encoding="utf-8",
            )
            catalog = subject.build_catalog(branch_dir, locale="ja", include_desc_map=True)

        by_id = {a["id"]: a for a in catalog["articles"]}
        self.assertEqual(by_id["scp-040-jp"]["branch"], "jp")
        self.assertEqual(by_id["scp-040-jp"]["img"], "https://scp-jp.wdfiles.com/local--files/scp-040-jp/CE46.jpg")
        self.assertNotIn("img", by_id["scp-002-jp"])
        self.assertEqual(catalog["branchCounts"]["jp"], 2)
        self.assertEqual(catalog["_descMap"]["scp-040-jp"], 'SCP-040-JPは"ねこ"です。 収容棟に収容されています。')


if __name__ == "__main__":
    unittest.main()
