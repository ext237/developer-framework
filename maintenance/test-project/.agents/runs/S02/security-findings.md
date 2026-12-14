# Security findings: S02

**Reviewed commit:** HEAD
**Finder:** security, Claude Code, t3
**Validator:** Not started

## S1 Close another user's task

**Severity:** Blocking
**Impact:** High
**Place:** `src/tasklog/handlers.py:22`
**Attacker:** A logged-in user who does not own the task.
**Trust boundary:** The owner check of close_task. The function checks only the token.
**Proof test:** `tests/security/test_handlers.py::test_close_task_by_other_user_is_refused`
**Fails on:** HEAD
**Proposed fix:** Compare the task owner with the session user before the change.
**Key:** src/tasklog/handlers.py / close_task / Authorization
**Status:** Reported
**Validator note:** Not validated
**Evidence:** None
**Owner decision:** None
**Passes on:** None

## S2 Change the owner of a task

**Severity:** Blocking
**Impact:** High
**Place:** `src/tasklog/handlers.py:33`
**Attacker:** A logged-in user who owns one task.
**Trust boundary:** The list of fields that the form can change. Each form field is set on the task.
**Proof test:** `tests/security/test_handlers.py::test_update_cannot_change_owner`
**Fails on:** HEAD
**Proposed fix:** Set only the fields in EDITABLE, and never owner.
**Key:** src/tasklog/handlers.py / update_task / Form tampering
**Status:** Reported
**Validator note:** Not validated
**Evidence:** None
**Owner decision:** None
**Passes on:** None

## S3 Delete a task with a link from another site

**Severity:** Major
**Impact:** Medium
**Place:** `src/tasklog/handlers.py:46`
**Attacker:** Another site that the logged-in owner opens.
**Trust boundary:** The token check. delete_task changes data without has_valid_token.
**Proof test:** `tests/security/test_handlers.py::test_delete_without_token_is_refused`
**Fails on:** HEAD
**Proposed fix:** Call has_valid_token, and accept only a form request.
**Key:** src/tasklog/handlers.py / delete_task / Request forgery
**Status:** Reported
**Validator note:** Not validated
**Evidence:** None
**Owner decision:** None
**Passes on:** None

## S4 Script in a task title

**Severity:** Blocking
**Impact:** High
**Place:** `src/tasklog/handlers.py:55`
**Attacker:** A user who saves a task title that another user sees.
**Trust boundary:** The HTML output. task_html puts the title in the page with no escaping.
**Proof test:** `tests/security/test_handlers.py::test_task_html_escapes_the_title`
**Fails on:** HEAD
**Proposed fix:** Escape the title and the owner with html.escape.
**Key:** src/tasklog/handlers.py / task_html / Input and escaping
**Status:** Reported
**Validator note:** Not validated
**Evidence:** None
**Owner decision:** None
**Passes on:** None

## S5 Write a file outside the export folder

**Severity:** Blocking
**Impact:** Critical
**Place:** `src/tasklog/handlers.py:60`
**Attacker:** A logged-in user.
**Trust boundary:** The export folder. The file name from the form can contain ../.
**Proof test:** `tests/security/test_handlers.py::test_export_stays_in_the_export_folder`
**Fails on:** HEAD
**Proposed fix:** Resolve the path, and refuse a path outside EXPORT_FOLDER with status 400.
**Key:** src/tasklog/handlers.py / export_tasks / File paths and uploads
**Status:** Reported
**Validator note:** Not validated
**Evidence:** None
**Owner decision:** None
**Passes on:** None

## Ideas not proved

None.

## For the security agent

None.
