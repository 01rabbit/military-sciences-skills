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


def package(skill_dir, archive_path):
    with zipfile.ZipFile(archive_path, "w", zipfile.ZIP_DEFLATED) as archive:
        for file_path in sorted(skill_dir.rglob("*")):
            if file_path.is_file():
                archive.write(file_path, Path(skill_dir.name) / file_path.relative_to(skill_dir))


def main():
    archives = {}
    for source_dir, suffix in SOURCES:
        for skill_dir in sorted(path for path in source_dir.iterdir() if path.is_dir()):
            archive_path = DIST_DIR / f"{skill_dir.name}{suffix}.zip"
            if archive_path in archives:
                first = archives[archive_path].relative_to(ROOT)
                second = skill_dir.relative_to(ROOT)
                print(f"Duplicate ZIP name {archive_path.name}: {first}, {second}", file=sys.stderr)
                return 1
            archives[archive_path] = skill_dir

    DIST_DIR.mkdir(exist_ok=True)
    for archive_path, skill_dir in archives.items():
        package(skill_dir, archive_path)
        print(archive_path.relative_to(ROOT))
    return 0


if __name__ == "__main__":
    sys.exit(main())
