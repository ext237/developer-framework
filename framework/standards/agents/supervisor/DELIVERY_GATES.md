# Development Delivery Gates (G0 to G8)

Every implementation Issue must pass the task preflight before G0.
Read `framework/standards/agents/supervisor/CI_REQUIRED_CHECKS.md` before work. Its eight status checks are mandatory.
Run the document and task checks before implementation.
Return tasks above 60 estimated human minutes for approved splitting.

Every implementation Issue moves through the following stages. Each stage has an accountable owner, an observable decision and evidence tied to the exact Git commit. A human or authorized project owner selects the required gates and grants acceptance. Product-specific release gates may be stricter.

| Gate | Required evidence | Failure behavior |
| --- | --- | --- |
| G0: Requirement ready | Approved current source requirements, IDs, exact scoped goal and unresolved-decision audit | Stop feature coding if approval or source is missing |
| G1: Plan and tests | Small plan, contracts, risk tests, performance impact and measurement plan, scope and reviewer | Correct plan before implementation |
| G2: Implement | Isolated branch/worktree, reviewed dependencies, readable code, updated tests and contracts | Return to worker if incomplete |
| G3: Deterministic local QA | Real lint, type/static, unit/integration and required performance results | Block on failure or unavailable runner |
| G4: Independent specification review | Requirement-to-diff/test matrix and explicit PASS, FAIL or NOT VERIFIED | Block on uncovered or failed requirements |
| G5: Security review | Independent threat-boundary review, applicable negative tests, SAST/SCA/secrets evidence | Block on unresolved material findings |
| G6: Dynamic security QA | Authenticated scanner/API evidence in disposable authorized environment when applicable | Block on skipped applicable scanning or inadequate route coverage |
| G7: User-facing and regression QA | Browser/CLI/API, accessibility and affected interface performance evidence | Block on unverified required user flows |
| G8: Acceptance and integration | Final SHA, current checks, performance verdict, writing review and authorized merge decision | Do not merge without recorded approval |

**Worktree commits versus release:** A developer must commit a feature branch to obtain a stable SHA and run PR checks. This does not authorize merging or deploying the work. When code, tests, fixtures or generated contracts change after review, rerun affected gates on the new final SHA.

**Honest outcomes:** Record PASS, FAIL, NOT VERIFIED, and NOT APPLICABLE with a justified applicability rule. Never turn missing infrastructure into an implicit pass. A scanner with zero coverage is not a security pass. Human QA and independent reviewer approval cannot be replaced by an implementer's own generated summary.

**Local-first testing:** Run local tests in a disposable environment. A protected integration branch also requires enforceable CI status checks. GitHub Actions is one possible runner. If required CI or branch enforcement is absent, stop the merge and request setup. A manual review cannot replace missing required CI.

## Risk and release evidence

1. Record the change's risk level before selecting the QA plan.
2. Keep every mandatory applicable gate, even for a small change.
3. Add independent negative testing when a protected boundary changes.
4. Check resource budgets for affected client, server, and data paths.
5. Verify recovery and release integrity when deployed state can change.
6. Treat missing required provenance or recovery evidence as a failed release gate.
7. Check `framework/standards/shared/AGENT_SECURITY.md` when an agent uses untrusted sources.
8. Do not accept a reviewer summary without matching test and tool evidence.

## Mandatory approval and security failure rules

1. G1 must identify every new package, library, tool, image, and imported project component.
2. G2 must wait for explicit human project manager approval of each new dependency.
3. G5 must include a complete review of direct and transitive dependency risks.
4. G5 must verify server-side read and write authorization for affected operations.
5. G6 must include the applicable injection, tampering, CORS, and rebinding tests.
6. G6 must fail when a required scanner cannot run or lacks required route coverage.
7. G7 must reject user interfaces that fail applicable accessibility requirements.
8. G8 must reject a change with missing required test results or dependency approval.
9. G1 must assess performance for each source change, including interface changes.
10. G3 and G7 must execute applicable measurements and record their outcomes.
11. G8 must reject an unapproved material performance regression.
12. A missing required performance measurement must block acceptance.

## File structure acceptance gate

1. Confirm each new path against required platform and toolchain rules.
2. Confirm project naming conventions control optional names and locations.
3. Check moved paths against imports, routes, build settings, and public contracts.
4. Reject duplicate folders that perform the same role.
5. Reject new tracked logs, private uploads, or secrets in published paths.
6. Run `python3 tools/check_project_layout.py` on the final tree.
7. Require an independent review for native platform file conventions.
8. Obtain human approval for exceptions or directory migrations.
9. Block acceptance when a mandatory file organization check fails.
10. Check imports and runtime behavior after an approved move or rename.
11. Compare changed paths and file owners with the proposed `PROJECT_MAP.md` update.
12. Reject a map change that adds unapproved permissions or removes restricted paths.

## Code style acceptance gate

1. Confirm that each changed language uses its approved style and naming rules.
2. Check `.editorconfig`, the native formatter configuration, and pinned tool versions.
3. Run the approved formatting check without changing source files.
4. Run the applicable language naming and lint checks.
5. Review public identifier changes and affected callers independently.
6. Reject unrelated formatting changes in a narrowly scoped task.
7. Block acceptance when a mandatory formatter or linter is unavailable.
8. Record the checked commit, tool versions, commands, and results.
9. Require a dedicated lint CI status for all applicable source. Do not count a formatter pass as a lint pass.

## Mandatory CI and release stop

1. Confirm real CI jobs for tests, type checks, code standards, lint, security, performance, secrets, and dependencies.
2. Confirm that every required check evaluated the current pull request and commit.
3. Reject any failed, skipped, unavailable, stale, or unverified required check.
4. Confirm independent code, QA, security, and performance reviews.
5. Confirm the human project manager approved changes that need human authorization.
6. Do not allow a writer or reviewer to approve and merge their own work.
7. Let only the designated orchestration agent merge a fully approved pull request.
8. Use an authorized human as merger if no orchestration agent is assigned.
9. Refuse any merge request until all acceptance tests and required QA are complete.
10. No agent may push directly to production. Use a protected release pipeline.
11. Verify `PROJECT_MAP.md` updates against the final tree after CI and QA pass.
12. Verify `DEPENDENCY_REGISTER.md` changes, versions, approvals, and latest review evidence against the manifest and lockfile.
13. Reject outdated or unapproved register entries. Request a corrected commit and rerun required checks before merging.

The full check definitions and required evidence are in `framework/standards/agents/supervisor/CI_REQUIRED_CHECKS.md`.
