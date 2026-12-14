# Agent instructions: Developer Framework

This repository is the source of the Developer Framework. Read this file before you change the repository.
Projects do not get this file. Setup writes a project's `AGENTS.md` from [setup/templates/AGENTS-template.md](setup/templates/AGENTS-template.md).

## Folders

| Path | Contents | Read first |
| --- | --- | --- |
| `framework/skills/` | The skills that setup installs in projects | [framework/skill-format.md](framework/skill-format.md) |
| `framework/agents/` | The role agents: developer, reviewer, QA, security, security validator, and performance | `build_agents.py` |
| `framework/hooks/` | The Claude Code hooks, their rules, and the settings template that setup installs | `hooks.py` |
| `setup/` | The install procedure, the questions, and the templates. Never copied into a project. | [setup/README.md](setup/README.md) |
| `maintenance/` | Checks, tests, and evaluation runs for this repository. Never copied into a project. | [maintenance/README.md](maintenance/README.md) |

## Start of a session

At the start of each session, run `gh issue list --state open`. When issues are open, list them for the owner. List the lessons from projects separately, and do their triage first. [maintenance/lessons.md](maintenance/lessons.md) has the steps. Ask which issues to work on today.

## Rules

1. Apply the "Trust and tool use" rules in [the AGENTS template](setup/templates/AGENTS-template.md) to this repository too.
2. Read the skill and the files near it before you change a rule. Change an existing skill before you add a new skill.
3. Write all text with the [asd-ste100 skill](framework/skills/asd-ste100/SKILL.md).
4. Run only the checks for the files that you changed. Use the "Check a change" table in [maintenance/README.md](maintenance/README.md). Run the full set one time, before a merge.
5. Report each check: PASS, FAIL with the reason, or NOT RUN with the reason.
6. Ask the owner before you install a package or a tool. Give the dependency report from the [dependencies skill](framework/skills/dependencies/SKILL.md).
7. Get the owner's written approval before you weaken or remove a control. Controls are security rules, permissions, approval rules, accessibility rules, and required checks.
8. A separate agent or person reviews each change before the merge. Never review the work of your own session.
9. Commit, push, and merge only when the owner tells you to.
10. Add each new skill, template, and check to the `[Unreleased]` section of [CHANGELOG.md](CHANGELOG.md).
11. Before you open a pull request that changes `framework/` or `setup/templates/`, do the token review in [maintenance/token-review.md](maintenance/token-review.md).
