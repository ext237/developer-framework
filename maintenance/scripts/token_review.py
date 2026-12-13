"""Measure the framework text that agents load, for the token review.

THIS SCRIPT IS NOT COPIED INTO PROJECTS. Only maintainers of the developer-framework repository use it.
The procedure is maintenance/token-review.md.

Commands:
    python3 -I maintenance/scripts/token_review.py measure
        Show the bytes for each load order.
    python3 -I maintenance/scripts/token_review.py measure --write maintenance/token-baseline.tsv
        Write the baseline. Do this after the owner accepts a review.
    python3 -I maintenance/scripts/token_review.py compare
        Compare the framework now to the baseline. Show each changed file.
    python3 -I maintenance/scripts/token_review.py open-items
        Fail when token-review.md has open items. CI runs this on each pull request.
"""

from __future__ import annotations

import argparse
import csv
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BASELINE = ROOT / "maintenance" / "token-baseline.tsv"
REVIEW = ROOT / "maintenance" / "token-review.md"
TEXT_SUFFIXES = {".md", ".json", ".txt"}


# Read the description and the size of the frontmatter of one SKILL.md
def frontmatter(text: str) -> tuple[str, int]:
    match = re.match(r"---\n(.*?)\n---\n", text, re.S)
    if not match:
        return "", 0
    block = match.group(1)
    desc = re.search(r"^description:\s*(.*)$", block, re.M)
    return (desc.group(1) if desc else ""), len(match.group(0).encode())


# Collect one row for each file, or part of a file, that an agent can load
def rows(root: Path = ROOT) -> list[tuple[str, str, int]]:
    out: list[tuple[str, str, int]] = []
    skills = root / "framework" / "skills"

    # Order 1: files that load in each session or at each agent start
    always = [root / "setup" / "templates" / "AGENTS-template.md"]
    always += sorted((root / "framework" / "agents").glob("*/AGENT.md"))
    for path in always:
        if path.exists():
            out.append(("1-always", path.relative_to(root).as_posix(), path.stat().st_size))

    # Orders 2 to 4: skill descriptions, skill bodies, and other skill files
    for skill in sorted(p for p in skills.iterdir() if p.is_dir()):
        main = skill / "SKILL.md"
        if main.exists():
            text = main.read_text(encoding="utf-8")
            desc, fm_size = frontmatter(text)
            out.append(("2-description", f"{skill.name}:description", len(desc.encode())))
            out.append(("3-skill-body", main.relative_to(root).as_posix(), len(text.encode())))
            out.append(("3-frontmatter", f"{skill.name}:frontmatter", fm_size))
        for path in sorted(skill.rglob("*")):
            if path.is_file() and path.name != "SKILL.md" and path.suffix in TEXT_SUFFIXES:
                out.append(("4-on-demand", path.relative_to(root).as_posix(), path.stat().st_size))

    # Order 5: hook files
    hooks = root / "framework" / "hooks"
    if hooks.exists():
        for path in sorted(hooks.glob("*")):
            if path.is_file():
                out.append(("5-hooks", path.relative_to(root).as_posix(), path.stat().st_size))
    return out


# Add the bytes of each load order
def totals(data: list[tuple[str, str, int]]) -> dict[str, int]:
    result: dict[str, int] = {}
    for order, _, size in data:
        result[order] = result.get(order, 0) + size
    return result


# Read a baseline TSV file into the same rows
def read_baseline(path: Path) -> list[tuple[str, str, int]]:
    with path.open(encoding="utf-8", newline="") as handle:
        reader = csv.reader(handle, delimiter="\t")
        next(reader, None)
        return [(order, name, int(size)) for order, name, size in reader]


# Show the totals, or write all rows as the baseline
def cmd_measure(args: argparse.Namespace) -> int:
    data = rows()
    if args.write:
        with open(args.write, "w", encoding="utf-8", newline="") as handle:
            writer = csv.writer(handle, delimiter="\t", lineterminator="\n")
            writer.writerow(["order", "file", "bytes"])
            writer.writerows(data)
        print(f"Wrote {len(data)} rows to {args.write}")
        return 0
    for order, size in sorted(totals(data).items()):
        print(f"{order}\t{size}")
    return 0


# Show the change for each load order and each changed file
def cmd_compare(args: argparse.Namespace) -> int:
    path = Path(args.baseline)
    if not path.exists():
        print(f"No baseline at {path}. Run: measure --write {path}")
        return 1
    before = read_baseline(path)
    now = rows()

    # Totals for each load order
    old_totals, new_totals = totals(before), totals(now)
    print("order\tbaseline\tnow\tchange")
    for order in sorted(set(old_totals) | set(new_totals)):
        old, new = old_totals.get(order, 0), new_totals.get(order, 0)
        print(f"{order}\t{old}\t{new}\t{new - old:+d}")

    # Each file that changed, was added, or was removed
    old_files = {(o, n): s for o, n, s in before}
    new_files = {(o, n): s for o, n, s in now}
    changed = []
    for key in sorted(set(old_files) | set(new_files)):
        old, new = old_files.get(key, 0), new_files.get(key, 0)
        if old != new:
            changed.append(f"{key[0]}\t{key[1]}\t{old}\t{new}\t{new - old:+d}")
    print()
    if changed:
        print("order\tfile\tbaseline\tnow\tchange")
        print("\n".join(changed))
    else:
        print("No file changed since the baseline.")
    return 0


# Fail when the "Open items" section has text other than "None."
def cmd_open_items(args: argparse.Namespace) -> int:
    path = Path(args.file)
    text = path.read_text(encoding="utf-8")
    match = re.search(r"^## Open items\s*\n(.*?)(?=^## |\Z)", text, re.M | re.S)
    if not match:
        print(f"FAIL {path}: no '## Open items' section.")
        return 1
    body = match.group(1).strip()
    if body != "None.":
        print(f"FAIL {path}: open items. Before the merge, make a GitHub issue for each, then write 'None.'")
        return 1
    print(f"PASS {path}: no open items.")
    return 0


# Read the command line and run one command
def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Measure the framework text that agents load.")
    sub = parser.add_subparsers(dest="command", required=True)

    measure = sub.add_parser("measure", help="Show the bytes for each load order.")
    measure.add_argument("--write", help="Write all rows to this TSV file.")
    measure.set_defaults(func=cmd_measure)

    compare = sub.add_parser("compare", help="Compare the framework now to the baseline.")
    compare.add_argument("--baseline", default=str(BASELINE))
    compare.set_defaults(func=cmd_compare)

    open_items = sub.add_parser("open-items", help="Fail when token-review.md has open items.")
    open_items.add_argument("--file", default=str(REVIEW))
    open_items.set_defaults(func=cmd_open_items)

    args = parser.parse_args(argv)
    return args.func(args)


if __name__ == "__main__":
    sys.exit(main())
