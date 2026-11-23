# Security Test Tool Setup and Failure Procedure

**Scope:** Any required security test tool that is unavailable or cannot complete the approved test plan.

A missing required scanner is a failed security gate until the approved test runs and passes. Select the tools for the project's technologies and test risks. Do not install a preferred tool only because it is mentioned in an unrelated technology guide.

## 1. Select and check the tools

1. Read the security plan, required QA cases, and retained technology guides.
2. Identify the application type, supported platforms, test framework, and protected data boundaries.
3. Select tools that can test the required risks for that application and deployment model.
4. Record the approved scanner names, versions, data sources, and required coverage.
5. Confirm that the test host has the tools and required runtimes installed.
6. Confirm that test targets use synthetic data and cannot damage production.
7. Confirm that authenticated and denied test identities work where needed.
8. Check that scanners can reach only approved targets with safe network bindings.
9. Identify missing tools, permissions, or test access before implementation begins.
10. Report missing prerequisites to the human project manager and stop affected work.

No single scanner proves application security. Use the approved tests for authorization, input handling, data disclosure, dependencies, and platform-specific risks.

## 2. Request approval for a missing tool

1. Explain which required test cannot run and why it blocks acceptance.
2. Recommend suitable tools using the retained technology guides and official sources.
3. State the proposed version, installation method, privileges, and extra dependencies.
4. Review direct and transitive tool dependencies under `docs/standards/DEPENDENCIES.md`.
5. Request explicit human project manager permission before installation.
6. If installation is denied or unavailable, record FAIL and keep the gate blocked.
7. Do not replace required testing with an agent's written assessment.
8. Do not disable an existing security control to make a scanner run.

## 3. Install and verify only after approval

1. Use the approved, authentic tool package or pinned container image.
2. Verify its version, integrity, configuration, and required runtime.
3. Restrict scanner credentials, control interfaces, and network access.
4. Keep active scans inside an isolated, explicitly authorized environment.
5. Do not expose local test services or scanner APIs to public interfaces.
6. Do not change a local service to `0.0.0.0` solely to reach it from a scanner.
7. Confirm that the approved scan plan loads and covers its assigned endpoints or files.
8. Test the scanner's failure exit status before treating it as a CI requirement.

## 4. Run tests and record evidence

1. Record the exact source commit, approved test environment, tools, and versions.
2. Execute the required security scans and direct authorization tests.
3. Verify relevant permitted and denied behavior using safe test accounts.
4. Record scanned paths, endpoints, fixtures, coverage limits, and actual exit codes.
5. Record redacted findings and reference independent security review results.
6. Set the required security status check to FAIL if a tool cannot execute or has insufficient coverage.
7. Correct the problem and rerun affected tests against the latest commit.
8. Stop acceptance until all required security checks actually pass.

Read `framework/standards/agents/supervisor/CI_REQUIRED_CHECKS.md` for required status check behavior.
