import json
import re
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from changelog_page import CHANGELOG_TEXT  # noqa: E402
from generate_pages import LANGS, page_file  # noqa: E402


class ChangelogTest(unittest.TestCase):
    def setUp(self):
        self.versions = json.loads((ROOT / "scripts" / "changelog.json").read_text(encoding="utf-8"))["versions"]

    def test_entries_are_complete_and_newest_first(self):
        seen = set()
        dates = []
        for entry in self.versions:
            self.assertRegex(entry["version"], r"^\d+\.\d+\.\d+$")
            self.assertNotIn(entry["version"], seen)
            seen.add(entry["version"])
            if entry["date"] is not None:
                self.assertRegex(entry["date"], r"^\d{4}-\d{2}-\d{2}$")
                dates.append(entry["date"])
            for lang in LANGS:
                lines = entry["notes"].get(lang)
                self.assertTrue(lines, f"{entry['version']} has no notes for {lang}")
                for line in lines:
                    self.assertFalse(re.match(r"^\s*[•・\-]", line), line)
        self.assertEqual(dates, sorted(dates, reverse=True))

    def test_every_language_has_page_text(self):
        self.assertEqual(set(CHANGELOG_TEXT), set(LANGS))

    def test_generated_pages_show_only_published_versions(self):
        for lang in LANGS:
            html = (ROOT / page_file("changelog", lang)).read_text(encoding="utf-8")
            for entry in self.versions:
                marker = f'id="v{entry["version"]}"'
                if entry["date"]:
                    self.assertIn(marker, html)
                else:
                    self.assertNotIn(marker, html)


if __name__ == "__main__":
    unittest.main()
