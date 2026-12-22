# Security findings: [task ID or audit name]

**Reviewed commit:** [commit]
**Finder:** [security agent, runtime, and tier]
**Validator:** [security-validator agent, runtime, and tier, or "Not started"]

## S1 [Short name of the weakness]

**Severity:** [Blocking, Major, Minor, or Advisory]
**Impact:** [Critical, High, Medium, or Low]
**Place:** `[src/api.php:42]`
**Attacker:** [Who can do the attack, and what access they need]
**Trust boundary:** [The check or the boundary that breaks]
**Proof test:** `[tests/security/api_test.php::test_update_by_other_user]`
**Fails on:** [commit where the proof test fails]
**Proposed fix:** [The fix in words]
**Key:** [src/api.php / update_task / Authorization]
**Status:** [Reported, Confirmed, Unconfirmed, Rejection recommended, Rejected, Disputed, or Fixed]
**Validator note:** [What the validator ran and found, or "Not validated"]
**Evidence:** [For Rejected and Rejection recommended: the test or the line that stops the attack. Else "None"]
**Owner decision:** [For a rejected Blocking, Critical, or High finding: the owner's decision and the date. Else "None"]
**Passes on:** [For Fixed: the commit where the proof test passes. Else "None"]

## Ideas not proved

[Each idea that has no proof test, with the reason. 3 ideas or fewer. Or "None".]

## For the security agent

[The weaknesses that the validator noticed, one line each. Or "None".]
