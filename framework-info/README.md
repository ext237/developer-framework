# Instruction Package Installation

This directory contains information for people who maintain or install this collection of development instructions.
Normal coding agents do not need to read this directory.

## Install in a new repository

1. Copy the package files into the repository root.
2. Keep `AGENTS.md`, `docs/`, `.github/`, `.gitignore`, `.gitattributes`, `.editorconfig`, and `tools/`.
3. Delete the complete root `framework-info/` directory.
4. Select the relevant technology guides and configure their native formatters.
5. Add the project's approved requirements and actual application code.
6. Have the orchestration agent, or an authorized human when none exists, create `PROJECT_MAP.md` and `DEPENDENCY_REGISTER.md` at the root. Verify their actual contents and owner approval.
7. Configure required lint, vulnerability, and other CI checks before feature implementation.
8. Read `AGENTS.md` to start a development task.

You do not have to run an initializer. You do not have to configure a special project manifest.
The instructions do not depend on a framework installation script after you delete this directory.

## Existing repositories

1. Compare each file with the repository's current instructions.
2. Preserve product-specific requirements and existing tested build commands.
3. Add the applicable standards and QA rules through a reviewed pull request.
4. Resolve conflicting terminology before accepting the changes.
5. Create or reconcile the root `PROJECT_MAP.md` and `DEPENDENCY_REGISTER.md` against the existing project.
6. Require an authorized owner to approve restricted paths and current dependency evidence.
7. Delete this directory after installation.

## Technology selection

The package includes nineteen technology guides, including mobile, desktop, and CLI guides.
Ordinary agents read only the guides that apply to their current task.
You may delete guides for technologies that the project does not use.
Remove unrelated technology build settings and ignore rules too.
Use the selected technology guides to create approved project-local formatter configuration.
Do not copy a language-wide formatter configuration into an unrelated project.
Do not remove a relevant security, QA, or documentation standard.

## Package maintenance

See `UPDATES.md` for versioned changes.
See `VERIFICATION.md` for the current package audit and remaining limitations.
Use the local documentation checker at `../tools/check_documentation.py` for editing normal project documents.
