#!/usr/bin/env python3
"""Lightweight structural validator for SEL Agent Skills (stdlib only)."""
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
SKILLS = ROOT / "skills"
NAME_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
ERRORS = []

def fail(path: Path, message: str) -> None:
    ERRORS.append(f"{path.relative_to(ROOT)}: {message}")

def validate_skill(path: Path) -> None:
    skill_file = path / "SKILL.md"
    if not skill_file.is_file():
        fail(path, "missing SKILL.md")
        return
    text = skill_file.read_text(encoding="utf-8")
    if not text.startswith("---\n"):
        fail(skill_file, "missing YAML frontmatter opening delimiter")
        return
    parts = text.split("---", 2)
    if len(parts) < 3:
        fail(skill_file, "missing YAML frontmatter closing delimiter")
        return
    frontmatter = parts[1]
    name_match = re.search(r"(?m)^name:\s*([a-z0-9-]+)\s*$", frontmatter)
    description_match = re.search(r"(?m)^description:\s*(.+?)\s*$", frontmatter)
    if not name_match:
        fail(skill_file, "missing or invalid name field")
    else:
        name = name_match.group(1)
        if len(name) > 64 or not NAME_RE.fullmatch(name):
            fail(skill_file, "name must be 1-64 lowercase letters/numbers/hyphens")
        if name != path.name:
            fail(skill_file, f"name '{name}' must match directory '{path.name}'")
    if not description_match or not description_match.group(1).strip():
        fail(skill_file, "missing non-empty description field")
    elif len(description_match.group(1)) > 1024:
        fail(skill_file, "description exceeds 1024 characters")
    if not parts[2].strip().startswith("# "):
        fail(skill_file, "body must begin with a level-one Markdown heading")
    if len(text.splitlines()) > 500:
        fail(skill_file, "SKILL.md exceeds recommended 500-line limit")

def main() -> int:
    if not SKILLS.is_dir():
        print("ERROR: skills/ directory not found")
        return 1
    skill_dirs = sorted(p for p in SKILLS.iterdir() if p.is_dir() and not p.name.startswith("_"))
    if not skill_dirs:
        print("ERROR: no skill directories found")
        return 1
    for directory in skill_dirs:
        validate_skill(directory)
    if ERRORS:
        print("SEL Agent Skills validation: FAILED")
        for error in ERRORS:
            print(f"- {error}")
        return 1
    print(f"SEL Agent Skills validation: PASSED ({len(skill_dirs)} skills)")
    return 0

if __name__ == "__main__":
    sys.exit(main())
