# Development Agent Standards

A reusable source library of development standards for AI coding agents and human reviewers.

**[Start a new or existing project with an LLM](START_HERE.md).**

This repository is a source catalog, not a complete project that developers must copy. The setup agent installs only the instructions, tools, and configuration needed for the target project.

## Project setup

1. Open [`START_HERE.md`](START_HERE.md) in an LLM with access to your target repository.
2. Follow the short setup interview to confirm the repository, technologies, coding conventions, agent roles, review permissions, and test requirements.
3. The setup agent selects the relevant standards and tools, writes project-specific documents, and records selections in `asdst-project.json`.
4. The agent verifies applicable CI checks, branch protection or documented enforcement limitations, and setup readiness before coding.
5. Check out the approved repository configuration locally. Direct ordinary coding agents to the installed `AGENTS.md`.

Do not copy `framework-info/` into a working project. Existing code is not reformatted by project setup. A separate task may address legacy code.

## Source catalog

| Location | Purpose |
| --- | --- |
| [`START_HERE.md`](START_HERE.md) | Public LLM setup entry point. |
| [`AGENTS.md`](AGENTS.md) | Role selection entry point for agents. |
| [`docs/standards/`](docs/standards/) | Common coding, security, accessibility, performance, dependencies, and QA rules. |
| [`docs/technologies/`](docs/technologies/) | Selectable language and platform guidance. |
| [`framework/standards/agents/`](framework/standards/agents/) | Role entry points and supporting implementation, review, and acceptance guides. |
| [`docs/qa/`](docs/qa/) | Test case format and evidence guidance. |
| [`framework/standards/shared/`](framework/standards/shared/) | Shared trust, documentation, traceability, and testing instructions. |
| [`tools/`](tools/) | Reusable project checks. |
| [`.github/`](.github/) | Repository-maintenance workflows and reusable GitHub examples where applicable. |
| [`framework-info/`](framework-info/) | Setup instructions, configuration sources, and framework-maintenance records. |

The setup agent selects the technology guides relevant to each target project and their dependencies. See [the setup procedure](framework-info/PROJECT_SETUP.md) and [design decisions](framework-info/SETUP_DECISIONS.md).

Project-local text configuration sources are [`.editorconfig`](framework-info/sources/.editorconfig) and [`.gitattributes`](framework-info/sources/.gitattributes). Install them at the target root after confirming the project's conventions. The source repository does not impose these files on the target repository.

Use the retained technology guides for native formatter and linter configuration. A generic text configuration does not replace a native formatting check.

## Required repository safeguards

Before implementation, configure all eight applicable CI status checks in [`framework/standards/agents/supervisor/CI_REQUIRED_CHECKS.md`](framework/standards/agents/supervisor/CI_REQUIRED_CHECKS.md), establish independent review, and verify branch protection where supported. Where repository protections are unavailable, record the limitation and use an authorized supervised integration gate. Missing test or security runners block acceptance. No agent may deploy directly to production.

## Development and verification

For an implementation task, use the installed `AGENTS.md`, approved requirements, selected technology guides, and actual test tools. New or changed instructions follow ASD-STE100 Issue 9 principles where practical.

These checks do not certify security, accessibility, performance, or complete ASD-STE100 compliance. Required tests need real execution and recorded evidence.

For package verification limits and maintenance, see [`framework-info/`](framework-info/).
