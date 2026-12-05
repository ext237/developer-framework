# Developer Framework

## Overview

Skills, role agents, and rules that let AI coding agents build and maintain a software project with you. For developers who use Claude Code or Codex.

**Version:** `0.2.0-dev` (development)
**Last updated:** December 4, 2026

Repository: [`ext237/developer-framework`](https://github.com/ext237/developer-framework).
Maintained by Joe Lippeatt, [24Moves.com](https://24moves.com).

Setup installs only the skills that your project needs. You do not copy this repository into your project.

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

The full list for each skill is in its `tools.json` file. The agent shows you each tool that is missing, with its site and its install command. It installs only the tools that you approve.

## Getting started

1. Open your project folder in your code editor or terminal, and start Claude Code or Codex.
2. Tell the agent: "Set up this project with https://github.com/ext237/developer-framework/blob/main/START_HERE.md"
3. Answer the agent's questions, and approve the install plan.
4. Read `docs/WORKING-WITH-AGENTS.md` in your project. It tells you how to work with the agents.

For an existing project, setup does not change the application code. [START_HERE.md](START_HERE.md) has the details.

## Documentation

| Document | Contents |
| --- | --- |
| [START_HERE.md](START_HERE.md) | How to set up a project |
| [setup/README.md](setup/README.md) | The install procedure that the agent follows, and how to update an install |
| [CHANGELOG.md](CHANGELOG.md) | Release changes |
| [CONTRIBUTING.md](CONTRIBUTING.md) | How to change this framework |
| [maintenance/README.md](maintenance/README.md) | Checks, tests, and evaluation runs for this repository |

## Project map

| Path | Contents |
| --- | --- |
| [`START_HERE.md`](START_HERE.md) | The setup entry point. Give its link to your agent |
| [`AGENTS.md`](AGENTS.md) | The instructions for agents that work on this repository |
| [`framework/skills/`](framework/skills/) | The skills, in the Agent Skills format. Each skill has its rules, templates in `assets/`, checkers in `scripts/`, and tools in `tools.json` |
| [`framework/agents/`](framework/agents/) | The role agents (developer, reviewer, QA, security), and `build_agents.py`, which writes the agent files for Claude Code and Codex |
| [`setup/`](setup/) | The setup script, the questions, and the templates. It stays in this repository |
| [`maintenance/`](maintenance/) | Work on this repository only: checks, tests, and evaluation runs |

Never copy the `maintenance/` and `setup/` folders into an installed project. Setup copies only the selected skills and agents. Zip downloads of this repository leave out both folders.

The checkers find measurable problems only. They do not prove that a project is secure, accessible, or meets its performance budget.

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
