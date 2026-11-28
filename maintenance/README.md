# Repository maintenance

This directory contains information specific to maintaining and improving this repository, not instructions for using the framework in development or production projects.

**This source repository has no mandatory GitHub enforcement.** GitHub Actions, branch protection, required status checks, and release gates are not prerequisites to framework maintenance or publication. Use focused checks and recorded review as appropriate to each change. The owner of a project installing the framework chooses that project's Git, CI, and protection settings.

## Updating framework instructions

1. Identify the active rule, its purpose, and the correction needed.
2. Verify technical claims against authoritative references where applicable.
3. Preserve approved security, accessibility, and verification requirements.
4. Edit the authoritative source: installation procedure in root `START_HERE.md`, installable rules under `framework/`, or repository-only guidance under `maintenance/`. Keep technology-specific rules in their own guides.
5. Update affected links, templates, tool commands, and regression tests.
6. Run applicable checks and record observed results and unresolved limits.
7. Obtain independent editorial and technical review before acceptance.
8. Update the version and last-updated date in the root `README.md` when preparing an approved framework version.

Git history records individual changes. Maintain [release-oriented changes](../CHANGELOG.md) without duplicating Git commit history.
Follow the [repository documentation standard](../framework/standards/shared/repository-documentation.md) for applicable source repository documents.

The root [README](../README.md) records the current working version and its last update. A Git tag identifies an approved release. Do not add manually maintained version numbers or dates to each framework file; Git history provides file-level changes. Use separate version identifiers only for files that require independent compatibility tracking, such as versioned data schemas.

## Changing this framework

Change the framework only for an approved requirement, a verified defect, a supported technology update, or a documented improvement. First inspect the existing rule and related files; do not add another guide, tool, or test when an existing resource can handle the need.

- **Installation procedure:** `START_HERE.md` is the authoritative setup workflow for new and existing projects.
- **Installable instructions and tools:** `framework/standards/` owns agent roles, technology guidance, policies, templates, and selected checkers. `framework/config/` owns optional configuration sources.
- **Source-repository support:** `maintenance/` owns upkeep instructions and focused tests of framework-owned behavior. Never install it in a client project.

For proposed changes to security boundaries, permissions, approval rules, accessibility requirements, or mandatory verification gates, describe the current rule, proposed behavior, and consequences. **Get explicit authorization from the human owner before weakening or removing a control.** An agent cannot approve its own policy exceptions.

For reusable tool changes, check affected callers, installation paths, dependencies, and relevant executable behavior. For documentation changes, inspect affected meaning and links; do not create tests just to enforce specific wording.

Use an isolated change, preserve unrelated requirements, and obtain an independent review of material changes. Record approvals and actual verification results in the pull request or change record. A missing check is not a pass. Update the root version metadata only when preparing an approved framework version; Git history records individual edits.

Installed projects follow their own verification and acceptance plans. Do not run this repository's maintenance suite against them.

## Rule mapping maintenance

Use [machine-verifiable standards](../framework/standards/shared/verification-rules.md) for stable rule IDs and verification coverage.
Update affected source anchors and mappings in the same change as an authoritative rule change.
Inventory new standards and skills even when mapping is pending.
Run the source catalog checker with the full-inventory option.
Review new check behavior against its authoritative rule and exceptions.
Do not claim a complete rule audit from a structurally valid catalog.

## Verifying maintenance changes

Verify only what a change affects. Do not run an entire test suite just because a framework document was edited.

1. For documentation changes, review the affected instructions and check changed links and paths.
2. For changes to reusable checker code, run only the relevant tool tests or direct checks needed to verify that change.
3. For setup changes, inspect selected dependencies and installation paths. Use temporary, isolated fixtures only when testing source-framework behavior actually requires them.
4. Record commands that actually ran and their observed results. Do not report unexecuted checks as passed.

`maintenance/` belongs exclusively to work on **this source repository**. Its tests may check framework-owned code and templates using disposable fixtures; they must never scan, change, or validate a user's real target project.

Project-specific readiness checks, builds, linting, and tests belong to the **installed project**, using only the tools and instructions selected from `framework/`. Never distribute `maintenance/tests/` or treat it as the target project's test suite.

A skipped or unavailable check is **not verified**, not a pass. Documentation tests do not prove live CI or branch protection, application security, successful deployment, or formal ASD-STE100 compliance. Record those checks separately when required.

## Contents

- `tests/`: Optional tests of reusable framework source and configuration, not tests to run on installed projects.
- [`SKILL_EVALUATION.md`](SKILL_EVALUATION.md): Runtime skill selection and activation evaluation procedure.
- [`REFERENCES.md`](REFERENCES.md): Sources supporting the active framework standards.
- [Shared tool catalog](../framework/standards/shared/tools/README.md): Reusable checker prerequisites and installation guidance.

Installable standards, tools, and templates belong under [`framework/`](../framework/). Review the maintenance records for retention as the repository evolves.
