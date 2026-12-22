#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Joe Lippeatt
# SPDX-License-Identifier: MIT
# Source: https://github.com/ext237/developer-framework

"""Build the chat versions of the skills that people use in chat apps.

THIS SCRIPT IS NOT COPIED INTO PROJECTS. Only maintainers of the developer-framework repository use this script.

For each skill in CHAT_SKILLS, the script writes two files to framework/chat-skills/:
    <name>.skill      The skill folder in one zip file, for chat apps that accept skill files.
    <name>-skill.md   The skill in one Markdown file, for each other chat app, and for a link to the file.

The single file starts with SKILL.md. Then each reference and asset follows, with a "File:" heading.
The script changes each link to a file of the skill into a link to its heading in the single file.
The output is the same for the same input, so that Git shows a change only when a skill changed.

Usage:
    python3 -I maintenance/scripts/bundle_skills.py           Write the files to framework/chat-skills/.
    python3 -I maintenance/scripts/bundle_skills.py --check   Write nothing. Exit 1 when a file in framework/chat-skills/ is not current.

Exit codes: 0 = done or current, 1 = a file is not current, 2 = a skill folder does not exist.
"""

from __future__ import annotations

import argparse
import io
from pathlib import Path
import re
import sys
import zipfile

ROOT = Path(__file__).resolve().parents[2]
SKILLS = ROOT / "framework" / "skills"
DIST = ROOT / "framework" / "chat-skills"
CHAT_SKILLS = ("brand",)
FIXED_TIME = (1980, 1, 1, 0, 0, 0)
LINK = re.compile(r"\]\(([^)#\s:]+\.md)\)")
FRONT_MATTER = re.compile(r"\A(---\n.*?\n---\n)", re.S)


# Return the files of a skill, SKILL.md first, then the other files by path. Skip hidden files and caches.
def skill_files(folder: Path) -> list[Path]:
    others = sorted(path for path in folder.rglob("*") if path.is_file() and path.name != "SKILL.md"
                    and not any(part.startswith(".") or part == "__pycache__" for part in path.relative_to(folder).parts))
    return [folder / "SKILL.md"] + others


# Return the heading anchor that GitHub makes for the "File:" heading of a path.
def anchor(relative: str) -> str:
    return "file-" + re.sub(r"[^a-z0-9 -]", "", relative.lower()).replace(" ", "-")


# Return the zip file of a skill, with a fixed date on each entry.
def skill_zip(folder: Path) -> bytes:
    """The entries are stored with no compression. Compressed bytes change with the zlib version on the computer,
    and then the check in CI finds a difference in a file that did not change."""
    buffer = io.BytesIO()
    with zipfile.ZipFile(buffer, "w", zipfile.ZIP_STORED) as archive:
        for path in skill_files(folder):
            entry = zipfile.ZipInfo(f"{folder.name}/{path.relative_to(folder).as_posix()}", FIXED_TIME)
            entry.compress_type = zipfile.ZIP_STORED
            entry.external_attr = 0o644 << 16
            archive.writestr(entry, path.read_bytes())
    return buffer.getvalue()


# Return the path in the skill of a relative link in one file of the skill, or "" for a link out of the skill.
def link_target(folder: Path, path: Path, link: str) -> str:
    target = (path.parent / link).resolve()
    try:
        return target.relative_to(folder.resolve()).as_posix()
    except ValueError:
        return ""


# Return the single Markdown file of a skill.
def skill_markdown(folder: Path) -> str:
    """The front matter stays at the top, so that an app that reads it finds the name and the description."""
    files = skill_files(folder)
    names = {path.relative_to(folder).as_posix() for path in files}
    note = (f"<!-- Built by maintenance/scripts/bundle_skills.py from framework/skills/{folder.name}/. Do not edit. -->\n\n"
            f"> This file holds each file of the `{folder.name}` skill. A `File:` heading starts each file after SKILL.md.\n"
            "> A link to a file goes to its heading in this file.\n")
    parts = []
    for path in files:
        relative = path.relative_to(folder).as_posix()
        text = LINK.sub(lambda match: f"](#{anchor(target)})" if (target := link_target(folder, path, match.group(1))) in names
                        else match.group(0), path.read_text(encoding="utf-8"))
        if relative == "SKILL.md":
            match = FRONT_MATTER.match(text)
            head, body = (match.group(1), text[match.end():]) if match else ("", text)
            parts.append(head + "\n" + note + "\n" + body.strip() + "\n")
        elif path.suffix == ".md":
            parts.append(f"# File: {relative}\n\n" + text.strip() + "\n")
    return "\n---\n\n".join(parts)


# Return each output file of each chat skill: path -> bytes.
def outputs() -> dict[Path, bytes]:
    result = {}
    for name in CHAT_SKILLS:
        folder = SKILLS / name
        if not (folder / "SKILL.md").is_file():
            raise FileNotFoundError(f"no skill folder {folder}")
        result[DIST / f"{name}.skill"] = skill_zip(folder)
        result[DIST / f"{name}-skill.md"] = skill_markdown(folder).encode("utf-8")
    return result


def main() -> int:
    parser = argparse.ArgumentParser(description="Build the chat versions of the skills in framework/chat-skills/.")
    parser.add_argument("--check", action="store_true", help="write nothing; exit 1 when a file is not current")
    args = parser.parse_args()
    try:
        files = outputs()
    except FileNotFoundError as error:
        print(f"ERROR {error}", file=sys.stderr)
        return 2
    stale = [path for path, data in files.items() if not path.is_file() or path.read_bytes() != data]
    if args.check:
        for path in stale:
            print(f"STALE {path.relative_to(ROOT)}: run python3 -I maintenance/scripts/bundle_skills.py")
        print(f"BUNDLE CHECK: {len(files)} files; {len(stale)} not current.")
        return 1 if stale else 0
    DIST.mkdir(exist_ok=True)
    for path in stale:
        path.write_bytes(files[path])
        print(f"WRITE  {path.relative_to(ROOT)}")
    print(f"BUNDLE: {len(files)} files; {len(stale)} written.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
