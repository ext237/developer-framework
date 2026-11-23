# Agent instruction migration audit

The audit uses PR 5 commit `d3cd921e9da5992641fbba61a0d725726141846c` as its source snapshot.
The snapshot contained one root AGENTS.md and eight supporting documents in the old agent directory.
The five role entry points now select the relevant preserved instructions.

## Coverage map

| Source responsibility | Current owner and guide |
| --- | --- |
| Root implementation, file placement, formatting, security stops, and completion record | [Developer implementation](../framework/standards/agents/dev/implementation.md) |
| Task readiness, estimates, scope, CI prerequisites, and dependency inventory | [Developer preflight](../framework/standards/agents/dev/task-preflight.md) |
| Trust boundaries, tool permissions, hostile input, and evidence integrity | [Shared agent security](../framework/standards/shared/agent-security.md) |
| Required CI checks, independent approval, merge permissions, and production boundaries | [Supervisor CI policy](../framework/standards/agents/supervisor/ci-checks.md) |
| G0 through G8, performance, security, accessibility, and final acceptance | [Supervisor delivery gates](../framework/standards/agents/supervisor/delivery-gates.md) |
| Role duties, independent reviews, project map, and integration ownership | [Supervisor role coordination](../framework/standards/agents/supervisor/AGENTS.md) |
| Local isolation, failures, diagnostics, adversarial checks, and execution evidence | [Shared local testing](../framework/standards/shared/test-execution.md) |
| Missing scanners, installation approval, authorized coverage, and security evidence | [Security test setup](../framework/standards/agents/security/security-test-setup.md) |
| Source authority, traceability, contract changes, and path authority | [Shared requirements](../framework/standards/shared/documentation.md) |

All eight supporting documents were reviewed and consolidated into the framework structure.
The root AGENTS.md now routes assignments to their role entry points.
Developer guidance retains applicable implementation controls with project-specific verification.
All references and existing regression assertions now use the relocated guides.

## Agreed refinements

The document writer owns task planning, estimates, and recommendations.
The supervisor's requirement review covers writing quality and preservation of source meaning.
Independent developer, QA, and security assignments check implementation coverage and execution evidence.
A separate developer agent performs code and performance review.
The QA agent performs applicable accessibility review.
Feature requirements retain complete behavior. The 60-minute limit applies to implementation tasks.
Blocked or unexecuted required tests keep acceptance blocked.

## Installation boundary

The current setup procedure installs selected framework standards under the target standards directory.
It rewrites source-root references and resolves required document and executable dependencies.
The sections below record later migrations of QA, general standards, and technology guides.
Reusable scripts remain in the source tools catalog until selected for installation.
The JSONC interview is active through START_HERE.md and framework/setup.md.
The source questionnaire contains 12 brief prompts and a supervisor-maintained progress record.

## Verification

The regression suite reports 79 passes and four runtime-dependent skips in this environment.
The writing checker passes for the migrated guides, role entry points, root routing, README, and setup procedure.
The generic layout check passes. Relative Markdown links resolve within the changed documentation.
Official ASD-STE100 conformance and independent native layout review remain unverified.

## Normalization decisions

CI is optional. Projects select directory, Git-only, or Git-with-CI execution.
Checks depend on actual behavior and risk, with reasons for exclusions.
The old fixed eight-job requirement is retired.
Required failures or missing execution still block acceptance.
Workers reuse completed writing reviews and setup checks until relevant inputs change.
The supervisor owns infrastructure and acceptance policy.
Common trust rules remain shared. Adversarial test procedures belong to security.
Source authority joins the shared documentation guide. Role duties join their AGENTS.md files.
Local directory evidence uses a saved manifest and content hashes.
The result schema retains existing commit records and adds directory snapshots and execution statuses.

## QA and standards migration

The source for these moves is PR 6 commit `03818456362395ac6e5a7e53eb56306af80e4626`.
The four QA files now live in shared documentation, templates, the result schema, and security authorization test guidance.

| Previous standards file | Current owner under framework/standards |
| --- | --- |
| CODING.md | agents/dev/coding.md |
| LOGGING.md | agents/dev/logging.md |
| SECURITY.md | agents/dev/security.md and agents/security/review.md |
| TESTING_QA.md | agents/qa/testing.md |
| GIT_WORKFLOW.md | agents/supervisor/integration.md |
| DOCUMENTATION.md | shared/writing.md, used with shared/documentation.md |
| TECHNICAL_TERMS.md | shared/technical-terms.md |
| ACCESSIBILITY.md | shared/accessibility.md |
| PERFORMANCE.md | shared/performance.md |
| DEPENDENCIES.md | shared/dependencies.md |

All ten standards files retain their relevant controls.
Security execution and evidence sections moved separately from developer controls.
Dependency scan timing follows the approved verification policy. SBOM generation follows the approved release or risk policy.
Writing uses the agreed ASD-inspired process. Formal conformance needs a complete official-standard review.
Local directory projects use saved review records and hashed manifests instead of Git-only evidence.

## Technology migration

All 19 technology guides and their index moved to agents/dev/technologies under framework/standards.
Filenames now use lowercase words and hyphens. Existing code examples and platform-specific controls remain with their guides.
QA, security, and document writers read selected sections by reference, without duplicated copies.
Setup detects the stack, resolves conditional guide dependencies, and records versions and native configuration.
The questionnaire retains 12 short prompts. Follow-up questions address only unresolved applicable details.
Examples do not authorize dependencies, features, or unrelated refactoring.
Source tool commands are rewritten to approved installed locations and execution environments during setup.
