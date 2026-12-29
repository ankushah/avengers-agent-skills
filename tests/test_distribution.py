from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]


class Distribution(unittest.TestCase):
    def test_manual_links(self):
        for source in ROOT.rglob("*.md"):
            if ".git" in source.parts:
                continue
            for link in re.findall(r"\]\(([^)]+)\)", source.read_text()):
                if "://" not in link and not link.startswith("#"):
                    self.assertTrue((source.parent / link.split("#")[0]).exists(), (source, link))

    def test_roster_matches_install(self):
        roster = (ROOT / "docs/team.md").read_text()
        listed = re.findall(r"\.\./skills/([a-z-]+)/SKILL.md", roster)
        actual = [p.parent.name for p in (ROOT / "skills").glob("*/SKILL.md")]
        self.assertCountEqual(listed, actual)
        for name in actual:
            content = (ROOT / "skills" / name / "SKILL.md").read_text()
            self.assertIn(f"\nname: {name}\n", content)
