# Developer Framework

<img src=".github/images/developer-framework-banner.jpg" width="1024" alt="Developer Framework: skills, role agents, and rules for AI-assisted software projects. The developer, reviewer, QA, and security agents connect to one framework.">

[![License: MIT](https://img.shields.io/badge/license-MIT-blue)](LICENSE)
[![Version 0.2.0-dev](https://img.shields.io/badge/version-0.2.0--dev-orange)](CHANGELOG.md)
[![Claude Code](https://img.shields.io/badge/works%20with-Claude%20Code-d97757)](https://docs.anthropic.com/en/docs/claude-code)
[![Codex](https://img.shields.io/badge/works%20with-Codex-412991)](https://developers.openai.com/codex)
[![Python 3.10 or later](https://img.shields.io/badge/python-3.10%2B-3776ab)](https://www.python.org/downloads/)
[![54 skills](https://img.shields.io/badge/skills-54-2ea44f)](framework/skills/)

**New to coding with AI agents? Start here.**

Agents such as Claude Code and Codex can write a feature in minutes. Without a plan, they also skip steps. They write code before anyone agrees on what it must do. They review their own work. They call a task done before anyone tests it.

This framework gives your agents the habits of a good software team, from the first requirement to the release.

## Quick start

Open your project in your code editor or terminal. Start Claude Code or Codex, and tell the agent:

```text
Set up this project with the instructions at https://github.com/ext237/developer-framework/blob/main/START_HERE.md
```

The agent asks you a few questions, shows you the install plan, and installs only after you approve. [Getting started](#getting-started) has the full steps.

## Overview

- **Plan first.** Agents write the requirements, the test cases, and the task list before the code. Milestone 1 holds the smallest set of features that does the core job. You approve its milestone size: the number of features, requirements, and tasks. The plans have no deadlines. Scheduling stays with the project manager.
- **Separate duties.** The agent that writes the code never reviews it. A separate reviewer, QA tester, and security tester check each change at merge, when you request each review. Asking to merge does not start them. They do not run after each task. An optional performance agent proves faster code with a benchmark.
- **Show the checks.** Agents run the checks for the files they changed. They report each check as PASS, FAIL, or NOT RUN, with the reason.
- **Ready for the web.** Pages are built for a formal WCAG 2.2 AA accessibility review. Public sites follow search engine (SEO) rules. Each app, also a personal tool, has an accessibility target from the first release.
- **Spend tokens where the risk is.** Each task has a model tier, from `t0` (the lowest tier) to `t4` (security code only). One file, `models.json`, names the models and the runtime of each tier. Every run's start time, duration, model, tokens, and result go to `agent-logs/activity.csv`, for a spreadsheet. A new model is on probation until it finishes 3 clean tasks. Each task has a run limit: 3 agent runs for `t0` to `t2`, 5 for `t3` and `t4`. Past it, the coordinator asks you to continue, simplify, or defer.
- **You stay in charge.** Agents ask you before they install a tool, change a permission, or merge a change.
- **Rules that hold in Claude Code.** Optional hooks block a role agent from edits that it does not own, from `git push`, and from secrets files. The coordinator gets a confirm prompt for each push, merge, and settings change. It also gets one for each edit of a skill, an agent, a hook file, or an Approved spec. A role agent cannot edit an Approved spec. When the session stops, the integrity check tells you about each such file that changed without a confirmed edit. Nobody reads secrets files. The hooks format each changed file. Before an agent stops, they run lint and the skill checkers. At each stop, they record the token use in `.claude/hooks/state/usage.jsonl`.

For developers who use Claude Code or Codex, alone or in a team. Setup installs only the skills that your project needs. You do not copy this repository into your project.

The checkers find measurable problems only. They do not prove that a project is secure, accessible, or meets its performance budget.

**Version:** `0.2.0-dev` (development)
**Last updated:** December 11, 2026

Repository: [`ext237/developer-framework`](https://github.com/ext237/developer-framework).
Maintained by Joe Lippeatt, [24Moves.com](https://24moves.com).

## Requirements

- Claude Code or Codex, on your computer, in a terminal or a code editor. A chat website cannot do the setup.
- Python 3.10 or later. The setup script and the document checkers use it.
- Git, for a project in Git.

Setup can ask to install tools for your project. The tools depend on your answers. Examples:

| Project type | Examples |
| --- | --- |
| Each project | Git, Python 3.10 or later |
| Python | Ruff, mypy, pytest, pip-audit |
| JavaScript or TypeScript | Node.js, ESLint, Prettier, Vitest |
| PHP | Composer, PHP_CodeSniffer, PHPStan, PHPUnit |
| WordPress | The PHP and web tools, and Docker Desktop, wp-env, WP-CLI, WordPress Coding Standards |
| Web pages | Playwright and its Chromium browser (about 150 MB), axe, Lighthouse |
| Security checks | Gitleaks, Semgrep, ZAP |
| Containers and CI | Docker, hadolint, actionlint, zizmor |
| Lua | luacheck, StyLua, Lua Language Server, busted |
| Thunderbird add-ons | Thunderbird (release and ESR), web-ext |
| Lightroom Classic plug-ins | Lightroom Classic, the Lightroom Classic SDK, LuaJIT |

The full list for each skill is in its `tools.json` file. The agent shows you each tool that is missing, with its site and its install command. It installs only the tools that you approve.

## Getting started

1. Open your project folder in your code editor or terminal, and start Claude Code or Codex.
2. Tell the agent: "Set up this project with the instructions at https://github.com/ext237/developer-framework/blob/main/START_HERE.md"
3. Answer the agent's questions, and approve the install plan.
4. Read `framework-docs/working-with-agents.md` in your project. It tells you how to work with the agents.

For an existing project, setup does not change the application code. [START_HERE.md](START_HERE.md) has the details.

## Use a skill in a chat app

You can use some skills in the web or desktop version of a chat app, with no project folder. Now: the `brand` skill, for brand websites, images, copy, social posts, and print.
The [`framework/chat-skills/`](framework/chat-skills/) folder has two versions of each skill:

| File | Use it when |
| --- | --- |
| [`framework/chat-skills/brand.skill`](framework/chat-skills/brand.skill) | The chat app accepts skill files, such as Claude |
| [`framework/chat-skills/brand-skill.md`](framework/chat-skills/brand-skill.md) | Each other chat app. The file holds the full skill. |

Give the app your brand brief too. Start a new brief from the [brief template](framework/skills/brand/assets/brand-brief-template.md).

1. **The app accepts skills:** add `brand.skill` as a skill. The app loads it for brand work. Attach the brief to the chat.
2. **The app has projects:** add `brand-skill.md` and the brief to the project files. Examples: ChatGPT Projects, Gemini Gems, and Claude Projects. Paste the instructions below into the project instructions.
3. **Each other chat app:** attach `brand-skill.md` and the brief to the chat. Paste the instructions below at the start of the chat.

```text
Use the attached brand skill (brand-skill.md) for this work.
Read the SKILL.md part first. Then read only the reference part for this kind of work.
Use the attached brand brief. Do not invent anything that the brief does not say. Ask me.
Before you answer, do the generic defaults check and the swap test. Tell me the results.
```

### Link to the skill

An app that can read web pages can read the skill from its link. Then you do not attach the skill file. This works only when this repository is public.

```text
Read the brand skill at https://raw.githubusercontent.com/ext237/developer-framework/main/framework/chat-skills/brand-skill.md
and use it for this work. Read the SKILL.md part first. Then read only the reference part for this kind of work.
Use the attached brand brief. Do not invent anything that the brief does not say. Ask me.
Before you answer, do the generic defaults check and the swap test. Tell me the results.
```

When the app cannot read the link, attach the file. For the same rules each time, put a release tag in the link in place of `main`.

## Documentation

| Document | Contents |
| --- | --- |
| [START_HERE.md](START_HERE.md) | How to set up a project |
| [framework/manual.md](framework/manual.md) | How the framework works, for people. It covers when the checks run, what each script does, the check IDs, missing tools, the writing check, and how to add your own test |
| [setup/README.md](setup/README.md) | The install procedure that the agent follows, and how to update an install |
| [CHANGELOG.md](CHANGELOG.md) | Release changes |
| [CONTRIBUTING.md](CONTRIBUTING.md) | How to change this framework |
| [maintenance/README.md](maintenance/README.md) | Checks, tests, and evaluation runs for this repository |
| [maintenance/REFERENCES.md](maintenance/REFERENCES.md) | The sources behind the framework's rules: standards, platform documents, and articles. Read it to learn how the framework was made |

## Project map

| Path | Contents |
| --- | --- |
| [`START_HERE.md`](START_HERE.md) | The setup entry point. Give its link to your agent |
| [`AGENTS.md`](AGENTS.md) | The instructions for agents that work on this repository |
| [`framework/skills/`](framework/skills/) | The skills, in the Agent Skills format. Each skill has its rules, templates in `assets/`, checkers in `scripts/`, and tools in `tools.json` |
| [`framework/agents/`](framework/agents/) | The role agents (developer, reviewer, QA, security, performance). `build_agents.py` writes the agent files for Claude Code and Codex. `models.json` names the model of each tier |
| [`framework/hooks/`](framework/hooks/) | The Claude Code hooks, their rules in `checks.json`, and the settings template. Setup installs them when the owner selects them |
| [`framework/chat-skills/`](framework/chat-skills/) | The chat versions of some skills, for chat apps. `maintenance/scripts/bundle_skills.py` builds them. Do not edit them. Setup does not copy them into projects |
| [`setup/`](setup/) | The setup script, the questions, and the templates. It stays in this repository |
| [`maintenance/`](maintenance/) | Work on this repository only: checks, tests, and evaluation runs |
| [`.github/`](.github/) | The issue and pull request templates, and the images for this file |

Never copy the `maintenance/` and `setup/` folders into an installed project. Setup copies only the selected skills and agents. Zip downloads of this repository leave out both folders.

## License

The framework uses the [MIT License](LICENSE). Copyright (c) 2026 Joe Lippeatt.

When you copy a skill or a file, keep its license and copyright lines. Each `SKILL.md` has them in its front matter. Each script and each UI component file has them at the top.

### Third-party notices

1. The framework includes no third-party code, fonts, or images.
2. The skills name outside tools in their `tools.json` files. A project installs each tool with the owner's approval, under the tool's own license.
3. The `asd-ste100` skill is based on ASD-STE100 Issue 9. The skill is not the standard. The standard and its dictionary belong to ASD, at [asd-ste100.org](https://www.asd-ste100.org/).
4. The tests in `maintenance/` use Playwright (Apache License 2.0) and axe-core (Mozilla Public License 2.0). Neither is part of the framework. The zip downloads leave out `maintenance/`.

## Contact

Use the [issue tracker](https://github.com/ext237/developer-framework/issues) for questions and defects. Do not put a security problem in a public issue. Contact the repository owner on GitHub.
