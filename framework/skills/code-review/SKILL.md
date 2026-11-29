---
name: code-review
description: Independently review a code change against approved requirements, standards, tests, performance, and public contracts.
---

# Code Review

Resolve guide paths from the source `framework/standards/` or the installed `standards/` directory. Follow approved project path overrides. A missing required guide blocks the affected work.

Read `agents/dev/implementation.md`, `agents/dev/coding.md`, and the applicable technology guides.

1. Confirm independence from the author and inspect the actual diff.
2. Check requirements, naming, scope, boundaries, errors, and documentation.
3. Inspect applicable tests and execution evidence.
4. Check security, accessibility, dependencies, and performance when applicable.
5. Run the selected code structure and native analysis checks.
6. Record findings with precise file, line, or test references.
   Follow `shared/defect-management.md` for confirmed defects.
   For a correction, independently assess root-cause evidence and append the review disposition.
7. Report unresolved findings and missing evidence to the supervisor.
8. Verify corrections against the new revision.
9. Do not approve work you authored.
