# PROJ-000-DEFECTS: Feature name

[One sentence: the defects found during the development of this feature, with the full history of each.]

**Feature:** [PROJ-000-FEATURE.md](PROJ-000-FEATURE.md)

Replace `PROJ-000` with the feature ID, and `Feature name` with the feature's name. Save the copy as `PROJ-000-DEFECTS.md` in the feature folder. Delete this line.
Add each new defect at the end. Never change or delete an earlier entry. Add a note to correct it.
Never write the details of a security defect in this file. They go to the place on the **Security defects:** line of `AGENTS.md`. Write only a one-line pointer here: the defect ID and where the details are. For example: "Security defect: see the draft advisory."

## Defects

**PROJ-000-D01** Short description of what is wrong.

**State:** Open
**Task:** PROJ-000-T02
**Affects:** PROJ-000-R03
**Found by:** reviewer, security, qa, or performance, at commit `abc1234`
**Severity:** Blocking or Major

| Item | Value |
| --- | --- |
| Expected result | From the requirement or the case. |
| Actual result | What happens, with the error text. |
| Steps or test | The failing test, or the exact steps. |

### Attempt 1

- **Cause:** The first step where the value or state goes wrong. Write "Suspected" until evidence confirms it.
- **Fix:** What changed at the cause.
- **Test:** The test that failed before the fix and passes after it.
- **Commit:** `abc1234`
- **Check:** Accepted, or Rejected with the reason. The coordinator writes this line from the hand-back of the agent that found the defect.
