# Required CI Checks and Merge Stop Rules

**Scope:** Every pull request, agent assignment, approval, and merge to a protected integration branch.

This document defines the required checks. A project must connect each check to a real runner and an approved review process before implementation starts. The technology guides define which native commands and security tools to use. A checklist or this document does not install a tool or protect a Git branch.

## 1. Verify the checks before starting work

1. Identify the target repository, protected branch, CI provider, and required check names.
2. Confirm that branch protection requires pull requests, independent approval, and all checks below when the provider supports it. Otherwise, document the platform limitation and supervised gate.
3. Confirm that each check has an installed, approved runner and the required test data.
4. Confirm that the latest security, dependency, and secret scan tools can execute.
5. Confirm that scans cover the actual project and selected technology dependencies.
6. Confirm that the test environment is isolated from production and uses safe credentials.
7. Record each check's name, tool, version, command, owner, and expected evidence.
8. Stop implementation if a required check is absent, disabled, misconfigured, or unavailable.
9. Notify the human project manager and request a setup decision or installation approval.
10. Do not modify branch protection, required checks, or scanner policy to bypass a failed gate.

An agent must not assume that an existing test file proves that its CI check runs.

## 2. Required status checks for every pull request

Use these stable check names when configuring the project. Each named check must report a real result on the exact commit to be merged.

| Status check | Required execution and evidence |
| --- | --- |
| `ci/tests` | Execute applicable unit, integration, regression, and required acceptance tests. Record failed and unexecuted cases. |
| `ci/type-and-static` | Execute approved type checks and static analysis for each changed language. Record an approved non-applicable reason if the task has no type-checkable source. |
| `ci/code-standards` | Execute native formatter, naming, structure, file-layout, and project-map consistency checks. |
| `ci/lint` | Execute the approved native linters for all applicable changed languages and project sources. Reject errors and unapproved warning suppressions. |
| `ci/security` | Execute the approved automated security tests with authorized target coverage and findings. Obtain separate independent security review. |
| `ci/performance` | Execute required measurements and report targets and regressions. Obtain separate independent performance review. |
| `ci/secret-scan` | Scan the proposed commit, diff, and applicable history for credentials and exposed sensitive values. |
| `ci/dependency-scan` | Recheck direct and transitive dependencies against current vulnerability advisories on every PR. Reconcile direct dependencies in the root `DEPENDENCY_REGISTER.md` with manifests, resolved lockfiles, and scan evidence. |

Every check must execute its evaluation step for every pull request. A check may report no relevant source only with a documented, independently reviewed reason. Never mark an unavailable runner, an unexecuted test, or a failed scan as not applicable.

A required check is complete only when its tools executed, evaluated the required scope, produced traceable evidence, and reported a passing result. If a tool is missing, cannot reach the approved test target, has stale vulnerability data, or lacks required coverage, the check must fail.

## 3. Configure fail-closed CI

1. Create one real CI job for each required status check.
2. Use the approved toolchain for the project's retained technology guides.
3. Trigger required jobs on every proposed pull request and relevant merge queue event.
4. Do not exclude required jobs through path filters, branch filters, or unapproved skip instructions.
5. Do not accept a skipped or neutral GitHub status as evidence that a required test ran.
6. Verify job steps, exit codes, artifact references, and actual scan coverage.
7. Reject stale status results after any change to the commit or merge base.
8. Restrict CI tokens and secrets to the minimum permissions required for each job.
9. Prevent an untrusted pull request from gaining deployment credentials or write access.
10. Keep check configuration and workflow changes subject to independent review.
11. Run a deliberate failure test to confirm that the configured enforcement blocks acceptance. Where platform protection is unavailable, verify the supervised human rejection procedure.
12. When server-side protection is unavailable, require a documented supervised human acceptance gate, verify all eight CI results, and record that direct pushes remain technically possible. Do not claim that agent instructions enforce branch protection.
13. Require `ci/lint` as its own status check and protect it when the provider supports that control. A passing formatting job cannot stand in for a skipped linter.
14. Verify that mapped paths exist. Block unauthorized changes to restricted paths.
15. Make the dependency check verify register coverage, resolved versions, and approved review evidence after additions, updates, or removals.

GitHub can treat a skipped job as a successful status. A status is not sufficient without execution evidence. Use distinct, stable job names to avoid ambiguous protection rules.

## 4. Review, approval, and merge

1. Use a writer who did not approve the change.
2. Assign an independent code reviewer and the required security, performance, and QA reviewers.
3. Use different agent instances and different models for independent reviews when available.
4. Do not treat an agent's own report as an independent review.
5. Confirm that all eight required check jobs passed on the current merge candidate.
6. Confirm that all required independent reviews and human approvals are complete.
7. Allow only the assigned orchestration agent to merge an approved pull request.
8. If there is no orchestration agent, only the authorized human can perform the merge.
9. No implementing or reviewing agent may push or merge to `main`.
10. Do not accept a direct push to `main`, including a push by an orchestration agent.
11. Refuse a merge request from any person or agent when required QA has not passed.
12. State the missing tests or reviews and request their execution before proceeding.
13. After successful CI and QA, the orchestration agent reviews both project records. Verify paths, scope, versions, and approvals against the final commit.
14. A wrong map or stale dependency register blocks merge. Correct the PR and rerun checks on its new commit.
15. Use an authorized human for the same final review when there is no orchestration agent.

Human authorization does not replace the required checks. A project manager cannot request an agent to record missing QA as passed. Stop instead.

## 5. Production release is separate

1. No agent may push, upload, or deploy code directly to production.
2. Use only an approved release pipeline with protected production credentials.
3. Require explicit human release approval after verified merge and release checks.
4. Confirm that the released artifact matches the tested source and approved build.
5. Stop production release when a deployment gate, rollback test, or integrity check fails.

The ability to merge a pull request is not permission to deploy a release.

**GitHub references:**

- https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches
- https://docs.github.com/en/pull-requests/how-tos/merge-and-close-pull-requests/troubleshooting-required-status-checks
