"""Exercise review.py against real Git indexes in disposable directories."""

import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest


CHECK = Path(__file__).resolve().parents[1] / "checks" / "review.py"


class ReviewTests(unittest.TestCase):
    def command(self, *args):
        return subprocess.run(args, cwd=self.repo, env=self.env, text=True,
                              capture_output=True)

    def git(self, *args):
        result = self.command("git", *args)
        self.assertEqual(result.returncode, 0, result.stderr)
        return result.stdout.strip()

    def verify(self, expected, *args):
        result = self.command(sys.executable, str(CHECK), *args)
        self.assertEqual(result.returncode, expected, result.stderr)
        return result.stdout

    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.repo = Path(folder.name)
        self.env = {k: v for k, v in os.environ.items() if not k.startswith("GIT_")}
        self.env.update(GIT_CONFIG_GLOBAL=os.devnull, GIT_CONFIG_NOSYSTEM="1")
        self.git("init", "-q")
        self.file = self.repo / "example.txt"
        self.file.write_text("first")
        self.git("add", "example.txt")
        self.path = self.repo / ".git" / "avengers-review.json"
        self.record = json.loads(self.verify(0, "--template"))

    def save(self, **fields):
        self.record.update(fields)
        self.path.write_text(json.dumps(self.record))

    def approve(self):
        self.save(security="passed", tests="passed", final_review="passed")

    def test_missing_malformed_pending_or_unavailable(self):
        self.verify(1)
        self.path.write_text("{")
        self.verify(1)
        self.save()
        self.verify(1)
        for field in ("security", "tests", "final_review"):
            self.approve()
            self.save(**{field: "unavailable"})
            self.verify(1)
            del self.record[field]
            self.save()
            self.verify(1)

    @unittest.skipIf(os.name == "nt", "POSIX hook")
    def test_pre_commit_hook(self):
        hook = self.repo / ".git" / "hooks" / "pre-commit"
        hook.parent.mkdir(exist_ok=True)
        shutil.copy(CHECK, hook.with_name("avengers-review.py"))
        shutil.copy(CHECK.with_name("pre-commit"), hook)
        hook.chmod(0o755)
        commit = ("-c", "user.name=Tester", "-c", "user.email=test@example.com",
                  "commit", "-qm", "test hook")
        blocked = self.command("git", *commit)
        self.assertNotEqual(blocked.returncode, 0)
        self.assertIn("Blocked.", blocked.stderr)
        self.approve()
        self.git(*commit)

    def test_stale_index_and_ci_commit(self):
        self.approve()
        self.verify(0)
        commit = ("-c", "user.name=Tester", "-c", "user.email=test@example.com",
                  "-c", "core.hooksPath=/dev/null", "commit", "-qm")
        self.git(*commit, "one")
        ci = ("--ci", str(self.path))
        self.verify(0, *ci)
        self.file.write_text("second")
        self.verify(0)  # Unstaged files aren't included in a regular commit.
        self.git("add", "example.txt")
        self.verify(1)
        self.verify(0, *ci)
        self.git(*commit, "two")
        self.verify(1, *ci)

    def test_acceptance_is_specific_and_cannot_replace_other_checks(self):
        self.approve()
        self.save(security="accepted")
        self.verify(1)
        risk = {"finding": "SEC-12", "user_approval": " "}
        self.save(accepted_risks=[risk])
        self.verify(1)
        risk["user_approval"] = "Decision 12"
        self.save()
        self.verify(0)
        self.save(accepted_risks=[risk, {}])
        self.verify(1)
        self.save(accepted_risks=[risk], final_review="pending")
        self.verify(1)


if __name__ == "__main__":
    unittest.main()
