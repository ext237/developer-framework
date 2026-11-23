# Project installation and configuration

Follow [selective setup](../framework/setup.md) for new and existing repositories or local directories.
Start with [the editable questionnaire](../framework/standards/asdst-project.jsonc).
Inspect existing instructions and reconcile approved conventions before installing selected resources.

## Tools and permissions

Use the actual agent environment and its authorized tools.
Record available repository, shell, network, and test access.
Use isolated workspaces when concurrent writing or testing requires them.
Document each selected script's command, working directory, execution location, prerequisites, and result meaning.
Run scripts only where their required runtime and project files are available.
Use recorded dependency approval for covered tools and request approval for uncovered additions.

## Verification

Select local-directory, Git, or Git-with-CI verification.
Use [the verification policy](../framework/standards/agents/supervisor/ci-checks.md) to choose applicable checks.
For CI projects, configure selected required jobs and available branch protection.
For local or Git-only projects, record executed checks and independent acceptance.
A manual checklist cannot establish that an unexecuted check passed.
Record platform limitations and the approved supervised acceptance process.
Keep production credentials and release permission separate from routine agent work.
