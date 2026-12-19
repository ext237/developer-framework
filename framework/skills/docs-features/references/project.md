# Project spec (PROJECT.md)

**Goal:** each person and each agent knows why the project exists, who it is for, what success is, and what it does not do.

Copy [../assets/PROJECT-template.md](../assets/PROJECT-template.md) to `docs/project/PROJECT.md` to start.
The project spec is the top of the document tree. Each feature spec traces to a goal or a constraint in it. Each QA or SEC case can trace to a quality target in it.

Each rule below has a mark. **(script)**: `check_project_spec.py` checks it. **(reviewer)**: a person or the reviewer checks it.

## Start the spec

1. The owner puts the source documents in `docs/intake/`: client emails, notes, briefs, and files from an old site. Then the owner says: "Start the project spec."
2. Read all the files in `docs/intake/`. For an existing project, also read the code. The code is a source too.
3. Ask questions only about conflicts: two sources that say different things. A difference between the code and a document is a conflict. Ask all the conflict questions in one message. For each question, name the files and what each file says.
4. Ask the owner for the documents that you need and do not have.
5. Write the Draft. Make each gap an open item with options, a recommendation, and a `**Blocking:**` line. Do not ask about gaps.
6. Do the pre-mortem (see below).
7. Tell the owner: "The draft is ready. N open items block it. Feature specs cannot start until they are closed." Then work through the open items with the owner, one at a time. Record each decision in the open item, and update the spec.
8. The owner approves the spec. Then feature specs can start.
9. Before you write related feature specs, start the [shared contracts register](contracts.md) when the feature map shows a shared contract.

## Intake folder

1. Git ignores `docs/intake/` by default. Source documents can hold personal data or secrets. The owner can change this with the setup answer `git_tracks.intake`.
2. List each intake file in **Sources**: the file name, a one-line summary, and the date that you read it. **(script)** warns about a file that is not in the table.
3. Never copy personal data or a secret from a source into a spec. **(reviewer)**
4. When the owner adds a file during the project, read only the files that are not in **Sources**. Report each conflict with the spec, and each change that you propose. The owner approves each change.

## Write the spec

1. Never write a fact that no source gives. When you suggest a value to fill a gap, write `(proposed)` after it. Only the owner's approval removes the marker. **(script)**: a marker blocks the Approved status.
2. Goal or constraint: ask "Can we trade this away to save time or money?" Yes: it is a goal. No: it is a constraint. Example: "PHP 8.2 or later" on a client site is a constraint. On a maintenance project, the goal is "the site stays secure and supported", and the PHP version is how we measure it. **(reviewer)**
3. Each goal is an outcome for a person, not a feature. **(script)** warns about a goal that starts with "Build", "Add", "Create", "Make", or "Implement". **(reviewer)** decides.
4. Each goal has `**Measure:**`, `**Target:**` with a number, `**Method:**`, and `**By:**` with a date. **(script)**
5. Do not put solution words in **Problem**. **(reviewer)**
6. Each non-goal has a reason. Each assumption has a test and a date. Each risk has a type, an owner, and a plan. **(script)**
7. Risk types: `value`, `usability`, `feasibility`, `viability`, `security`. **(script)**
8. Write "None." in an empty section. A missing section is a failure. **(script)** "None." is not valid in Summary, Problem, Users and stakeholders, Goals, and Constraints. Each project has a reason, users, and a place where it runs. **(script)**
9. Write **Summary**, **Problem**, **Users and stakeholders**, **Goals**, **Non-goals**, and **Feature map** for a person who does not write code. No code text, file paths, or function names. Item IDs and links are allowed. **(script)** warns about backticks and file paths there. The owner decides if the spec goes to the client.
10. The spec never contains a rule about how to write code or how agents work. A source can have such a rule, such as "each feature must have unit tests". Then propose a change to the correct document: `AGENTS.md`, a decision record, or `patterns.md`. **(reviewer)**
11. Do not copy text from `architecture.md`, a decision record, or a feature spec. Link to it. Each fact has one home. **(reviewer)**
12. Give each fact the level where it applies. A rule for the whole project goes in a project document. A detail of one feature goes in that feature's documents. **(reviewer)**

## IDs

| Item | Letter | Example |
| --- | --- | --- |
| Goal | G | `JAMES-G01` |
| Constraint | C | `JAMES-C01` |
| Quality target | N | `JAMES-N01` |
| Open item | O | `JAMES-O01` |

1. Use the project code from `docs/README.md`. Put the ID at the start of the line. **(script)**
2. Never reuse or renumber an ID. Mark a removed item `[retired]`, and keep it. **(script)** finds duplicates.

## Feature map

1. Each feature has a rank, the goal or constraint IDs that it serves, and the features that it depends on. Rank 1 is the most important. **(script)**
2. The map has no status. The status is in `docs/README.md`. **(script)**: each feature is in both files.
3. Build order: dependencies first, then rank. A feature starts only when the features that it depends on are Done. From the features that can start, start the one with the lowest rank number.
4. Each goal is served by one or more features, before the spec is Approved. **(script)**
5. **(script)** fails on a dependency loop and on a dependency that is not in the map. It warns when a feature depends on a feature with a higher rank number. That feature must then be built first.
6. When the project has milestones, the map can have a **Milestone** column. Each name in it is in the **Milestones** table. **(script)** There is no level between the project and the features. A large feature splits into more features.

## Traceability to features

1. Each feature spec has a `**Goals:**` line with one or more goal or constraint IDs. Maintenance work, such as a PHP upgrade, traces to the constraint that it keeps true. Never invent a goal to pass the check. **(script)**
2. A QA or SEC case can list quality target IDs in its `**Covers:**` line. **(script)** warns about a quality target with no case. Some targets apply to the whole product, such as the page speed of all pages. Test them in a project test plan, or with one case that names all the pages.
3. A feature spec cannot be Approved before `PROJECT.md` is Approved. **(script)**

## Pre-mortem

Do it for each project, before the spec is Approved.

1. Imagine that the project failed one year from now. List the reasons that the sources suggest. Examples: a vague goal, a conflict between sources, a weak integration, or a client who is not available.
2. Make each reason a risk, with its type, owner, and plan.
3. Write the date on the `**Pre-mortem:**` line. **(script)**: without a date, the spec cannot be Approved.
4. The owner adds risks during the review of the open items. The owner knows facts that no document states.
5. "None." in **Risks** is valid only with a pre-mortem date. **(script)**

## Approval and authority

1. A Draft spec is not authority. An Approved spec is authority.
2. The spec cannot be Approved with a blocking open item, a `(proposed)` marker, or no pre-mortem date. **(script)** Open items that do not block can stay open.
3. When the owner approves, write the name and the date on `**Approved by:**`. **(script)**
4. Only the owner approves a change to goals, non-goals, and constraints. An agent proposes the change. An agent can fix a link or a typing error.
5. A feature spec can conflict with the spec: it builds a non-goal, breaks a constraint, or misses a quality target. Then stop. Add an open item to the feature spec. The owner changes one of the two documents. **(reviewer)**
6. Record each approved change in **Changes**, with the date, the reason, and the approver.
7. When the owner settles a question directly, record its ID, the question, **Decision:**, and **Decided by:**. Add `[closed]` after the ID. Omit options and a recommendation when you did not present them.

## Review the spec

1. Review the spec when a feature changes to Done, and when a goal, non-goal, or constraint changes.
2. A review: confirm that each goal, non-goal, constraint, and quality target is still correct. Confirm that the feature map is still correct.
3. Then update `**Last review:**` and `**Done at last review:**` (the features that are Done in `docs/README.md`).
4. **(script)** warns when `docs/README.md` has a Done feature that is not on the `**Done at last review:**` line. A warning does not stop urgent work. It stays until someone does the review.

## When you change something

You own the ripple. Your change can affect other files: an ID, a goal, a feature, a status, or a decision record. Update each affected file in the same change. Run the checkers before you hand back the work. A broken link or a missing trace is a failure of your work.
