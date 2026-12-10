#!/usr/bin/env python3
"""Validate rstack skill folders using only the Python standard library."""

from __future__ import annotations

import re
import sys
from pathlib import Path
from urllib.parse import unquote, urlparse

ROOT = Path(__file__).resolve().parent.parent
NAME_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
LINK_RE = re.compile(r"!?\[[^\]]*\]\(([^)]+)\)")


def parse_frontmatter(text: str, path: Path, errors: list[str]) -> dict[str, str]:
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        errors.append(f"{path}: missing opening frontmatter delimiter")
        return {}
    try:
        end = next(i for i in range(1, len(lines)) if lines[i].strip() == "---")
    except StopIteration:
        errors.append(f"{path}: missing closing frontmatter delimiter")
        return {}

    values: dict[str, str] = {}
    for line in lines[1:end]:
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        if ":" not in line:
            errors.append(f"{path}: invalid frontmatter line: {line!r}")
            continue
        key, value = line.split(":", 1)
        key = key.strip()
        value = value.strip().strip('"').strip("'")
        if key in values:
            errors.append(f"{path}: duplicate frontmatter key: {key}")
        values[key] = value
    return values


def check_links(path: Path, errors: list[str]) -> None:
    text = path.read_text(encoding="utf-8")
    # Ignore fenced examples so template links do not become false failures.
    text = re.sub(r"```.*?```", "", text, flags=re.S)
    for raw in LINK_RE.findall(text):
        target = raw.strip().split()[0].strip("<>")
        parsed = urlparse(target)
        if parsed.scheme or target.startswith(("#", "mailto:")):
            continue
        local = unquote(parsed.path)
        if not local:
            continue
        resolved = (path.parent / local).resolve()
        if not resolved.exists():
            errors.append(f"{path}: broken local link: {target}")


def main() -> int:
    errors: list[str] = []
    skills = sorted(p.parent for p in ROOT.glob("*/SKILL.md"))
    if not skills:
        print("No root skill folders found", file=sys.stderr)
        return 1

    seen: set[str] = set()
    for folder in skills:
        skill_file = folder / "SKILL.md"
        text = skill_file.read_text(encoding="utf-8")
        meta = parse_frontmatter(text, skill_file, errors)
        name = meta.get("name", "")
        description = meta.get("description", "")

        if not NAME_RE.fullmatch(folder.name):
            errors.append(f"{folder}: folder name must be lowercase and hyphenated")
        if name != folder.name:
            errors.append(f"{skill_file}: name {name!r} does not match folder {folder.name!r}")
        if name in seen:
            errors.append(f"{skill_file}: duplicate skill name {name!r}")
        seen.add(name)
        if not 40 <= len(description) <= 1024:
            errors.append(
                f"{skill_file}: description must be 40 to 1024 characters "
                f"(found {len(description)})"
            )
        if "use when" not in description.lower():
            errors.append(f"{skill_file}: description should say when to use the skill")

        for markdown in folder.rglob("*.md"):
            check_links(markdown, errors)

    for markdown in [ROOT / "README.md", ROOT / "AGENTS.md", ROOT / "CLAUDE.md",
                     ROOT / "ARCHITECTURE.md", ROOT / "docs" / "adding-skills.md"]:
        if markdown.exists():
            check_links(markdown, errors)

    if errors:
        print("Skill validation failed:", file=sys.stderr)
        for error in errors:
            print(f"- {error}", file=sys.stderr)
        return 1

    print(f"Validated {len(skills)} skills: {', '.join(p.name for p in skills)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
