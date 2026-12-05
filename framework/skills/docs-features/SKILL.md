---
name: docs-features
description: Folder layout, file names, IDs, templates, and traceability for feature documents (requirements, QA tests, security tests, UX). Use when creating, finding, updating, or reviewing the documents that define and test a project feature, or when handing a feature to an agent for development or testing.
license: MIT
metadata:
  author: "Joe Lippeatt"
  copyright: "Copyright (c) 2026 Joe Lippeatt"
  source: "https://github.com/ext237/developer-framework"
  notice: "Keep the license and copyright notice in each copy of this skill."
---

# Feature documents

**Goal:** a person or an agent finds all documents for one feature in one place.
Each name says what the document is. Each requirement can be traced to its tests.

## Layout

```text
docs/
    README.md                 Index: project code, one line per feature, status.
    features/
        JAMES-001-tenant-export/
            JAMES-001-REQ.md  Goal, scope, numbered requirements.
            JAMES-001-QA.md   Test cases for people or automated tests.
            JAMES-001-SEC.md  Security test cases.
            JAMES-001-UX.md   Optional: flows, screen states, accessibility notes.
            JAMES-001-TASKS.md  Task map. The `docs-tasks` skill.
            tasks/            One file for each coding task.
            (other files)     Optional: mockups, sample data, evidence.
```

## Names and IDs

1. **Project code:** uppercase letters and digits, such as `JAMES`. Record it in `docs/README.md`. Use one code per repository.
2. **Feature ID:** project code and a 3-digit number: `JAMES-001`. Never reuse a number, even for a deleted feature.
3. **Folder:** feature ID and a short lowercase description with hyphens: `JAMES-001-tenant-export`.
4. **File:** feature ID and the document type: `JAMES-001-REQ.md`. The full ID stays in the file name, so a file sent alone still says what it is.
5. **Item IDs** inside a document: feature ID, a type letter, and a 2-digit number.

| Document | Item letter | Example | Required |
| --- | --- | --- | --- |
| REQ | R | `JAMES-001-R03` | Yes |
| QA | Q | `JAMES-001-Q07` | Yes, before the REQ status is Approved |
| SEC | S | `JAMES-001-S02` | Yes, when a requirement has the `[security]` tag |
| UX | U | `JAMES-001-U01` | No |
| TASKS | T | `JAMES-001-T02` | Yes, before development starts. The `docs-tasks` skill has the rules. |

6. Never renumber or reuse an item ID. Mark a removed item `[retired]` and keep it in the document.

## Status

Each document starts with a status line: `**Status:** Draft`, `Approved`, `Done`, or `Retired`.

1. **Draft** documents are not authority. Do not build or accept work from a Draft REQ.
2. **Approved** means a person accepted the document for development or testing.
3. **Done** means the feature shipped, its tests pass, and its repository documents are updated. The `docs-repository` skill names those documents.
4. Change the status only with the author's or owner's approval.
5. When a document becomes Approved, write the approver's name and the date on its `**Approved by:**` line.

Each REQ also has a `**Sources:**` line. It links to the tickets, messages, or notes that the feature comes from.

## Traceability

1. Each QA and SEC case has a `**Covers:**` line that lists the requirement IDs it tests.
2. Each requirement has one or more QA cases.
3. Each requirement with the `[security]` tag has one or more SEC cases.
4. Tag a requirement `[security]` when it involves permissions, input, personal data, files, secrets, or external services.
5. A case must not cover a requirement that does not exist.

## Write each document

| Task | Read | Template |
| --- | --- | --- |
| Requirements | [references/req.md](references/req.md) | [assets/REQ-template.md](assets/REQ-template.md) |
| QA test cases | [references/qa.md](references/qa.md) | [assets/QA-template.md](assets/QA-template.md) |
| Security test cases | [references/sec.md](references/sec.md) | [assets/SEC-template.md](assets/SEC-template.md) |
| UX and accessibility notes | [references/ux.md](references/ux.md) | [assets/UX-template.md](assets/UX-template.md) |
| The index | This file | [assets/docs-README-template.md](assets/docs-README-template.md) |
| Reviewing the documents of a project or a feature | [references/review.md](references/review.md) | |

Write all feature documents with the `asd-ste100` skill.

## Hand a feature to an agent

Give the agent the feature folder path and its goal. For example:

> Read `docs/features/JAMES-001-tenant-export/`. Start with `JAMES-001-REQ.md`. Build the requirements. Make the QA and SEC cases pass.

For a feature that needs more than one hour of coding, split it into tasks with the `docs-tasks` skill. Then hand over one task at a time.

Add this line to the project's `AGENTS.md`:

> Feature documents are in `docs/features/<ID>-<description>/`. Read the REQ file first. Do not build from a Draft REQ.

## Check the documents

```sh
python3 -I .agents/skills/docs-features/scripts/check_feature_docs.py docs
```

Run this checker on the files that you created or changed, before you hand back the work. Fix each failure in those files.
The checker finds wrong names, missing status or approval lines, duplicate IDs, untested requirements, and features missing from the index.
Exit 0 means no failures. Exit 1 means failures. Exit 2 means no `features` folder.
