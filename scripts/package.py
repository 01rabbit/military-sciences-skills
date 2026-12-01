#!/usr/bin/env python3
"""Pack each skill into dist/<name>.zip, the shape that claude.ai accepts as an uploaded skill.

Each archive holds a single top-level folder named after the skill, with SKILL.md inside it.
Usage: python3 scripts/package.py
"""
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILLS_DIR = ROOT / "skills"
DIST_DIR = ROOT / "dist"


def package(skill_dir):
    archive_path = DIST_DIR / f"{skill_dir.name}.zip"
    with zipfile.ZipFile(archive_path, "w", zipfile.ZIP_DEFLATED) as archive:
        for file_path in sorted(skill_dir.rglob("*")):
            if file_path.is_file():
                archive.write(file_path, Path(skill_dir.name) / file_path.relative_to(skill_dir))
    return archive_path


def main():
    DIST_DIR.mkdir(exist_ok=True)
    skill_dirs = sorted(path for path in SKILLS_DIR.iterdir() if path.is_dir())
    for skill_dir in skill_dirs:
        print(package(skill_dir).relative_to(ROOT))
    return 0


if __name__ == "__main__":
    sys.exit(main())
