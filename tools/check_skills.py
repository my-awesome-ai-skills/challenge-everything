#!/usr/bin/env python3
"""Validate every skill in skills/ against the repository's portability rules."""

from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILLS = ROOT / "skills"
ABSOLUTE = re.compile(r"(/home/|/Users/|/workspace/|/tmp/|[A-Z]:\\\\)")
BANNED = ("TODO", "FIXME", "lorem ipsum")


def frontmatter(text: str) -> dict[str, str]:
    if not text.startswith("---\n"):
        return {}
    end = text.find("\n---", 4)
    if end == -1:
        return {}
    block = text[4:end]
    data: dict[str, str] = {}
    for line in block.splitlines():
        if ":" in line and not line.startswith((" ", "\t", "-")):
            key, _, value = line.partition(":")
            data[key.strip()] = value.strip()
    return data


def referenced_files(text: str) -> set[str]:
    return set(re.findall(r"`((?:references|assets)/[\w./-]+\.md)`", text))


def check(skill: Path) -> list[str]:
    errors: list[str] = []
    skill_md = skill / "SKILL.md"
    if not skill_md.exists():
        return [f"{skill.name}: missing SKILL.md"]

    text = skill_md.read_text(encoding="utf-8")
    meta = frontmatter(text)

    for key in ("name", "version", "description"):
        if not meta.get(key):
            errors.append(f"{skill.name}: missing '{key}' in frontmatter")
    if meta.get("name") and meta["name"] != skill.name:
        errors.append(f"{skill.name}: name '{meta['name']}' does not match the folder")
    if len(meta.get("description", "")) > 1024:
        errors.append(f"{skill.name}: description exceeds 1024 characters")

    if not (skill / "CHANGELOG.md").exists():
        errors.append(f"{skill.name}: missing CHANGELOG.md")

    for ref in referenced_files(text):
        if not (skill / ref).exists():
            errors.append(f"{skill.name}: broken reference '{ref}'")

    for match in ABSOLUTE.finditer(text):
        errors.append(f"{skill.name}: absolute path '{match.group(0)}'")
    for word in BANNED:
        if word.lower() in text.lower():
            errors.append(f"{skill.name}: banned placeholder '{word}'")

    if len(text.split()) < 200:
        errors.append(f"{skill.name}: SKILL.md is too thin (< 200 words)")

    return errors


def main() -> int:
    if not SKILLS.exists():
        print("no skills/ directory", file=sys.stderr)
        return 1

    skills = sorted(p for p in SKILLS.iterdir() if p.is_dir())
    if not skills:
        print("no skills found", file=sys.stderr)
        return 1

    errors: list[str] = []
    for skill in skills:
        found = check(skill)
        status = "ok" if not found else "FAIL"
        print(f"{status:4} {skill.name}")
        errors.extend(found)

    if errors:
        print("\n" + "\n".join(errors), file=sys.stderr)
        print(f"\n{len(errors)} problem(s)", file=sys.stderr)
        return 1

    print(f"\n{len(skills)} skill(s) valid")
    return 0


if __name__ == "__main__":
    sys.exit(main())
