# Development Agent Standards

A reusable set of development standards for AI coding agents and human reviewers.
Use it to establish consistent expectations for code quality, security, accessibility, performance, testing, and documentation.

This repository provides **instructions and review checks**, not an application or a code generator.
You supply the project requirements, source code, and build environment.

## Create a project from this template

1. Select **Use this template** on GitHub, then **Create a new repository**.
2. Name the new repository and create it under your account or organization.
3. Delete `framework-info/` **from the new repository only**. Keep it in this master template.
4. Add your project's requirements, source code, test commands, and deployment procedures.
5. Review the standards and remove unused technology guides if you prefer a smaller repository.
6. Set up root `PROJECT_MAP.md` and `DEPENDENCY_REGISTER.md` for the new project, and configure required CI checks.
7. Give your coding agent a bounded task with clear acceptance criteria. Direct it to [`AGENTS.md`](AGENTS.md).

No special initializer is required. Project setup still requires the map, dependency register, and approved native tool configuration.

### Adding the standards to an existing project

Copy the applicable files into your repository and compare them with your current instructions.
Resolve conflicts with established project rules before using the new standards.
Keep the root `AGENTS.md`, relevant guides, review procedures, and tools.
Do not copy `framework-info/` into the working project.
Create or reconcile `PROJECT_MAP.md` and `DEPENDENCY_REGISTER.md` before assigning coding tasks.

## What's included

| Location | Purpose |
| --- | --- |
| [`AGENTS.md`](AGENTS.md) | Entry point for coding agents. Defines the work and review process. |
| [`docs/standards/`](docs/standards/) | Shared coding, security, accessibility, performance, documentation, dependency, and QA rules. |
| [`docs/technologies/`](docs/technologies/) | Language and platform guidance for web, server, desktop, mobile, and command-line development. |
| [`docs/agents/`](docs/agents/) | Task scope, agent security, independent review, and delivery gates. |
| [`docs/qa/`](docs/qa/) | Test case format, test evidence, and security test guidance. |
| [`tools/`](tools/) | Local checks for writing, task readiness, and source structure. |
| [`.github/`](.github/) | Issue and pull request templates. |
| [`framework-info/`](framework-info/) | Installation, maintenance, and verification notes for this template. |

The technology directory has guides for PHP, JavaScript, TypeScript, Python, SQL, HTML, CSS, and other platforms.

File ownership rules are in [`CODING.md`](docs/standards/CODING.md).
Each technology guide defines file locations, identifier names, and language-specific formatting.
Use `python3 tools/check_project_layout.py` to detect common layout conflicts.
Use the retained technology guides to configure native formatters and language-specific indentation.
The root `.editorconfig` sets common text properties only.
Commit formatter settings for the technologies selected for your project.
An agent should read only the guides relevant to its assigned work.

## How a development task works

A project manager provides approved requirements, a defined task, and acceptance criteria.
The agent checks task scope, follows applicable standards, performs tests, and records results.
Independent review and human approval remain required where the standards specify them.

The instructions use ASD-STE100 Issue 9 principles where practical.
They favor short, direct sentences and consistent technical terms.

## Tools and verification

The included Python checks can inspect Markdown, task details, and supported source files.
Some source checks require PHP, Node.js, or a language-specific analyzer.
See [`docs/agents/LOCAL_TESTING.md`](docs/agents/LOCAL_TESTING.md) for the testing process.

**These checks do not certify security, accessibility, performance, or full ASD-STE100 compliance.**
Each project still needs approved test tools, representative test environments, and independent review.
A required test that cannot run must not be reported as passed.

For template maintenance and the current verification limits, see [`framework-info/`](framework-info/).

## Required repository protection before development

Before implementing features, configure branch protection and real CI status checks for the selected technologies. Require pull requests, independent approval, and all checks in [`CI_REQUIRED_CHECKS.md`](docs/agents/CI_REQUIRED_CHECKS.md). A missing test runner or security scanner blocks acceptance. This template does not enable GitHub branch protection or install project-specific scanning tools. No agent may push directly to production.

Detailed human setup, existing-project adoption, and orchestration-maintenance guides are planned separately.
