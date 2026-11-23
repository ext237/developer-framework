# Project Installation and Configuration

**Scope:** Installation of the development instructions in a new or existing Git repository.

## New repository

1. Copy the package contents into the new repository root.
2. Delete `framework-info/` after the required installation checks.
3. Keep `AGENTS.md`, `docs/`, `.github/`, and the complete `tools/` directory.
4. Keep the root technology-neutral Git and editor configuration.
5. Set up the selected technologies' native formatter, linter, and ignore rules.
6. Add the real product requirements before assigning implementation work.
7. Add the actual application build and test commands to project documentation.
8. Configure the agent's tool permissions and isolated test environment.

Do not run an initializer. Do not generate a project manifest.
Agents select technology guides from the files affected by each task.
You may delete unrelated language guides to reduce repository size.

## Existing repository

1. Compare existing and new instructions before copying files.
2. Preserve approved product requirements, build commands, and project decisions.
3. Resolve conflicting names, API rules, and security requirements.
4. Use a reviewed pull request for instruction updates.
5. Run the tests affected by the new rules and record actual results.

## Agent tools

Agent orchestration is separate from these development instructions.
Use the actual agent harness and permissions provided by your environment.
The project owner must approve repository, shell, network, and secret access.
Use one isolated worktree for each writing agent.
Do not treat access to a model as proof of an independent QA process.

## Optional local quality check

Run the writing checker from the repository root:

```sh
python3 tools/check_documentation.py AGENTS.md docs .github
```

The checker detects selected mechanical writing problems.
Independent review must check wording, technical meaning, and the official ASD-STE100 dictionary.

## Mandatory merge protection setup

1. Protect `main` before assigning any implementation task when the provider supports it. Otherwise, document the limitation and require supervised human integration.
2. Require pull requests and an independent approval for the current changes.
3. Configure all jobs in `framework/standards/agents/supervisor/CI_REQUIRED_CHECKS.md` as required status checks.
4. Install and configure the approved test and security tools for the retained technologies.
5. Run a deliberate failing pull request to verify branch protection or the supervised human rejection procedure.
6. Keep production credentials behind a separate approved release pipeline.
7. Stop implementation until all mandatory CI checks run and either platform protection or the documented supervised human integration process is verified.

This package cannot enable branch protection automatically. A human administrator must confirm that the repository's GitHub plan and settings support the required rules. Do not use a manual checklist as a replacement for missing required status checks.
