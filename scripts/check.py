#!/usr/bin/env python3
"""Validate every skill in both languages and keep docs/coverage.md in step with the chapters each skill cites.

skills/ holds the English skills and skills-ja/ the Japanese ones. Both must contain the same skill names,
and each pair must cite the same set of chapters in its body (the Source section is not compared).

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
SKILLS_JA_DIR = ROOT / "skills-ja"
CHAPTERS_FILE = ROOT / "docs" / "chapters.json"
COVERAGE_FILE = ROOT / "docs" / "coverage.md"

NAME_PATTERN = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
CHAPTER_PATTERNS = [
    re.compile(r"第(\d+)(?:\s*[〜~–-]\s*(\d+))?章"),
    re.compile(r"\bChs?\.\s*(\d+)(?:\s*[–-]\s*(\d+))?"),
    re.compile(r"\bChapters?\s+(\d+)(?:\s*[–-]\s*(\d+))?"),
]
SOURCE_HEADINGS = ("## Source", "## 出典")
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


def validate_skill(skill_dir, chapter_numbers):
    """Collect the problems in one skill folder so that all of them are reported in a single run."""
    problems = []
    skill_file = skill_dir / "SKILL.md"
    if not skill_file.is_file():
        return [f"{skill_file.relative_to(ROOT)} がありません"]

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
    cited = find_chapters(text)
    if not cited:
        problems.append(f"{skill_dir.name}: 出典の章番号がひとつもありません")
    unknown = cited - chapter_numbers
    if unknown:
        numbers = ", ".join(map(str, sorted(unknown)))
        problems.append(f"{skill_file.relative_to(ROOT)}: 未登録の章番号: {numbers}")
    return problems


def find_chapters(text):
    """Collect chapter numbers from citations such as 第5章, 第23〜27章, Ch. 5, Chs. 23–27, Chapter 48."""
    chapters = set()
    for pattern in CHAPTER_PATTERNS:
        for first, last in pattern.findall(text):
            start = int(first)
            end = int(last) if last else start
            chapters.update(range(start, end + 1))
    return chapters


def body_without_source(text):
    for heading in SOURCE_HEADINGS:
        if heading in text:
            return text.split(heading)[0]
    return text


def cited_chapters(skill_dir, body_only=False):
    text = (skill_dir / "SKILL.md").read_text(encoding="utf-8")
    if body_only:
        text = body_without_source(text)
    return sorted(find_chapters(text))


def compare_languages(en_dirs, ja_dirs):
    """Report skills present in only one language, and pairs whose bodies cite different chapters."""
    problems = []
    en_names = {path.name for path in en_dirs}
    ja_names = {path.name for path in ja_dirs}
    for name in sorted(en_names - ja_names):
        problems.append(f"{name}: skills-ja/ に日本語版がありません")
    for name in sorted(ja_names - en_names):
        problems.append(f"{name}: skills/ に英語版がありません")
    for name in sorted(en_names & ja_names):
        en_cited = set(cited_chapters(SKILLS_DIR / name, body_only=True))
        ja_cited = set(cited_chapters(SKILLS_JA_DIR / name, body_only=True))
        if en_cited != ja_cited:
            only_en = sorted(en_cited - ja_cited)
            only_ja = sorted(ja_cited - en_cited)
            problems.append(f"{name}: 英語版と日本語版で引用している章が違います（英語のみ {only_en}、日本語のみ {only_ja}）")
    return problems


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
    ja_dirs = sorted(path for path in SKILLS_JA_DIR.iterdir() if path.is_dir())
    chapters = json.loads(CHAPTERS_FILE.read_text(encoding="utf-8"))
    chapter_numbers = {int(number) for number in chapters}

    problems = [
        problem
        for skill_dir in skill_dirs + ja_dirs
        for problem in validate_skill(skill_dir, chapter_numbers)
    ]
    if not problems:
        problems = compare_languages(skill_dirs, ja_dirs)
    for problem in problems:
        print(f"NG  {problem}")
    if problems:
        return 1

    coverage = render_coverage(skill_dirs, chapters)
    if write:
        COVERAGE_FILE.write_text(coverage, encoding="utf-8")
    elif not COVERAGE_FILE.exists() or COVERAGE_FILE.read_text(encoding="utf-8") != coverage:
        print("NG  docs/coverage.md が古くなっています。scripts/check.py --write を実行してください")
        return 1
    print(f"OK  {len(skill_dirs)} スキル（英語版と日本語版）を確認しました")
    return 0


if __name__ == "__main__":
    sys.exit(main())
