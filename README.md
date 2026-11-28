# Agentic Project Standards

## Overview

Project-specific instructions, standards, and verification workflows for AI-assisted software development.

**Version:** `1.7-review` (development)
**Last updated:** November 23, 2026

Repository name: `agentic-project-standards`.

**[Start a new or existing project with an LLM](START_HERE.md).**

This repository is a source catalog, not a complete project that developers must copy. The setup agent installs only the instructions, tools, and configuration needed for the target project.

## Requirements

Use an LLM with approved access to the target project. Git is optional for installed projects.
Selected checkers need their documented Python, PHP, or Node.js runtimes.
See [installation and prerequisites](INSTALL.md).

## Quick start

1. Open [`START_HERE.md`](START_HERE.md) in an LLM with access to your target repository.
2. Follow the short setup interview to confirm the repository, technologies, coding conventions, agent roles, review permissions, and test requirements.
3. The setup agent selects the relevant standards and tools, writes project-specific documents, and records selections in `standards/asdst-project.jsonc`.
4. The agent checks setup readiness and verifies only the Git, CI, and branch-control settings approved for the target project.
5. Check out the approved repository configuration locally. Direct ordinary coding agents to the installed `AGENTS.md`.

## Add to an existing project

1. Open [`START_HERE.md`](START_HERE.md) with an LLM that can inspect the existing project. Request **existing-project adoption**.
2. The agent inventories current code, tools, `AGENTS.md`, project conventions, and existing tests. It selects only applicable framework guidance and proposes a reviewable installation plan.
3. Approve the specific additions and changes. The agent installs selected files under `standards/`, reconciles existing instructions without replacing them blindly, and verifies the installed paths and required tools.

**No bulk refactoring or reformatting:** Existing application code and configuration remain unchanged unless separately approved. Adoption can be incremental, and `maintenance/` is never installed in the target project.

Do not copy `maintenance/` or its tests into a working project. Project-specific checks run in that project using selected tools from `framework/`. Existing code is not reformatted by project setup. A separate task may address legacy code.

## Documentation

- [Installation](INSTALL.md)
- [Release changes](CHANGELOG.md)
- [Project map](PROJECT_MAP.md)
- [Dependency register](DEPENDENCY_REGISTER.md)
- [Third-party notices](THIRD_PARTY_NOTICES.md)
- [Contribution guidance](CONTRIBUTING.md)
- [User setup guide](START_HERE.md)
- [Repository documentation standard](framework/standards/shared/repository-documentation.md)

## Source catalog

| Location | Purpose |
| --- | --- |
| [`START_HERE.md`](START_HERE.md) | Public LLM setup entry point. |
| [`AGENTS.md`](AGENTS.md) | Role selection entry point for agents. |
| [`framework/standards/agents/dev/technologies/`](framework/standards/agents/dev/technologies/) | Selectable language and platform guidance. |
| [`framework/skills/`](framework/skills/) | Selectable reusable agent procedures in the Agent Skills format. |
| [`framework/standards/agents/`](framework/standards/agents/) | Role entry points and supporting implementation, review, and acceptance guides. |
| [`framework/standards/shared/templates/`](framework/standards/shared/templates/) | Document templates for requirements, tasks, QA, and security. |
| [`framework/standards/shared/schemas/`](framework/standards/shared/schemas/) | Structured execution result formats. |
| [`framework/standards/shared/`](framework/standards/shared/) | Shared trust, documentation, traceability, and testing instructions. |
| [`framework/standards/shared/tools/`](framework/standards/shared/tools/) | Selectable shared checking tools and prerequisites. |
| [`.github/`](.github/) | Optional issue and PR templates for this source repository; no mandatory CI or branch enforcement. |
| [`framework/config/`](framework/config/) | Optional project-root configuration templates. |
| [`maintenance/`](maintenance/) | Framework-maintenance instructions, tests, and records. |

The setup agent selects the technology guides relevant to each target project and their dependencies. See the [setup procedure](START_HERE.md).

Project-local text configuration sources are [`.editorconfig`](framework/config/.editorconfig) and [`.gitattributes`](framework/config/.gitattributes). Install them at the target root after confirming the project's conventions. The source repository does not impose these files on the target repository.

Use the retained technology guides for native formatter and linter configuration. A generic text configuration does not replace a native formatting check.

## Project verification

Select local-directory, Git, or Git-with-CI verification during setup.
Use the [questionnaire](framework/standards/asdst-project.jsonc) to record project choices.
The supervisor selects applicable checks, commands, evidence, and independent approval under the [verification policy](framework/standards/agents/supervisor/ci-checks.md).
Required checks in the target project's approved plan must actually run. The project owner decides whether to use GitHub, CI, or branch protection. **This framework source repository does not require GitHub Actions, protected branches, or required status checks.**

## Development and verification

For an implementation task, use the installed `AGENTS.md`, approved requirements, selected technology guides, and actual test tools. Use the [general writing standard](framework/standards/shared/general-writing.md) for ordinary prose.
Use the [controlled technical writing policy](framework/standards/shared/technical-writing.md) and ASD-STE100 skill for controlled documents.
The [skill selection policy](framework/standards/shared/skill-routing.md) defines mandatory invocation and evidence.

These checks do not certify security, accessibility, performance, or complete ASD-STE100 compliance. Required tests need real execution and recorded evidence.

For changes to this framework, see [repository maintenance guidance](maintenance/README.md).

## License and support

The framework is distributed under the [MIT License](LICENSE).
Use the repository's issue tracker for ordinary questions and defects.
Follow the [security reporting guidance](SECURITY.md) for security-sensitive issues.
