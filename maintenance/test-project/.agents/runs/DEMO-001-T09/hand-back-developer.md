# Hand-back: DEMO-001-T09

**Agent:** developer
**Result:** Done
**Tested commit:** 9b03e11
**Changed files:** `src/tasklog/app.py`, `tests/unit/test_app.py`

**Findings or defects:** None
**Lessons:** F1: Build / Ignored rule. The `python` skill loaded: the session read `.agents/skills/python/references/security.md`. Its "Input" rule 2 says to validate values at the boundary. The first version of `add` did not obey it. The rule is in a long list, after rule 1. Proposed patch: move the validation rule to rule 1, and name the empty value and the length limit.
**Pattern entries:** None
**Questions for the owner:** None
