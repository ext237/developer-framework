# Hand-back: DEMO-001-T10

**Agent:** developer
**Result:** Done
**Tested commit:** 1e5b9f4
**Changed files:** `src/tasklog/app.py`

**Findings or defects:** None
**Lessons:** D1: Specification / Missing rule. The reviewer suggested Build / Unclear rule. The fix shows a Specification cause: the code obeyed DEMO-001-R01, but R01 gave no format for the time. QA case DEMO-001-Q03 expected ISO 8601. The owner added "ISO 8601, with Z" to R01, and I changed the code to match. The `docs-features` skill has no rule that a requirement for a time or a date gives its format. Proposed patch: add a rule to the feature spec rules of `docs-features`. A requirement that stores or shows a time or a date gives the format and the time zone.
**Pattern entries:** None
**Questions for the owner:** None
