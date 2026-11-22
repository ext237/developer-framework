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
