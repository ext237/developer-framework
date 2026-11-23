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
Technology guides, general standards, QA definitions, and tools retain their existing catalog locations in this migration.
The JSONC interview is active through START_HERE.md and framework/setup.md.
The source questionnaire contains 12 brief prompts and a supervisor-maintained progress record.

## Verification

The regression suite reports 77 passes and four runtime-dependent skips in this environment.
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
