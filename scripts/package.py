#!/usr/bin/env python3
"""Pack each skill into a zip in the shape that claude.ai accepts as an uploaded skill.

English skills become dist/<name>.zip and Japanese skills dist/<name>-ja.zip. Each archive holds a single
top-level folder named after the skill, with SKILL.md inside it, so both languages install under the same name.
Usage: python3 scripts/package.py
"""
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SOURCES = [(ROOT / "skills", ""), (ROOT / "skills-ja", "-ja")]
DIST_DIR = ROOT / "dist"


def package(skill_dir, suffix):
    archive_path = DIST_DIR / f"{skill_dir.name}{suffix}.zip"
    with zipfile.ZipFile(archive_path, "w", zipfile.ZIP_DEFLATED) as archive:
        for file_path in sorted(skill_dir.rglob("*")):
            if file_path.is_file():
                archive.write(file_path, Path(skill_dir.name) / file_path.relative_to(skill_dir))
    return archive_path


def main():
    DIST_DIR.mkdir(exist_ok=True)
    for source_dir, suffix in SOURCES:
        for skill_dir in sorted(path for path in source_dir.iterdir() if path.is_dir()):
            print(package(skill_dir, suffix).relative_to(ROOT))
    return 0


if __name__ == "__main__":
    sys.exit(main())
