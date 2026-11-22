# Pull Request Review

## Goal and traceability

- GitHub Issue:
- Approved specification revisions and requirement IDs:
- QA case IDs and case revisions:
- Explicitly out of scope:

## Code, contracts and operations

- Changed files and reason:
- API/database/schema or dependency changes:
- Logging and safe diagnostic behavior:
- Security, privacy and accessibility impact:
- New dependencies and imported project components:
- Human project manager dependency approval link:
- Interface security and accessibility review findings:
- Local listener and Host header verification:

## Task and code preflight

- Task writing check result:
- Task-readiness check result and estimated human work:
- Cross-language structure checks, when applicable:
- Oversized function or module exceptions and human approval:

## Performance impact and priority review

- Performance impact: NO MATERIAL IMPACT EXPECTED / MEASUREMENT REQUIRED / NOT VERIFIED
- Reason and affected user actions, endpoints, jobs, or interfaces:
- Baseline or new-feature target, with measurement conditions:
- Actual before/after results, including resource use where applicable:
- Interface loading, layout, and rendering results when affected:
- Regression findings, approved tradeoffs, and performance reviewer:
- Confirm security, correctness, accessibility, and reliability were preserved:

## Data, agent, and release safety

- Risk level, review depth, and required negative tests:
- Agent trust-boundary and tool-action review, if applicable:
- Secrets scan, retention, and backup impact:
- SSRF, traversal, deserialization, concurrency, and failure tests, if applicable:
- Performance budgets and cold/warm measurement results:
- Critical resource delivery and interaction costs, if the interface changes:
- Prefetch, protected client caches, partial updates, and state recovery:
- Migration compatibility, rollback, restore, and tested artifact ID:
- SBOM, build provenance, and dependency release evidence when required:

## Local execution evidence

- Exact commit SHA:
- Tool versions and isolated environment:
- Commands and actual outcomes:
- Automated QA results:
- Human QA results:
- Redacted artifact references:
- Required security scans and penetration tests (with route coverage):
- CORS, form manipulation, SQL injection, and DNS rebinding tests:
- Missing security tooling and blocking FAIL gates:
- NOT VERIFIED / inapplicable checks (with reasons):

## Review and acceptance

- Independent code/spec reviewer:
- Security reviewer:
- Defect links and retest evidence:
- Authorized approval:

No unchecked box or comment is a substitute for real execution evidence. Do not merge a failing or missing required gate.

## Documentation writing review

- [ ] Apply ASD-STE100 Issue 9 to new human-readable text.
- [ ] Run `python3 tools/check_documentation.py`.
- [ ] Check technical words against the project glossary.
- [ ] Complete an independent manual writing and meaning review.
- [ ] Preserve all security rules, failure conditions, and approved behavior.

## File organization

- [ ] Required toolchain filenames and paths remain valid.
- [ ] New files use the technology guide's project naming conventions.
- [ ] File moves update imports, routes, builds, and affected tests.
- [ ] No duplicate source, test, asset, or log directory was introduced.
- [ ] The layout checker ran and relevant native paths received independent review.
- [ ] All approved moves updated imports, links, build rules, and tests.
- [ ] All structural exceptions received human approval.

## Project records

- [ ] `PROJECT_MAP.md` was reviewed. If paths or ownership changed, the implementer included an accurate map update.
- [ ] No restricted path was modified without prior human authorization and independent review.
- [ ] `DEPENDENCY_REGISTER.md` was checked against approved direct dependencies, resolved versions, and lockfiles.
- [ ] New, updated, or removed dependencies are reflected in the register with official URLs, review dates, and evidence.
- [ ] The orchestrator or authorized human will validate map and register changes after CI and QA pass.
- [ ] Any correction will trigger a new required check run on the corrected commit.

## Source identifier and formatting review

- [ ] Each changed language follows its approved identifier naming rules.
- [ ] The checked-in formatting configuration matches the selected tool version.
- [ ] Native formatter checks ran on the changed files without modifying source.
- [ ] Language naming and lint checks ran with recorded commands and results.
- [ ] No unrelated source was reformatted.
- [ ] Public symbol renames and exceptions received human approval.
- [ ] Unavailable mandatory checks remain blocking failures.

## Required CI and independent approval

- [ ] No implementing or reviewing agent wrote to `main` or production.
- [ ] The branch is protected and this PR is the only merge path.
- [ ] All eight required CI status checks ran on the current merge candidate.
- [ ] The CI execution evidence was inspected, not only the green status indicators.
- [ ] Independent code, QA, security, and performance review passed.
- [ ] The final approver is independent of the implementer.
- [ ] The assigned orchestration agent or authorized human will merge only after approval.
- [ ] Production release uses an approved pipeline and separate human authorization.

| Required status | Result | Evidence link |
| --- | --- | --- |
| `ci/tests` | | |
| `ci/type-and-static` | | |
| `ci/code-standards` | | |
| `ci/lint` | | |
| `ci/security` | | |
| `ci/performance` | | |
| `ci/secret-scan` | | |
| `ci/dependency-scan` | | |

**STOP:** If a required check is missing, skipped, failed, or unverified, refuse merge and request the missing QA. No person or agent may waive that requirement.
