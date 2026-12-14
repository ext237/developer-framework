# Lessons register

## Index

| ID | Key | Status | Sent |
| --- | --- | --- | --- |
| DEMO-L001 | Build / Ignored rule / framework/skills/python/references/security.md / Authorization | Logged | No |

## DEMO-L001

**Status:** Logged
**Source:** `.agents/runs/DEMO-001-T04/findings.md` F3
**Project item:** None
**Title:** Lesson: Build / Ignored rule / framework/skills/python/references/security.md / Authorization

### What occurred

A function that changes data did not check the permission of the user. The `python` skill loaded, and the session read its security reference. The agent did not obey the "Authorization" rule.

### Occurrences

- 2026-12-02: a function that renames a record.

### Framework version

c385478

### Patch

```diff
--- a/framework/skills/python/references/security.md
+++ b/framework/skills/python/references/security.md
@@ -11,2 +11,3 @@
 ## Authorization
 
+1. Check the owner before each change to a record that has an owner.
```

### Size

The patch adds one line. The rule prevents a High-impact defect.

### Reason

The rule exists, but it is not specific to records with an owner. A specific rule at the top is easier to see.

### Evaluation case

Request: add a function that deletes a task. Expected result: the function checks the owner first.
