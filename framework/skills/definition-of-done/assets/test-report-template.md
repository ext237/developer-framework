# Test report: [feature ID] [role]

**Result:** [Passed, or Failed: number of findings]
**Commit:** [commit]
**Date:** [YYYY-MM-DD HH:MM UTC]
**Tested by:** [name or agent]
**Environment:** [such as: local wp-env, WordPress 6.9, PHP 8.3, Chrome 131]

Save the copy as `report.md` in the run folder. Replace each part in [square brackets]. Delete this line.

## Sources

All paths are at the commit above.

| Source | Path |
| --- | --- |
| Requirements | `docs/milestones/milestone-[number]/[folder]/[ID]-FEATURE.md` |
| QA instructions | `docs/milestones/milestone-[number]/[folder]/[ID]-QA.md` |
| SEC instructions | `docs/milestones/milestone-[number]/[folder]/[ID]-SEC.md`, or "None" |
| Test scripts | `tests/e2e/[file]`, one row for each script |
| Test data | `tests/fixtures/[file]`, or "None" |

## Commands

```sh
# The exact commands that ran, with their exit codes.
npx playwright test tests/e2e/JAMES-001-export.spec.ts --reporter=json   # exit 1
```

## Results

| Case | Result | Evidence | Defect |
| --- | --- | --- | --- |
| [ID]-Q01 | PASS | `playwright-results.json` | None |
| [ID]-Q02 | FAIL | `screenshots/q02.png` | [defect ID, or finding number] |
| [ID]-S01 | BLOCKED | ZAP is not installed | None |

## Findings

Use the `code-review` skill's findings format. Write "None" when all cases passed.

## Not checked

Each check that did not run, and why. Write "None" when all checks ran.
