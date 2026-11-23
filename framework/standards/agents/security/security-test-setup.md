# Security test setup

Use when selecting or repairing security checks for the project's actual risks.

1. Read the approved verification plan and relevant technology guides.
2. Identify the protected data, actors, trust boundaries, and applicable misuse cases.
3. Select tools and direct tests that cover those risks.
4. Record versions, prerequisites, authorized targets, test identities, and coverage limits.
5. Reuse available approved tools before proposing additions.
6. Request required approval for a new tool with its purpose, privileges, dependencies, and installation method.
7. Verify package integrity, configuration, and failure exit behavior before relying on the tool.
8. Use isolated targets and synthetic data.
9. Confirm that authenticated tests reach the intended operations.
10. Record commands, exit codes, scanned routes or files, and redacted findings.

Select scanners only when their coverage applies to the project.
Direct authorization and field-level tests remain necessary where those boundaries exist.
Check dependencies against current advisories and review direct and transitive risks.
Use the approved environment's network restrictions. Keep local-only services on loopback.
A missing required scanner, stale advisory source, or inadequate coverage blocks acceptance.
Report the gap and recommend a correction. Continue independent checks.

Follow [test execution](../../shared/test-execution.md) for evidence and result status.
