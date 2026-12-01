#!/usr/bin/env python3
"""Validate every skill and keep docs/coverage.md in step with the chapters each skill cites.

Usage:
  python3 scripts/check.py            # validate only; exits 1 on any problem or stale coverage
  python3 scripts/check.py --write    # validate and regenerate docs/coverage.md
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILLS_DIR = ROOT / "skills"
CHAPTERS_FILE = ROOT / "docs" / "chapters.json"
COVERAGE_FILE = ROOT / "docs" / "coverage.md"

NAME_PATTERN = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
CHAPTER_PATTERN = re.compile(r"第(\d+)章")
MAX_NAME_LENGTH = 64
MAX_DESCRIPTION_LENGTH = 1024


def parse_frontmatter(text):
    """Return the frontmatter as a dict of plain key: value lines, or None when it is missing."""
    match = re.match(r"^---\n(.*?)\n---\n", text, re.DOTALL)
    if not match:
        return None
    fields = {}
    for line in match.group(1).splitlines():
        key, separator, value = line.partition(":")
        if separator:
            fields[key.strip()] = value.strip().strip('"')
    return fields


def validate_skill(skill_dir):
    """Collect the problems in one skill folder so that all of them are reported in a single run."""
    problems = []
    skill_file = skill_dir / "SKILL.md"
    if not skill_file.is_file():
        return [f"{skill_dir.name}: SKILL.md がありません"]

    text = skill_file.read_text(encoding="utf-8")
    fields = parse_frontmatter(text)
    if fields is None:
        return [f"{skill_dir.name}: frontmatter がありません"]

    name = fields.get("name", "")
    description = fields.get("description", "")
    if name != skill_dir.name:
        problems.append(f"{skill_dir.name}: name '{name}' がフォルダ名と一致しません")
    if not NAME_PATTERN.match(name) or len(name) > MAX_NAME_LENGTH:
        problems.append(f"{skill_dir.name}: name は64文字以内の kebab-case にしてください")
    if not description:
        problems.append(f"{skill_dir.name}: description が空です")
    if len(description) > MAX_DESCRIPTION_LENGTH:
        problems.append(f"{skill_dir.name}: description が{MAX_DESCRIPTION_LENGTH}文字を超えています")
    if "<" in description or ">" in description:
        problems.append(f"{skill_dir.name}: description に山括弧は使えません")
    if not CHAPTER_PATTERN.search(text):
        problems.append(f"{skill_dir.name}: 出典の章番号がひとつもありません")
    return problems


def cited_chapters(skill_dir):
    text = (skill_dir / "SKILL.md").read_text(encoding="utf-8")
    return sorted({int(number) for number in CHAPTER_PATTERN.findall(text)})


def render_coverage(skill_dirs, chapters):
    """Build the chapter-to-skill table so readers can see which skill draws on which chapter."""
    citations = {skill_dir.name: cited_chapters(skill_dir) for skill_dir in skill_dirs}
    lines = [
        "# 章とスキルの対応",
        "",
        "`scripts/check.py --write` が各 SKILL.md の「第N章」の記述から生成します。手で編集しないでください。",
        "",
        "| 章 | 章題 | 参照しているスキル |",
        "|---:|---|---|",
    ]
    uncited = []
    for number in range(1, len(chapters) + 1):
        users = [name for name, cited in citations.items() if number in cited]
        if not users:
            uncited.append(number)
        title = chapters[str(number)]["title"]
        lines.append(f"| {number} | {title} | {', '.join(users) or '—'} |")
    lines.append("")
    if uncited:
        lines.append(f"どのスキルからも参照されていない章: {', '.join(map(str, uncited))}")
    else:
        lines.append("全章がいずれかのスキルから参照されています。")
    lines.append("")
    return "\n".join(lines)


def main():
    write = "--write" in sys.argv[1:]
    skill_dirs = sorted(path for path in SKILLS_DIR.iterdir() if path.is_dir())
    chapters = json.loads(CHAPTERS_FILE.read_text(encoding="utf-8"))

    problems = [problem for skill_dir in skill_dirs for problem in validate_skill(skill_dir)]

    coverage = render_coverage(skill_dirs, chapters)
    if write:
        COVERAGE_FILE.write_text(coverage, encoding="utf-8")
    elif not COVERAGE_FILE.exists() or COVERAGE_FILE.read_text(encoding="utf-8") != coverage:
        problems.append("docs/coverage.md が古くなっています。scripts/check.py --write を実行してください")

    for problem in problems:
        print(f"NG  {problem}")
    if problems:
        return 1
    print(f"OK  {len(skill_dirs)} スキルを確認しました")
    return 0


if __name__ == "__main__":
    sys.exit(main())
