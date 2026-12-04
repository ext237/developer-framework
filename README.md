# Developer Framework

## Overview

Project-specific instructions, standards, and verification workflows for AI-assisted software development.

**Version:** `2.0.0-dev` (development)
**Last updated:** December 4, 2026

Repository: [`ext237/developer-framework`](https://github.com/ext237/developer-framework).

**[Start a new or existing project with an LLM](START_HERE.md).**

This repository is a source catalog, not a complete project that developers must copy. The setup agent installs only the instructions, tools, and configuration needed for the target project.

## Requirements

Use an LLM with approved access to the target project. Git is optional for installed projects.
Selected checkers need their documented Python, PHP, or Node.js runtimes.
See [installation and prerequisites](INSTALL.md).

## Getting started

1. Open [`START_HERE.md`](START_HERE.md) in an LLM with access to your target repository.
2. Follow the short setup interview to confirm the repository, technologies, coding conventions, agent roles, review permissions, and test requirements.
3. The setup agent selects the relevant skills, role agents, and tools, and writes project-specific documents.
4. The agent checks setup readiness and verifies only the Git, CI, and branch-control settings approved for the target project.
5. Check out the approved repository configuration locally. Direct ordinary coding agents to the installed `AGENTS.md`.

## Add to an existing project

1. Open [`START_HERE.md`](START_HERE.md) with an LLM that can inspect the existing project. Request **existing-project adoption**.
2. The agent inventories current code, tools, `AGENTS.md`, project conventions, and existing tests. It selects only applicable framework guidance and proposes a reviewable installation plan.
3. Approve the specific additions and changes. The agent installs the selected skills and role agents. It merges them with the existing instructions, and checks the installed paths and tools.

**No bulk refactoring or reformatting:** Existing application code and configuration remain unchanged unless separately approved. Adoption can be incremental, and `maintenance/` is never installed in the target project.

Do not copy `maintenance/` or its tests into a working project. Project-specific checks run in that project using selected tools from `framework/`. Existing code is not reformatted by project setup. Legacy code changes need a separate, approved task.

## Documentation

- [Installation](INSTALL.md)
- [Release changes](CHANGELOG.md)
- [Project map](PROJECT_MAP.md)
- [Dependency register](DEPENDENCY_REGISTER.md)
- [Third-party notices](THIRD_PARTY_NOTICES.md)
- [Contribution guidance](CONTRIBUTING.md)
- [User setup guide](START_HERE.md)
- [Repository documentation skill](framework/skills/docs-repository/SKILL.md)

## Source catalog

| Location | Purpose |
| --- | --- |
| [`START_HERE.md`](START_HERE.md) | Public LLM setup entry point. |
| [`AGENTS.md`](AGENTS.md) | Role selection entry point for agents. |
| [`framework/skills/`](framework/skills/) | The skills in the Agent Skills format: languages, platforms, documents, reviews, and tests. Each skill keeps its templates in `assets/`, its checkers in `scripts/`, and its tool list in `tools.json`. |
| [`framework/agents/`](framework/agents/) | The role agents (developer, reviewer, QA, security), and `build_agents.py`, which writes the agent files for Claude Code and Codex. |
| [`setup/`](setup/) | The installer that adds the selected skills and agents to a project. It stays in this repository. |
| [`.github/`](.github/) | Optional issue and PR templates for this source repository; no mandatory CI or branch enforcement. |
| [`maintenance/`](maintenance/) | For work on this repository only: its checks, tests, and evaluation runs. Never installed in a project. |

The setup agent selects the skills relevant to each target project. See the [setup procedure](START_HERE.md).

Each language skill holds its formatter and linter configuration templates in `assets/`.

## Project verification

Select local-directory, Git, or Git-with-CI verification during setup.
The coordinator selects the checks with the [CI guide](framework/skills/team-workflow/references/ci.md) and the [definition-of-done skill](framework/skills/definition-of-done/SKILL.md).
Required checks in the target project's approved plan must actually run. The project owner decides whether to use GitHub, CI, or branch protection. **This framework source repository does not require GitHub Actions, protected branches, or required status checks.**

## Development and verification

For an implementation task, use the installed `AGENTS.md`, approved requirements, selected skills, and actual test tools.
Use the [asd-ste100 skill](framework/skills/asd-ste100/SKILL.md) for instructions, requirements, and other controlled documents.
Each role agent's file lists the skills that the agent loads.

These checks do not certify security, accessibility, performance, or complete ASD-STE100 compliance. Required tests need real execution and recorded evidence.

For changes to this framework, see [repository maintenance guidance](maintenance/README.md).

## License

The framework is distributed under the [MIT License](LICENSE).
Use the repository's issue tracker for ordinary questions and defects.
Follow the [security reporting guidance](SECURITY.md) for security-sensitive issues.
