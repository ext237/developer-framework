# DEMO-008-SEC: Export to a file

The security tests for the export file.

**Status:** Approved
**Approved by:** Owner, 2026-12-17.

## Threat summary

**Protected data:** The files outside the folder `exports`.
**Actors:** The owner. The owner must not write a file in another folder.
**Trust boundaries:** The file name in the form.
**Permitted test scope:** The local test project.

## Cases

**DEMO-008-S01** The file name has a folder in it.

**Covers:** DEMO-008-R02
**Source:** feature spec
**Type:** Automated
**Preconditions:** Ana has a session with a correct token.

1. Ana sends a file name with a folder in it.

**Expected:** Status `400` and the text "File name not valid." The system writes no file.
