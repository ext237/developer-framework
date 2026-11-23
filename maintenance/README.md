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
8. Update `VERSION` when an approved release requires a version change.

Git history is the change record. Do not maintain a duplicate historical changelog here.

## Contents

- `tests/`: Regression tests for this repository, not for projects that use the framework.
- `SETUP_DECISIONS.md`: Historical setup decisions.
- `AGENT_MIGRATION.md`: Historical agent migration review.
- `LAYOUT_REFERENCES.md`: Research supporting layout decisions.
- `VERIFICATION.md`: Historical verification results and limitations.
- `VERSION`: Recorded framework version.

Installable standards, tools, and templates belong under [`framework/`](../framework/). Review the maintenance records for retention as the repository evolves.
