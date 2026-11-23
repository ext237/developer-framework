# Package Maintenance and Updates

**Scope:** Maintainers of the reusable development instruction collection.

## Update a published instruction

1. Identify the current wording and the behavior that needs correction.
2. Confirm the rule with official technical references when applicable.
3. Preserve approved security, accessibility, and test requirements.
4. Change the relevant standard or technology guide.
5. Keep technology-specific rules out of universal standards.
6. Keep active setup instructions and reusable templates in `framework/`. Keep maintenance records in `framework-info/`.
7. Run the documentation checker and inspect unresolved warnings.
8. Run an independent editorial and technical review.
9. Update the package version after approval.

## Apply an update to an existing repository

1. Compare the new standard with the repository's approved rules.
2. Check for application-specific exceptions and contracts.
3. Import applicable changes in a small pull request.
4. Run affected tests and independent code or documentation review.
5. Do not overwrite project requirements with a generic instruction.

Template repository copies are independent. They do not receive automatic updates.

## Historical changes

The entries below describe earlier releases, including policies superseded by the active framework guides.
They are history, not additional installation or acceptance requirements.

## Security guide revision

The update adds HTML and CSS technology guides.
It strengthens zero-trust boundaries and security test requirements.
It requires human approval of every new dependency or imported project component.
Local development network services must use `127.0.0.1` unless the project owner approves a revised rule.
The required ZAP setup procedure stays in `framework/standards/agents/` because QA agents need it during normal work.

## Task preflight and source checks

Version 0.6 adds local task readiness and PHP function size checks.
The task estimate must not exceed 60 minutes of human implementation work.
A reviewer must confirm the estimate and approved work scope.
PHP functions above 60 lines need review.
PHP functions above 120 lines block acceptance without a recorded exception.
The new checks cannot certify ASD-STE100 compliance or complete code quality.

## Desktop, mobile, and command-line guides

Version 0.9 adds Swift, SwiftUI, iOS, macOS, C#/.NET, and Windows guidance.
It adds POSIX shell, Bash, Zsh, and PowerShell guidance.
The agent selects only the guides relevant to the assigned files.
The code structure checker marks unhandled native source files NOT VERIFIED.
Native platform tools and independent review are required before acceptance.

## Security, release, and browser guidance

Version 1.0 adds agent trust boundaries and hostile-source testing.
It adds secret and data lifecycle requirements, recovery checks, and provenance rules.
It adds risk-based QA without reducing any mandatory security gate.
It adds CPU, memory, request, and data budgets to performance review.
It adds explicit browser CSS, script, font, cache, and partial-update rules.
It adds a JavaScript guide for projects that do not use TypeScript.
At that version, setup and maintenance instructions were stored in `framework-info/`. Active setup now lives in `framework/`.

## File layout and naming update

Version 1.1 added common file organization guidance.
Each of the nineteen technology guides specifies its native file locations.
The new generic checker finds duplicate folder roles and case conflicts.
It also checks selected runtime log and secret file locations.
Native project layouts still need independent inspection.
Research notes remain inside `framework-info/`.

## File organization simplification

Version 1.2 removes the separate file organization document.
Common file ownership and naming rules now appear in `framework/standards/agents/dev/coding.md`.
Security and log locations are controlled by `framework/standards/agents/dev/security.md` and `framework/standards/agents/dev/logging.md`.
Technology guides remain the source for native paths and filenames.
Existing layout checks continue to run without a separate organization document.

## File naming and placement authority

Version 1.3 separates platform requirements from project conventions.
All nineteen technology guides now label these two rule types.
The guides give concrete filenames and file locations for each role.
Required build, route, package, and migration names take precedence.
Existing approved layouts remain valid when they meet native requirements.
Code review checks both required names and selected conventions.
No new agent-facing standards document was added.

## Identifier and formatting conventions

Version 1.4 documents language-specific identifiers and formatting in all nineteen guides.
Each guide distinguishes native requirements from project conventions.
The default `.editorconfig` selects spaces and indentation by language. This earlier preset was replaced by the technology-neutral file in version 1.5.
Makefiles retain tabs where required.
The agent preflight and delivery gates require approved native format and naming checks.
A checked-in Prettier configuration and approved native tool versions reduce session drift.
No new formatting dependency is installed by this template.

## Technology ownership and separation update

Generic standards now describe cross-platform behavior only.
Language-specific indentation, formatter choices, native file locations, logging levels, and dependency filenames are defined in their technology guides.
The root `.editorconfig` contains shared text properties without language overrides.
Frontend projects create and pin their own formatter config from the selected guide.
The template no longer ships a root Prettier configuration.
The root Git ignore rules exclude generic protected and temporary output only.
Unneeded technology guides can be removed without stale links in the index or agent instructions.
The verification suite checks this separation and tests removal of optional technology guides.

## Version 1.6 guarded integration proposal

- Defines seven mandatory CI check names, required evidence, and fail-closed behavior.
- Restricts `main` integration to a verified pull request merged by an independent orchestration agent or an authorized human.
- Blocks direct agent pushes to production and requires separate release approval.
- Requires an approved, installed security testing framework before implementation.
- Requires fresh secret and direct/transitive dependency scans on every pull request.
- Moves optional HTTP scanner selection into the API technology guide.
- Does not claim to enable GitHub branch protection or install missing CI tools.
- Leaves the additional human setup and orchestration maintenance documentation for a later task.

## Project map, dependency register, and lint review

- Require a concise root `PROJECT_MAP.md` at project setup.
- Implementers may update the map in their feature PR when approved paths or owners change.
- Require orchestration or authorized human verification of the map after CI and QA pass.
- Require a human-readable root `DEPENDENCY_REGISTER.md` for approved direct dependencies.
- Use resolved lockfiles and a generated SBOM for transitive inventory.
- Add an independent required `ci/lint` status. Keep merge protection fail-closed.
- Do not copy uninitialized project records into the reusable template.
