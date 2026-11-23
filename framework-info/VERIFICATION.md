# Package Verification Record

**Version:** 1.5-review

## Verified file checks

1. Extract the complete package into a clean test directory.
2. Delete the root `framework-info/` directory in the test copy.
3. Confirm that the remaining files contain the required agent and coding rules.
4. Check references to deleted setup documents and obsolete catalog names.
5. Parse the QA result JSON schema.
6. Run the Markdown writing checker on the remaining documents.
7. Confirm that an overlong procedural step causes a failing check.
8. Confirm that an em dash causes a failing check.
9. Confirm that HTML and CSS guides remain available without an initializer.
10. Confirm that the security test setup guide remains available for QA work.
11. Run the task preflight on valid and overlong task examples.
12. Run PHP, Python, and JavaScript/TypeScript source checks on short and oversized functions.
13. Confirm unsupported source formats and missing analyzers are NOT VERIFIED.
14. Check that new tools remain after `framework-info/` is deleted.
15. Confirm every source change requires a performance impact assessment.
16. Confirm each technology guide has specific performance review rules.
17. Confirm code review and delivery gates block unapproved regressions.
18. Confirm CSS performance guidance survives `framework-info/` removal.
19. Confirm Apple, Windows, and shell guides have complete security and QA sections.
20. Confirm the technology index and AGENTS.md select the correct platform rules.
21. Confirm unsupported Swift, C#, shell, PowerShell, and UI sources yield NOT VERIFIED.
22. Confirm the remaining instructions work after deleting `framework-info/`.

## Limits

The checker does not establish complete ASD-STE100 conformity.
The official dictionary and grammar require independent editorial review.
No executable application security scan, penetration test, or human QA ran during this package check.
No dependency approval or production deployment is implied.
The package contains instructions, not an installed security test environment.

## Local verification results

- The Python unit test suite passed 36 tests.
- The writing checker passed all 46 active Markdown files without warnings.
- A clean copy without `framework-info/` passed direct tool checks.
- The native source gate marked Swift, C#, PowerShell, shell, XAML, and Apple UI formats NOT VERIFIED.
- The agent task steps remained in the correct sequence.
- All nineteen technology guides were linked from the technology index.
- The JavaScript guide has explicit script loading, cache, and partial-update rules.
- The agent trust policy rejects instructions in untrusted project content.
- The test suite verifies that core hardening rules cannot be silently removed.
- A no-setup project copy contains the required files and runs its writing checker.

No Xcode, Windows application, or PowerShell project was built in this check.
No OS-specific security or accessibility tests ran.
Full ASD-STE100 dictionary and grammar review remains open.

## File organization update

- All nineteen technology guides now identify native file and directory locations.
- Shared rules cover names, images, fonts, tests, data, and log destinations.
- Each technology guide identifies its source and test naming conventions.
- The generic layout checker detects duplicate folder roles and case conflicts.
- The checker blocks tracked runtime logs and real environment files.
- Mixed native source owners require human review rather than automatic rejection.
- Nine new layout tests cover valid and invalid directory layouts.
- Native project layout still requires independent manual review.

## Version 1.2 file placement checks

- Confirm the removed organization document has no remaining references.
- Confirm shared ownership controls exist in `framework/standards/agents/dev/coding.md`.
- Confirm protected paths use the security and logging standards.
- Confirm all nineteen technology guides retain their native layout rules.
- Confirm layout checks pass with the maintenance directory removed.

## Version 1.3 filename and placement checks

- Confirm all nineteen guides distinguish platform rules from project conventions.
- Confirm each guide defines specific filenames and file locations.
- Confirm tool-owned files are not renamed to match a generic pattern.
- Confirm native names for Laravel, Swift, PowerShell, and Windows UI.
- Confirm React and Python conventions do not claim toolchain mandates.
- Confirm no new agent-facing file organization document was created.
- Confirm the generic checker still detects duplicate folder roles and case conflicts.
- Confirm the project works without `framework-info/`.
- Record tests run and the limits of native filename verification.

## Version 1.3 verification results

- All nineteen technology guides contain both filename rule types.
- Every technology guide gives explicit file locations and naming examples.
- The shared coding and delivery rules select the correct authority.
- The checker flags an unclear filename suffix without blocking `New-Item.ps1`.
- The complete Python test suite passed 43 tests.
- The writing checker passed 48 Markdown files without mechanical violations.
- Native build and package checks still require the corresponding tools.
- Full ASD-STE100 vocabulary and grammar review remains unverified.

## Identifier and formatting verification

- Confirm that all nineteen guides contain identifier and formatting guidance.
- Check the selected technology guides for indentation and Makefile syntax.
- Confirm that agent preflight and delivery gates require native style checks.
- Confirm that the checks fail when a mandatory approved tool cannot run.
- Confirm that no unapproved formatter dependency was added.
- Confirm that native naming rules remain necessary after framework setup is removed.
- Verify the official reference list in `framework-info/LAYOUT_REFERENCES.md`.

The package tests do not execute native formatters for all nineteen technologies.
A project must install only its approved tools and run native checks.

## Technology separation verification

- Generic `.editorconfig` keeps common text attributes without indentation defaults.
- The root no longer includes technology-specific Prettier configuration.
- The active web technology guide contains the example formatter settings.
- Native log levels, dependency filenames, and path rules remain with their technologies.
- The generic performance standard no longer defines web-only metrics or browser syntax.
- Test installation without `framework-info/` and with unused technology guides removed.
- Confirm that retained guides supply the required language instructions.

The included tests verify policy text and simulated installation.
They do not run a production build or prove full native formatter behavior.

## Version 1.5 verification results

- The Python test suite passed 57 tests after the technology separation changes.
- The writing checker passed 45 active Markdown files without warnings.
- The generic file layout checker found no blocking issues in the package.
- The relative link scan found no unresolved local Markdown links.
- All nineteen technology guides retain their naming and file placement sections.
- Full native formatter and end-to-end application builds remain unverified.

## Version 1.6 required CI and merge controls

- Confirm that the seven named status checks are listed in one authoritative document.
- Confirm that all implementing and reviewing agents are prohibited from pushing to `main`.
- Confirm that only the assigned orchestration agent, or an authorized human fallback, can merge.
- Confirm that the writer cannot approve the same change and independent models are preferred.
- Confirm that no agent can push directly to production.
- Confirm that a human request cannot override missing mandatory testing or QA.
- Confirm that a missing security framework blocks work until approval and installation.
- Confirm that secret scans and current dependency vulnerability scans are mandatory on every pull request.
- Confirm that missing CI or branch protection blocks integration.
- Confirm that a project copy without `framework-info/` retains every required instruction.

These checks inspect the instructions. They do not verify live branch protection, installed scanners, or running CI in a new project.

## Project records and required lint gate review

- The local Python test suite passed 76 tests.
- The active Markdown writing check passed 46 files with no mechanical violations.
- The generic project layout scan passed.
- Project setup creates `PROJECT_MAP.md` and `DEPENDENCY_REGISTER.md` only for an actual project.
- Implementers may update the map in their task branch after completing approved work.
- The orchestration agent verifies map and register changes after CI and QA pass.
- The new required `ci/lint` check is specified but not installed in a CI provider.
- Branch protection and the required live scans have not been verified.
- Native lint execution, independent review, and security test coverage remain unverified.
