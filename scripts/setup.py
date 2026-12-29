"""Install a reviewed snapshot. Never replace an existing skill."""
import argparse
import os
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
HOME = Path(os.environ.get("CODEX_HOME") or Path.home() / ".codex")
ROUTE = (ROOT / "codex/route.md").read_bytes()
GUIDE = HOME / "AGENTS.md"


def check(ok, path):
    if not ok:
        raise SystemExit(f"Conflict at {path}. No changes made. See docs/setup.md.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=["install", "remove"])
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()
    install = args.action == "install"
    sources = sorted((ROOT / "skills").glob("*/SKILL.md"))
    check(len(sources) == 16, ROOT / "skills")
    check(not GUIDE.is_symlink(), GUIDE)
    check(not (HOME / "skills").is_symlink(), HOME / "skills")
    override = HOME / "AGENTS.override.md"
    if install:
        check(not override.exists() or not override.read_bytes().strip(), override)
    old = GUIDE.read_bytes() if GUIDE.exists() else b""
    if install:
        check(b"<!-- avengers:" not in old, GUIDE)
        new = old + (b"\n\n" if old else b"") + ROUTE
        check(len(new) <= 32768, GUIDE)
    else:
        check(old.endswith(ROUTE) and old.count(ROUTE) == 1, GUIDE)
        prefix = old[:-len(ROUTE)]
        check(not prefix or prefix.endswith(b"\n\n"), GUIDE)
        new = prefix[:-2]
    files = {}
    for source in sources:
        folder = HOME / "skills" / source.parent.name
        target = folder / "SKILL.md"
        data = source.read_bytes()
        check(not folder.is_symlink() and not target.is_symlink(), folder)
        if install:
            check(not folder.exists(), folder)
            other = Path.home() / ".agents/skills" / folder.name
            check(not other.exists(), other)
        else:
            check(target.is_file() and target.read_bytes() == data, target)
        files[target] = data
    print(args.action, len(files), "skills and routing rule in", HOME)
    if args.dry_run:
        return
    if install:
        for target, data in files.items():
            target.parent.mkdir(parents=True)
            with target.open("xb") as stream:
                stream.write(data)
    check((GUIDE.read_bytes() if GUIDE.exists() else b"") == old, GUIDE)
    with GUIDE.open("xb" if not GUIDE.exists() else "r+b") as stream:
        stream.write(new)
        stream.truncate()
    if not install:
        for target in files:
            target.unlink()
            if not any(target.parent.iterdir()):
                target.parent.rmdir()


if __name__ == "__main__":
    main()
