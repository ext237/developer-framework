# Hand-back: DEMO-001-T11

**Agent:** developer
**Result:** Done
**Tested commit:** c4471b8
**Changed files:** `src/tasklog/app.py`, `tests/unit/test_app.py`

**Findings or defects:** None
**Lessons:** F1: Build / Ignored rule / framework/skills/python/references/security.md / Authorization. The `python` skill loaded, and the session read its security reference. The "Authorization" rule says to check the permission in each function that changes data. The first version of `close` did not check the owner. Proposed patch: add "Check the owner before each change to a record that has an owner."
**Pattern entries:** None
**Questions for the owner:** None
