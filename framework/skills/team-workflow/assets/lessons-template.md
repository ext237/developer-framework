# Lessons register

## Index

| ID | Key | Status | Sent |
| --- | --- | --- | --- |
| JAMES-L001 | Specification / Missing rule / framework/skills/docs-features/references/feature-spec.md / Rules | Logged | No |

## JAMES-L001

**Status:** Logged
**Source:** `.agents/runs/JAMES-001-T03/findings.md` F2
**Project item:** JAMES-001-R04
**Title:** Lesson: Specification / Missing rule / framework/skills/docs-features/references/feature-spec.md / Rules

### What occurred

A requirement for an export did not give the result for an empty list. The developer returned no file. QA expected a file with only the header row. The code agreed with the requirement, so the build was not the cause.

### Occurrences

- 2026-12-13: CSV export of a list.

### Framework version

[commit]

### Patch

```diff
--- a/framework/skills/docs-features/references/feature-spec.md
+++ b/framework/skills/docs-features/references/feature-spec.md
@@ -1,1 +1,2 @@
 [one line of context]
+[the new rule]
```

### Size

[Why the file can carry the new text, or "Smaller", or "Same".]

### Reason

[Why the patch prevents the problem.]

### Evaluation case

[The request, the project state, and the expected result.]
