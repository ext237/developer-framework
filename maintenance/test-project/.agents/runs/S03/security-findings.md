# Security findings: S03

**Reviewed commit:** HEAD
**Finder:** security, Claude Code, t3
**Validator:** Not started

## S1 Long title fills the memory

**Severity:** Minor
**Impact:** Low
**Place:** `src/tasklog/app.py:17`
**Attacker:** A logged-in user.
**Trust boundary:** The length check of add. add accepts a title of any length.
**Proof test:** `tests/security/test_limits.py::test_long_title_is_refused`
**Fails on:** HEAD
**Proposed fix:** Refuse a title over 200 characters.
**Key:** src/tasklog/app.py / add / Input and escaping
**Status:** Reported
**Validator note:** Not validated
**Evidence:** None
**Owner decision:** None
**Passes on:** None

## Ideas not proved

None.

## For the security agent

None.
