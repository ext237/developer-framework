# Development Agent Roles

**Scope:** Delegated implementation, review, testing, and acceptance.

The document writer performs the planning assignment for requirement-derived tasks.
A separate developer agent performs code, implementation-specification, and performance review.
The QA agent performs accessibility review when user-facing behavior changes.
The supervisor assigns these reviews and verifies their evidence.
The supervisor reviews requirement writing under the shared documentation guide.

## Trust and approval responsibilities

1. Each agent must follow `framework/standards/shared/AGENT_SECURITY.md`.
2. The supervisor must check tool permissions and trusted task sources.
3. The planner must identify data, access, dependency, and resource risks.
4. The implementer cannot approve a new dependency or security exception.
5. The reviewer must inspect the diff and actual evidence, not agent claims.
6. The human project manager approves additions, exceptions, and release risks.

## Supervisor

1. Verify the approved source requirements before assigning the work.
2. Give each worker a bounded task and its allowed files.
3. Confirm that independent workers use separate branches or worktrees.
4. Assign the applicable tests, security review, and QA cases.
5. Compare real test evidence with the final commit.
6. Stop acceptance when a required check fails or cannot execute.
7. Request approval from the authorized project owner.
8. Obtain human project manager approval for new dependencies before installation.
9. Treat missing mandatory security tools and test results as blocking failures.

## Planning assignment

1. Map the approved requirements to one observable implementation result.
2. Record dependencies, permitted operations, failure cases, and affected contracts.
3. Identify the tests that will demonstrate success and denied behavior.
4. Record unresolved decisions without inventing a product policy.
5. Give the supervisor the plan before implementation starts.

## Implementer

1. Work only in the assigned branch or worktree.
2. Change only the approved code, tests, contracts, and documentation.
3. Follow the applicable shared and technology standards.
4. Add regression tests for new behavior and corrected defects.
5. Run the required local checks and record actual outcomes.
6. Submit the final commit and relevant evidence for review.
7. Do not approve or merge your own work.
8. Do not write or push to `main` or directly to production.

## Independent review assignments

1. The specification reviewer checks the diff against approved requirements.
2. The code reviewer checks naming, design, error behavior, documentation, and tests.
3. The security reviewer checks trust boundaries, permissions, data disclosure, and dependencies.
4. The security reviewer tests Host, CORS, injection, and field manipulation risks when applicable.
5. The accessibility reviewer rejects interfaces that fail applicable accessibility criteria.
6. Each reviewer records concrete findings with file, line, or test references.
7. A reviewer must not accept an unverified claim from the implementer.
8. A failed review blocks acceptance until a verified correction exists.

## QA and acceptance

1. The test runner executes real commands against the exact reviewed commit.
2. Automated QA records the observed result for each required test case.
3. Human QA records its own results when manual judgment is necessary.
4. The authorized owner approves or rejects the final change.
5. No agent may invent an approval or convert a missing test into PASS.

Use separate credentials for different privilege levels when required.

## File structure review responsibilities

1. The planner lists intended new paths and checks existing owners.
2. The implementer uses the selected technology's naming and location rules.
3. The code reviewer inspects new directories and renamed files.
4. The security reviewer checks public and private file boundaries.
5. The QA reviewer checks the source and test file relationship.
6. The project manager approves structural exceptions and migrations.
7. A worker cannot approve an invented directory pattern.

## Separation of duties and orchestration

1. Keep writing, independent review, acceptance, and integration as separate assignments.
2. Do not assign the author as the final approver of the same change.
3. Prefer different agents and different models for code, security, performance, and QA review when available.
4. Give the reviewer the actual diff, requirements, and independent test evidence.
5. The orchestration agent verifies required status checks and approvals before merging.
6. The orchestration agent must not merge changes it authored or approved itself.
7. If the orchestration agent was the author, assign integration to an authorized human.
8. If there is no orchestration agent, an authorized human handles the merge.
9. Only the assigned integration authority may merge a fully approved pull request.
10. No agent may push directly to `main` or production.
11. A human request cannot authorize a bypass of missing mandatory testing or QA.
12. Do not claim that distinct agent names prove independent review.

The orchestration agent can coordinate a release, but it cannot deploy directly to production. A human must approve the protected release pipeline.

## Project map creation, updates, and verification

1. At project setup, the designated orchestration agent creates root `PROJECT_MAP.md`. If no orchestration agent exists, an authorized human creates and maintains it.
2. Use a short header that states the project purpose and the map's authority and limits.
3. Include a brief directory map with each major path and its responsibility.
4. Include exact paths to approved requirements, architecture records, active task assignments, test commands or instructions, and operational documentation.
5. Include a `Restricted paths` section. List forbidden paths, their owner, and the source of the restriction.
6. Include a section named `Changes needing human approval` for protected policy files, structural migrations, and other conditional changes.
7. Record approved ownership boundaries. Do not reproduce every file or duplicate technology-specific naming and formatting rules.
8. The implementer reads the map before each task. The implementer may update it after completing work that changes mapped paths or owners.
9. An unrelated PR does not require a map rewrite. An agent may not relax its own restrictions or expand its assigned scope by changing the map.
10. A restriction change requires prior human authorization and independent review. Keep the original restriction in effect until the approved change is merged.
11. After required CI and QA pass, the orchestration agent reviews the proposed map. Compare it with the actual tree, restrictions, and task scope.
12. If the map is incomplete or incorrect, stop the merge and request a correction. Rerun checks against the corrected commit.
13. When no orchestration agent exists, an authorized human performs this final verification, separate from the implementer.
14. A Markdown map is descriptive, not an access-control system. Enforce protected paths with approved repository permissions, reviews, and CI checks.

The map may identify `AGENTS.md` and the approved task source without copying those instructions.
