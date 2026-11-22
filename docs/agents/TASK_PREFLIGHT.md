# Task Preflight and Scope Review

**Scope:** Every coding assignment, before editing application code.

## 1. Read and check the task

1. Read the full assigned Issue or requirement document.
2. Read the referenced approved requirements and current revision.
3. Save the assigned Issue body as a local Markdown file when necessary.
4. Run `python3 tools/check_documentation.py <task-file.md>`.
5. Run `python3 tools/check_task.py <task-file.md>`.
6. Stop if either command reports a failure.
7. Review word choice, grammar, and technical terms against ASD-STE100 Issue 9.
8. Confirm that the task has one observable result and complete acceptance criteria.
9. Identify missing requirements, contracts, access rules, dependencies, and tests.
10. Return the task for correction if a required decision is missing.

A script cannot establish complete ASD-STE100 compliance.
The independent reviewer must confirm the meaning and permitted terminology.

## 2. Check the work estimate

1. Estimate the work for a competent human developer who knows the repository.
2. Include code, tests, documentation, diagnostics, and review corrections in the estimate.
3. Record `Estimated human work: N minutes` under the task's `Work estimate` heading.
4. Stop the task when the estimate exceeds 60 minutes.
5. Return a proposed set of smaller tasks to the project manager.
6. Give each proposed task one result, a dependency list, and acceptance tests.
7. Do not begin work on a partial subset without approval.

The 60-minute limit is a planning gate, not a predicted completion time.
An agent cannot determine actual human work time from a word count.
The reviewer must check whether the estimate is realistic.

## 3. Review implementation risk

- Flag cross-service or cross-module changes for separate scope review.
- Flag authentication, permission, database, and public contract changes for expanded testing.
- Flag any dependency addition for security review and human approval.
- Record performance impact for every source-code change, including presentation code.
- Define baseline measurements or targets when performance can be affected.
- Require a direct test for each expected success and denied result.
- Do not start feature coding when the task depends on an unapproved decision.

## 4. Check source structure after implementation

1. Run `python3 tools/check_code_structure.py <changed-source-paths>` on changed application code.
2. Check supported source functions for length and branch count.
3. Run native analyzers for source types unsupported by the generic tool.
4. Use the applicable technology guide for each changed source type.
5. Return oversized code for refactoring or a recorded human exception.
6. Do not mark unsupported analyzers or pending manual review as passed.

## 5. Return an unready task

Provide the following information to the task owner:

- **Task ID:** The assigned Issue or requirement ID.
- **Result:** REVISE TASK.
- **Reason:** Missing information, unclear acceptance, or work above 60 minutes.
- **Needed decision:** The exact question that blocks implementation.
- **Proposed split:** Smaller independent results, in dependency order.
- **Tests:** Expected tests for each proposed task.

Do not silently reduce the assigned scope.
Do not treat a passing script as permission to start coding.

## File placement preflight

1. Inspect the current source, test, asset, and configuration directories.
2. Read the file ownership rules in `docs/standards/CODING.md` and the applicable technology guides.
3. Record the full path, file owner, and filename rule for each planned file.
4. Check required toolchain filenames and paths before applying project conventions.
5. Search for existing files and folders with the same responsibility.
6. Do not add a folder with a competing name or an unrelated file owner.
7. Confirm that existing imports, routes, and public paths remain valid.
8. Ask the project manager to approve a rename or structural exception.
9. Run `python3 tools/check_project_layout.py` after changing the file tree.
10. Return any blocking path findings for correction before acceptance.

## Coding style preflight

1. Identify the task's implementation languages and their relevant technology guides.
2. Read the project `.editorconfig` and approved native formatter settings.
3. Confirm the approved formatting and identifier checking tools are available.
4. Preserve existing published symbols and field names.
5. Flag conflicting project style rules for human resolution before coding.
6. Record any required exception and its approving reviewer.
7. Include the format and naming checks in the task acceptance plan.

## Required CI and security preflight

1. Read `docs/agents/CI_REQUIRED_CHECKS.md` before accepting an implementation task.
2. Confirm protected `main` and the real required status checks are configured.
3. Check that tests, type checks, code checks, and security scanners can run.
4. Check that secret and dependency scanning use current approved sources.
5. Confirm that the approved test framework supports this project's technologies.
6. Stop and notify the project manager when a required runner or tool is missing.
7. Request permission before installing a missing scanner or dependency.
8. Do not begin feature implementation without an approved CI and security test environment.
9. Never treat a planned check or unchecked PR box as an executed test.
