---
name: Implementation task
about: One approved, scoped, testable development result
---

# Implementation Task

## Approved result

Describe one result that an independent reviewer can verify.

## Work estimate

Estimated human work: 0 minutes

State the reason for the estimate. Include implementation and tests.
Return the task for splitting if the estimate exceeds 60 minutes.

## Requirement authority

Provide source paths, revisions, and requirement IDs.

## Scope and prerequisites

List dependencies, allowed files, and work that is excluded.

## Expected behavior

State successful behavior, errors, and forbidden operations.

## Performance impact

Describe expected effects on latency, data access, memory, network requests, and UI rendering.
Record `NO MATERIAL IMPACT EXPECTED` or `MEASUREMENT REQUIRED` with a reason.
For measurable work, state the benchmark workload, baseline or target, and acceptance limit.

## Testing and QA

List required automated tests, permanent QA case IDs, and human checks.

## Security and diagnostics

Identify affected trust boundaries, protected data, and safe log events.

Record the expected Host, local bind address, and relevant permissions.

List required injection, field manipulation, CORS, and DNS rebinding tests.

Identify security-sensitive interface content and applicable accessibility review.

Record each proposed dependency and its required human project manager approval.

## Completion evidence

Record the final commit, actual test results, reviewer findings, defects, and owner decision.

## Risk and browser resource impact

- Risk category and required independent checks:
- New or changed data cache, retention, or secret exposure:
- Web resource loading, fonts, prefetch, and partial-page state, if affected:
- CPU, memory, database, and network limits, if affected:
- Migration, recovery, or SBOM checks required for release:

## Planned file locations

List every proposed new directory and its purpose.
List new files, filenames, and the technology rules that control their placement.
Identify existing locations that could serve the same purpose.
Record the human approval for any structural exception.

## Language style and naming

List affected languages and the relevant technology guides.
Record the approved formatter, linter, version, configuration, and check commands.
Identify public identifier changes and approved exceptions.
Do not create source files when an essential style decision remains unresolved.

## CI readiness before implementation

- [ ] Protected branch and required checks are configured.
- [ ] Approved test runner, type/static checker, and code formatter are available.
- [ ] Approved security framework is installed and can reach the isolated target.
- [ ] Secret scanner and fresh dependency vulnerability scanner can execute.
- [ ] Independent reviewers and the final integration authority are identified.

If any required tool or branch control is unavailable, stop and request the human project manager's decision before starting code work. See `framework/standards/agents/supervisor/CI_REQUIRED_CHECKS.md`.
