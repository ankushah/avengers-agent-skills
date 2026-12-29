import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


class Setup(unittest.TestCase):
    def test_round_trip(self):
        with tempfile.TemporaryDirectory() as tmp:
            home = Path(tmp)
            guide = home / "AGENTS.md"
            original = b"Keep existing rules."
            guide.write_bytes(original)
            def run(*args):
                return subprocess.run(
                    [sys.executable, str(Path(__file__).resolve().parents[1] / "scripts/setup.py"), *args],
                    env=dict(os.environ, CODEX_HOME=tmp, HOME=tmp), capture_output=True)
            self.assertEqual(run("install", "--dry-run").returncode, 0)
            self.assertEqual(guide.read_bytes(), original)
            self.assertEqual(run("install").returncode, 0)
            self.assertNotEqual(run("install").returncode, 0)
            files = list(home.glob("skills/*/SKILL.md"))
            self.assertEqual(len(files), 16)
            data = files[0].read_bytes()
            files[0].write_text("local edits")
            self.assertNotEqual(run("remove").returncode, 0)
            self.assertEqual(files[0].read_text(), "local edits")
            files[0].write_bytes(data)
            self.assertEqual(run("remove").returncode, 0)
            self.assertEqual(guide.read_bytes(), original)
            self.assertFalse(list(home.glob("skills/*")))
