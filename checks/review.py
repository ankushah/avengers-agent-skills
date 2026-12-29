#!/usr/bin/env python3
"""Compare review evidence with the staged files or a checked-out CI commit."""

import argparse
import json
from pathlib import Path
import subprocess
import sys


def git(*args):
    return subprocess.check_output(["git", *args], text=True).rstrip("\n")


def template(tree):
    return {
        "tree": tree,
        "security": "pending",
        "tests": "pending",
        "final_review": "pending",
        "accepted_risks": [],
    }


def check(record, tree):
    if not isinstance(record, dict) or record.get("tree") != tree:
        return "Review missing or stale. Review the current files."
    for field in ("tests", "final_review"):
        if record.get(field) != "passed":
            return f"{field} must pass."
    risks = record.get("accepted_risks", [])
    if record.get("security") == "passed" and risks == []:
        return None
    if record.get("security") != "accepted" or not isinstance(risks, list) or not risks:
        return "Security review must pass or document specific accepted findings."
    for risk in risks:
        if not isinstance(risk, dict) or not all(
            isinstance(risk.get(key), str) and risk[key].strip()
            for key in ("finding", "user_approval")
        ):
            return "Each accepted finding needs a reference to explicit user approval."
    return None


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--template", action="store_true", help="print a pending record")
    parser.add_argument("--ci", metavar="FILE", type=Path,
                        help="read a trusted review record and compare it with HEAD")
    args = parser.parse_args()
    try:
        tree = git("rev-parse", "--verify", "HEAD^{tree}") if args.ci else git("write-tree")
        if args.template:
            print(json.dumps(template(tree), indent=2))
            return 0
        path = args.ci or Path(git("rev-parse", "--git-path", "avengers-review.json"))
        record = json.loads(path.read_text(encoding="utf-8"))
        problem = check(record, tree)
    except (OSError, ValueError, subprocess.CalledProcessError) as error:
        problem = f"Could not verify the review record. {error}"
    if problem:
        print(f"Blocked. {problem}", file=sys.stderr)
        return 1
    print(f"Review record matches tree {tree}.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
