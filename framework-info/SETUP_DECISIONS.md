# Selective Setup Decisions

**Status:** Approved design decisions for the ASD-STE project setup process.

1. Provide one root `START_HERE.md` entry point for an LLM guided by a human.
2. Inspect the target repository and confirm access before selecting project resources.
3. Install only relevant standards, technology guides, agent instructions, QA checks, tooling, and source configuration.
4. Ask concise questions about technologies, agent count, orchestration, reviewers, permissions, and release authority.
5. Inspect representative first-party source code for established style conventions.
6. When a meaningful style conflict exists, offer two choices: use recommended standards for future code (default), or generate human-readable project standards from existing conventions. Do not reformat existing code during installation.
7. Treat inconsistent legacy code as a potential separate refactoring project.
8. Record adopted conventions as project standards, not temporary agent preferences.
9. Keep technical quality, security, and correctness obligations distinct from editable formatting conventions.
10. Generate a complete technology guide from `standards_template.md` when an applicable guide is absent. Verify official references, commands, and human approval.
11. Do not prompt the human to approve each routine file change. Maintain a change record and request decisions for material risks.
12. Prefer enforceable repository protection. Use available agent, local, CI, and supervised gates when provider protections are unavailable. Report the gap without claiming equivalent enforcement.
13. Establish CI checks, review permissions, and branch protections before feature implementation or integration merges, except for the controlled initialization phase.
14. Create and approve root `PROJECT_MAP.md` and `DEPENDENCY_REGISTER.md`.
15. Record selected resources, framework revision, conventions, and overrides in root `asdst-project.json` of the installed project.
16. Use ASD-STE100 Issue 9 writing principles across new or modified framework instructions.
17. Keep package installation and maintenance files in `framework-info/`. Do not include these files in installed projects.
18. Require a setup readiness gate, validated links and checks, and a local checkout handoff to the coding agent or orchestrator.

The framework remains authoritative for its general quality controls. A project's approved technology conventions control permitted implementation choices.
