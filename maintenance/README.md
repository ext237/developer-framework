# Repository maintenance

This directory contains information specific to maintaining and improving this repository, not instructions for using the framework in development or production projects.

## Updating framework instructions

1. Identify the active rule, its purpose, and the correction needed.
2. Verify technical claims against authoritative references where applicable.
3. Preserve approved security, accessibility, and verification requirements.
4. Edit the authoritative source under `framework/`. Keep technology-specific rules in their technology guides.
5. Update affected links, templates, tool commands, and regression tests.
6. Run applicable checks and record observed results and unresolved limits.
7. Obtain independent editorial and technical review before acceptance.
8. Update the version and last-updated date in the root `README.md` when preparing an approved framework version.

Git history is the change record. Do not maintain a duplicate historical changelog here.

The root [README](../README.md) records the current working version and its last update. A Git tag identifies an approved release. Do not add manually maintained version numbers or dates to each framework file; Git history provides file-level changes. Use separate version identifiers only for files that require independent compatibility tracking, such as versioned data schemas.

## Verifying maintenance changes

Run checks from the repository root before accepting a framework change.

1. Run the functional maintenance tests: `python3 -m unittest discover -s maintenance/tests -v`. These test reusable tools, setup data, and selective installation, not whether Markdown contains prescribed phrases.
2. Run the applicable documentation, environment, layout, and source checks. Use their current instructions and required runtimes.
3. Check changed Markdown links and tool paths. For setup changes, test a selective installation that excludes `maintenance/` and unselected guides.
4. Check affected platform-specific requirements with the relevant native tools. A generic checker cannot establish full native layout, formatting, or build correctness.
5. Record the exact commands, results, skipped checks, unavailable tools, and any remaining limits in the pull request or review record.
6. Obtain the required independent review before accepting changes.

A skipped or unavailable check is **not verified**, not a pass. Documentation tests do not prove live CI or branch protection, application security, successful deployment, or formal ASD-STE100 compliance. Record those checks separately when required.

## Contents

- `tests/`: Regression tests for this repository, not for projects that use the framework.
- [`REFERENCES.md`](REFERENCES.md): Sources supporting the active framework standards.
- [Shared tool catalog](../framework/standards/shared/tools/README.md): Reusable checker prerequisites and installation guidance.

Installable standards, tools, and templates belong under [`framework/`](../framework/). Review the maintenance records for retention as the repository evolves.
