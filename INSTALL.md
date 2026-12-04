# Install and use the standards framework

## Requirements

Use an LLM with approved read and write access to the target project.
Use Git for a Git-based target or an approved recoverable directory for local work.
Use the existing project runtime and package manager.
The framework does not require a paid GitHub plan or a hosted service.

Selected checkers require compatible runtimes:

- Python 3.10 or newer for the repository documentation checker.
- Python 3 for the other selected Python checkers; verify compatibility with the selected release.
- PHP 8 or newer for the PHP structure helper.
- Node.js and an approved project TypeScript parser for JavaScript and TypeScript analysis.

Each skill lists its tools in its `tools.json` file. The [preflight skill](framework/skills/preflight/SKILL.md) checks that they are installed.
Record exact selected versions during project setup.

## Installation

Follow [START_HERE.md](START_HERE.md) to adopt the framework in a new or existing project.
Approve the proposed installation plan before installing files or dependencies.
Install only selected standards, skills, configuration, and tools.
Do not install the source repository's maintenance files in a target project.

## Configuration

Record the selected technologies, paths, roles, tools, and verification plan in the project's `AGENTS.md`.
Keep credentials outside tracked configuration.

## Verification

Run the selected environment checker and applicable project checks.
Follow the [definition-of-done skill](framework/skills/definition-of-done/SKILL.md) and the [CI guide](framework/skills/team-workflow/references/ci.md).
Verify native tool execution, skill activation, and acceptance evidence separately.
A successful file copy does not establish installation readiness.

## Troubleshooting

Resume an interrupted installation from the saved setup record.
Resolve missing tools and dependencies through the project's approval process.
For an existing project, preserve current application code unless separate changes are approved.
Use the recorded recoverable change history to review or revert installation changes.
