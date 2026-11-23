# Technology Standards Document Template

**Audience:** The setup agent that must create a missing technology guide.

Write the new guide in the same direct, controlled language as the retained technology guides. Use the approved ASD-STE100-inspired writing process. Do not claim formal compliance from a mechanical check.

## Source and approval rules

1. Confirm the precise language, runtime, framework, and supported versions.
2. Consult official language, framework, formatter, and security documentation. Record source URLs and access dates.
3. Distinguish native tool requirements from optional industry conventions and approved project rules.
4. Verify each command and configuration option against the target toolchain.
5. Ask for human approval of material additions, new tools, packages, and project-specific style choices.
6. Do not create an empty guide or publish speculative commands as verified.
7. Follow the rules in `../standards/agents/dev/coding.md`, `../standards/agents/dev/security.md`, `../standards/shared/performance.md`, `../standards/agents/qa/testing.md`, and `../standards/shared/dependencies.md`.

## Required sections in the generated guide

1. **Scope and compatibility:** Supported versions, environment, and interoperability.
2. **File locations and naming:** Toolchain-required paths, optional project conventions, source and test ownership.
3. **Identifiers and formatting:** Names, indentation, braces, imports, documentation syntax, native formatter and linter settings.
4. **Secure implementation:** Trust boundaries, input validation, authentication, authorization, secret handling, and language-specific risks.
5. **Performance:** Efficient current idioms, resource limits, relevant measurements, and regression criteria.
6. **Dependencies and build:** Approved package manager, manifest, lockfile, auditing, reproducibility, and supply-chain checks.
7. **Testing:** Unit, integration, failure, negative, performance, and applicable security checks; executable commands.
8. **Verification integration:** Required commands, execution locations, expected failure exit codes, and prerequisites. Include CI only when selected.
9. **Documentation and review:** Review evidence, known limits, and source references.
10. **Approved project deviations:** Human-approved differences from default conventions, with the reason and scope.

If a topic does not apply, state why. If a fact is not verified, mark it NOT VERIFIED and block acceptance where required. A generated guide must be complete, internally consistent, and human-readable before installation.

This template supports setup and is not installed as a project standard.
Place the completed guide in the approved standards/agents/dev/technologies directory of the target project.
Resolve references to the selected installed guides before approval.
