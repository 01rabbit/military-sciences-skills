# military-sciences-skills

![50 chapters of military science, 9 skills for security operations](docs/banner.png)

English | [日本語](README.ja.md)

A set of Claude skills that turns research from the military sciences into working procedures for security teams.

The source is the *Handbook of Military Sciences* (edited by Anders McD Sookermany, Springer, 2026), a 50-chapter open-access reference released under CC BY 4.0. It covers operations, intelligence, military history, civil-military relations, military psychology, leadership, defense economics, logistics, and military design. Many of the problems that SOC and CSIRT teams, threat analysts, and security leaders deal with have long been studied by militaries: how to spread a small team and a limited toolset across too many demands, how to oversee units that hold a lot of power, how to keep people working well under sustained stress. These skills turn the book's findings into questions and steps for that kind of work. Every chapter is cited by at least one skill; see [docs/coverage.md](docs/coverage.md).

> **The skill text is written in Japanese.** Claude reads it without trouble and can answer in English, but if you want to read or edit the skills yourself, expect Japanese.

## Skills

| Skill | Use it when you need to |
|---|---|
| [military-sciences-lens](skills/military-sciences-lens/SKILL.md) | Apply concepts from the military sciences as an analytical lens to CTI, threat analysis, attribution, operation and countermeasure design, or a decision review |
| [wicked-problem-design](skills/wicked-problem-design/SKILL.md) | Reframe a problem whose definition itself is unsettled, such as a defensive posture review or a technology strategy, using military design methods |
| [scarce-capability-operations](skills/scarce-capability-operations/SKILL.md) | Design operations for a SOC or CSIRT with limited people and tools: allocating scarce capability, centralized versus decentralized command, planned versus dynamic response, working with partners, alert and screen design |
| [high-stress-team-ops](skills/high-stress-team-ops/SKILL.md) | Design training and exercises for teams under high stress, prevent burnout and attrition, and check for ethical drift |
| [security-team-leadership](skills/security-team-leadership/SKILL.md) | Think through leadership, cohesion, informal leaders and subcultures, diversity and inclusion, surge staffing with part-time or on-call responders, work and family, and tabletop exercises |
| [people-and-hybrid-org](skills/people-and-hybrid-org/SKILL.md) | Design nudges for awareness and compliance, analyze attrition, hiring, and workforce data, and design organizations that mix employees, contractors, and outside vendors |
| [security-function-governance](skills/security-function-governance/SKILL.md) | Decide how executives and oversight bodies control, and take advice from, powerful security functions such as privileged administrators, red teams, SOCs, and internal investigators |
| [security-resource-economics](skills/security-resource-economics/SKILL.md) | Explain and compare security budgets, design outcome metrics, analyze cost sharing and free riding in shared defense, and keep resources and accountability in check, including at vendors |
| [evidence-and-case-inquiry](skills/evidence-and-case-inquiry/SKILL.md) | Draw lessons from past incidents and historical cases, read an adversary's narratives and strategic culture, design studies of people and organizations, and check the assumptions behind your own analysis |

## How the skills are written

Each skill keeps two things apart: what the book says, and how that applies to security work. Claims and figures from the book carry their chapter number. Applications to security practice are marked 「（類推）」, meaning "by analogy." Findings from military research do not automatically hold for a corporate security team, so the skills also tell Claude to keep this distinction in its answers.

Figures and research results were checked against the book's text before they were included. If you find an error, please open an issue.

## Installation

### claude.ai

Download the zip for the skill you want from [Releases](../../releases) and upload it from the skills section of Claude's settings. To build the zips yourself:

```sh
python3 scripts/package.py   # writes dist/<skill-name>.zip
```

### Claude Code

Copy the folders under `skills/` into a skills directory:

```sh
cp -r skills/* ~/.claude/skills/                # available in all your projects
cp -r skills/* <your-project>/.claude/skills/   # available in one project only
```

## Repository layout

```
skills/<skill-name>/SKILL.md   the skills
docs/chapters.json             chapter titles and per-chapter copyright holders
docs/coverage.md               chapter-to-skill table (generated)
scripts/check.py               validates frontmatter and regenerates the table
scripts/package.py             builds one zip per skill
```

After adding or changing a skill, run `python3 scripts/check.py --write` to refresh the table. GitHub Actions runs the same check on every pull request, and pushing a tag that starts with `v` publishes a release with the zips attached.

## Caveats

These skills are meant to help think through how security work is organized and analyzed. They do not teach military operations or attack techniques. The book studies armed forces, and applying it to security teams is the author's interpretation. Before relying on a skill for an important decision, check the cited chapter.

## Source and license

Sookermany, A. M. (ed.) *Handbook of Military Sciences*. Springer Nature Switzerland, 2026. https://doi.org/10.1007/978-3-030-27279-1 (CC BY 4.0)

This repository is an adaptation that summarizes and reorganizes the book, and it is also released under [CC BY 4.0](LICENSE). [NOTICE.md](NOTICE.md) lists the copyright holder of each chapter and the changes made to the original. This is a personal project with no affiliation with the book's authors, editor, or publisher.
