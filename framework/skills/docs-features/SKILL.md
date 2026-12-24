---
name: docs-features
description: The project spec (PROJECT.md - goals, non-goals, constraints, quality targets, and the feature map), and the folder layout, file names, IDs, templates, and traceability for feature documents (requirements, QA tests, security tests, UX). Use when starting a project spec from source documents, when creating, finding, updating, or reviewing the documents that define and test a project feature, or when handing a feature to an agent for development or testing.
license: MIT
metadata:
  author: "Joe Lippeatt"
  copyright: "Copyright (c) 2026 Joe Lippeatt"
  source: "https://github.com/ext237/developer-framework"
  notice: "Keep the license and copyright notice in each copy of this skill."
---

# Feature documents

**Goal:** a person or an agent finds all documents for one feature in one place.
Each name says what the document is. Each requirement can be traced to its tests, and up to a project goal or constraint.

## Milestone hierarchy

The target structure groups features under numbered milestone folders. Tasks and subtasks stay under their feature. See [milestone layout](references/milestone-layout.md) for the target structure and milestone test rule. The layout below remains the supported layout until the scripts and related instructions are updated.

## Layout

```text
docs/
    README.md                 Index: project code, one line per feature, status.
    intake/                   Source documents for the specs. Git ignores this folder by default.
    project/
        PROJECT.md            Project spec: goals, non-goals, constraints, quality targets, feature map.
    features/
        JAMES-001-tenant-export/
            JAMES-001-FEATURE.md  Goal, scope, numbered requirements.
            JAMES-001-QA.md   Test cases for people or automated tests.
            JAMES-001-SEC.md  Security test cases.
            JAMES-001-UX.md   Optional: flows, screen states, accessibility notes.
            JAMES-001-DESIGN.md  Optional: data model, contracts, alternatives. See references/design.md.
            JAMES-001-TASKS.md  Task map. The `docs-tasks` skill.
            JAMES-001-DEFECTS.md  Defects found during development, with their history. The `defects` skill.
            tasks/            One file for each coding task.
            security-defects/ Only when the project's AGENTS.md names it. Git ignores it. The `defects` skill.
            (other files)     Optional: mockups, sample data, evidence.
```

## Names and IDs

1. **Project code:** uppercase letters and digits, such as `JAMES`. Record it in `docs/README.md`. Use one code per repository.
2. **Feature ID:** project code and a 3-digit number: `JAMES-001`. Never reuse a number, even for a deleted feature.
3. **Folder:** feature ID and a short lowercase description with hyphens: `JAMES-001-tenant-export`.
4. **File:** feature ID and the document type: `JAMES-001-FEATURE.md`.
5. **Item IDs** inside a document: feature ID, a type letter, and a 2-digit number.

| Document | Item letter | Example | Required |
| --- | --- | --- | --- |
| feature spec | R | `JAMES-001-R03` | Yes |
| QA | Q | `JAMES-001-Q07` | Yes, before the feature spec status is Approved |
| SEC | S | `JAMES-001-S02` | Yes, when a requirement has the `[security]` tag |
| UX | U | `JAMES-001-U01` | When required by `docs-gui-design` |
| TASKS | T | `JAMES-001-T02` | Yes, before development starts. The `docs-tasks` skill has the rules. |
| DESIGN | None | | Only when a trigger in [references/design.md](references/design.md) applies |
| DEFECTS | D | `JAMES-001-D01` | When a defect is found during development. The `defects` skill has the rules. |

6. Never renumber or reuse an item ID. Mark a removed item `[retired]` and keep it in the document.

## Status

Each document starts with a status line: `**Status:** Draft`, `Approved`, `Done`, or `Retired`. The DEFECTS file has no status line. Each defect entry has a **State:** line.

1. **Draft** documents are not authority. Do not build or accept work from a Draft feature spec.
2. **Approved** means a person accepted the document for development or testing.
3. **Done** means the feature shipped, its tests pass, and its repository documents are updated. The `docs-repository` skill names those documents.
4. Change the status only with the author's or owner's approval.
5. When a document becomes Approved, write the approver's name and the date on its `**Approved by:**` line.

Each feature spec also has a `**Sources:**` line. It links to the tickets, messages, or notes that the feature comes from.
Each feature spec also has a `**Clarity check:**` line. A feature spec cannot be Approved before the clarity check in [references/clarity.md](references/clarity.md) is done.
Each feature spec also has a `**Goals:**` line. It lists the project goal or constraint IDs that the feature serves, such as `JAMES-G01, JAMES-C02`.

## Project spec

`docs/project/PROJECT.md` is the top of the document tree. It says why the project exists, what success is, and what the project does not do.

1. A Draft project spec is not authority. A feature spec cannot be Approved before `PROJECT.md` is Approved.
2. Its IDs use the project code and a letter: goals `JAMES-G01`, constraints `JAMES-C01`, quality targets `JAMES-N01`, open items `JAMES-O01`.
3. When a feature spec conflicts with an Approved project spec, stop. Add an open item to the feature spec. Only the owner changes goals, non-goals, and constraints.
4. To start a project spec, read [references/project.md](references/project.md). The owner puts the source documents in `docs/intake/`. Ask questions only about conflicts between sources. Make each gap an open item.

## Traceability

1. Each QA and SEC case has a `**Covers:**` line that lists the requirement IDs it tests.
2. Each requirement has one or more QA cases.
3. Each requirement with the `[security]` tag also has one or more SEC cases. For a permission shown in the interface, the QA case can cover a separate interface requirement. That requirement links to the security requirement. See [permission requirements](references/feature-spec.md#permission-requirements).
4. Tag a requirement `[security]` when it involves permissions, input, personal data, files, secrets, or external services.
5. A case must not cover a requirement that does not exist.
6. Each feature spec has a `**Goals:**` line with one or more goal or constraint IDs from `PROJECT.md`.
7. A QA or SEC case can also list project quality target, goal, or assumption IDs in **Covers**. It does this when the case verifies them.

## When you change a document

You own the ripple. Your change can affect other files: an ID, a requirement, a goal, a feature, or a status. Update each affected file in the same change. Run the checkers before you hand back the work. A broken link or a missing trace is a failure of your work.

## Write each document

Apply `docs-software-design` and `docs-gui-design` before task planning. Obtain approval for each required design document.

| Task | Read | Template |
| --- | --- | --- |
| The project spec, or new source documents in `docs/intake/` | [references/project.md](references/project.md) | [assets/PROJECT-template.md](assets/PROJECT-template.md) |
| Requirements | [references/feature-spec.md](references/feature-spec.md) | [assets/FEATURE-template.md](assets/FEATURE-template.md) |
| The clarity check before a feature spec is Approved | [references/clarity.md](references/clarity.md) | |
| Shared entities, outcomes, and state | [Shared contracts](references/contracts.md) | [Contract register](assets/contracts-template.md) |
| The design of a large or risky feature | [references/design.md](references/design.md) | [assets/DESIGN-template.md](assets/DESIGN-template.md) |
| QA test cases | [references/qa.md](references/qa.md) | [assets/QA-template.md](assets/QA-template.md) |
| Security test cases | [references/sec.md](references/sec.md) | [assets/SEC-template.md](assets/SEC-template.md) |
| UX and accessibility notes | [references/ux.md](references/ux.md) | [assets/UX-template.md](assets/UX-template.md) |
| The index | This file | [assets/docs-README-template.md](assets/docs-README-template.md) |
| Reviewing the documents of a project or a feature | [references/review.md](references/review.md) | |

Write all feature documents with the `asd-ste100` skill.

## Hand a feature to an agent

Give the agent the feature folder path and its goal. For example:

> Read `docs/features/JAMES-001-tenant-export/`. Start with `JAMES-001-FEATURE.md`. Build the requirements. Make the QA and SEC cases pass.

The **Related** section of a feature spec lists references, not work. Do not build or change a related feature unless the owner asks.

For a feature that needs more than one hour of coding, split it into tasks with the `docs-tasks` skill. Then hand over one task at a time.

Add this line to the project's `AGENTS.md`:

> Feature documents are in `docs/features/<ID>-<description>/`. Read the feature spec file first. Do not build from a Draft feature spec.
>
> The project spec is `docs/project/PROJECT.md`. Read the goals, constraints, and quality targets that the feature spec names. Do not read the whole spec for each task.

## Check the documents

Run the document check. It runs the feature, project, task, and writing checkers that apply. Run it on the files that you created or changed, before you hand back the work. Fix each failure in those files.

```sh
python3 -I .agents/skills/docs-repository/scripts/check_docs.py --root . <changed files>
```

To run one checker:

```sh
python3 -I .agents/skills/docs-features/scripts/check_feature_docs.py docs
```

The checker finds wrong names, missing status or approval lines, duplicate IDs, untested requirements, and features missing from the index.
In a feature spec, it also finds missing sections, wrong sensitivity values, and broken **Related** links. It finds requirements that do not use one of the five forms. It finds a missing clarity check on an Approved feature spec.
The checker warns about a number with no **Why:** and more than 5 open items. It warns about missing design decisions, incomplete source coverage rows, and missing UX states. It also checks shared contract references.
Exit 0 means no failures. Exit 1 means failures. Exit 2 means no `features` folder.

```sh
python3 -I .agents/skills/docs-features/scripts/check_project_spec.py docs
```

Run this checker when you change `PROJECT.md`, a feature spec `**Goals:**` line, a `**Covers:**` line, the index, a decision record, or a file in `docs/intake/`.
It finds missing sections and fields, and `(proposed)` markers and blocking open items in an Approved spec.
It finds goals with no feature, feature specs with no goal, and dependency loops. It compares documented dependencies and goals with the project map.
It finds a feature map, an index, or a decision record that is out of step with the spec, and new intake files.
Exit 0 means no failures. Exit 1 means failures. Exit 2 means no `docs/project/PROJECT.md`.
