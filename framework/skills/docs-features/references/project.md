# Project spec (PROJECT.md)

**Goal:** each person and each agent knows why the project exists, who it is for, what success is, and what it does not do.

Copy [../assets/PROJECT-template.md](../assets/PROJECT-template.md) to `docs/project/PROJECT.md` to start.
The project spec is the top of the document tree. Each feature spec traces to a goal or a constraint in it. Each QA or SEC case can trace to a quality target in it.

Each rule below has a mark. **(script)**: `check_project_spec.py` checks it. **(reviewer)**: a person or the reviewer checks it.

## Start the spec

1. Put new intake documents in `docs/intake/`. Keep an existing owner spec at its supplied location when you can read it there. List it in **Sources**.
2. Read the intake and the supplied owner specs. For an existing project, read the code that the spec describes.
3. Check the latest controlling source before you ask a question. State the conflicting sources when the current sources disagree.
4. Before the Draft, ask only for missing sources or product decisions that prevent a useful Draft. Ask one question at a time. Give options and a recommendation when you can. Use the owner's requested format.
5. When the owner asks for an interview first, resolve remaining product decisions in that interview. Otherwise, record unresolved decisions as Draft open items. Give each item options, a recommendation, and a `**Blocking:**` line. Send implementation questions to design or a spike. Record hard-to-change choices in decision records.
6. Do the scope check and the pre-mortem (see below).
7. Tell the owner: "The draft is ready. N open items block it. Feature specs cannot start until they are closed." Then work through the open items with the owner, one at a time. Record each decision in the open item, and update the spec.
8. The owner approves the spec. Then feature specs can start.
9. Before you write related feature specs, start the [shared contracts register](contracts.md) when the feature map shows a shared contract.
10. When a source defines settings or defaults, record them in `docs/project/settings.md` with the [settings skill](../../settings/SKILL.md). Feature specs cite the affected settings entries.

## Intake folder

1. Git ignores `docs/intake/` by default. Source documents can hold personal data or secrets. The owner can change this with the setup answer `git_tracks.intake`.
2. List each intake file in **Sources**: the file name, a one-line summary, and the date that you read it. **(script)** warns about a file that is not in the table. When the spec is Approved, it is a failure.
3. Never copy personal data or a secret from a source into a spec. **(reviewer)**
4. When the owner adds or revises a source, read the new or changed material. Compare it with the approved specs. The owner approves scope changes.
5. Keep intake as evidence. When the owner approves the specs that carry a source section, link those specs in **Sources**. Mark the source section superseded only when the owner confirms the transfer.
6. Keep any section that the owner still treats as binding. When only part of a source is superseded, name that part. Preserve the original source and links.

## Write the spec

1. Never write a fact that no source gives. When you suggest a value to fill a gap, write `(proposed)` after it. Only the owner's approval removes the marker. **(script)**: a marker blocks the Approved status.
2. Goal or constraint: ask "Can we trade this away to save time or money?" Yes: it is a goal. No: it is a constraint. Example: "PHP 8.2 or later" on a client site is a constraint. On a maintenance project, the goal is "the site stays secure and supported", and the PHP version is how we measure it. **(reviewer)**
3. Each goal is an outcome for a person, not a feature. **(script)** warns about a goal that starts with "Build", "Add", "Create", "Make", or "Implement". **(reviewer)** decides.
4. Each goal has `**Measure:**`, `**Target:**` with a number, and `**Method:**`. **(script)**
    The spec has no deadlines. Never propose, ask for, or write a goal date, a test-by date, or a milestone date. A project manager sets the schedule outside the framework. Order the work by dependencies.
5. In **Problem**, give a fact from a source. Write "Not measured" for a baseline you do not have. Do not include the solution. **(reviewer)**
6. Each non-goal has a reason. Each assumption has a test. Each risk has a type, an owner, and a plan. **(script)**
7. Risk types: `value`, `usability`, `feasibility`, `viability`, `security`. **(script)**
8. Write "None." in an empty section. A missing section is a failure. **(script)** "None." is not valid in Summary, Problem, Users and stakeholders, Goals, and Constraints. Each project has a reason, users, and a place where it runs. **(script)**
9. Write **Summary**, **Problem**, **Users and stakeholders**, **Goals**, **Non-goals**, and **Feature map** for a person who does not write code. No code text, file paths, or function names. Item IDs and links are allowed. **(script)** warns about backticks and file paths there. The owner decides if the spec goes to the client.
10. The spec never contains a rule about how to write code or how agents work. A source can have such a rule, such as "each feature must have unit tests". Then propose a change to the correct document: `AGENTS.md`, a decision record, or `patterns.md`. **(reviewer)**
11. Do not copy text from `architecture.md`, a decision record, or a feature spec. Link to it. Each fact has one home. **(reviewer)**
12. Give each fact the level where it applies. A rule for the whole project goes in a project document. A detail of one feature goes in that feature's documents. **(reviewer)**
    Number each milestone with a positive integer. Assign each feature to one milestone. Put the feature folder under `docs/milestones/milestone-<number>/`. **(script)**

13. List the users and stakeholders of the current scope. A stakeholder can be affected without using the product. Describe future audiences outside the current scope in **Non-goals**.
14. Put excluded work in **Non-goals**. Put a value that a person can change in the settings register. **(reviewer)**
15. Keep a target for the whole product or a shared behavior in **Quality targets**. Put a result that only one feature must produce in that feature's requirements.
16. Accessibility applies to every application, not only web applications. Define testable accessibility targets for each supported interface and platform. Use WCAG 2.2 AA for web content and applicable accessibility criteria and native platform standards for other interfaces. Link the QA cases that verify these targets.
    Accessibility is a required baseline from the first release, also for a personal or internal tool. Never ask the owner whether to include it. Ask only about needs beyond the baseline. **(script)**: an Approved spec has an accessibility quality target.

17. When features share threat facts, record a **Data and threat summary**. State protected data categories, actors, trust boundaries, and approved test scope. SEC files link to the summary and state additions or narrower scope.
    The summary is the project threat model. List the attackers in scope and out of scope. The owner approves it with the spec.
    Default for a local, sandboxed, one-user app: a process of the same user that edits the app's own container is out of scope. The app checks its stored data at load, and refuses a file that does not decode.

## IDs

| Item | Letter | Example |
| --- | --- | --- |
| Goal | G | `JAMES-G01` |
| Constraint | C | `JAMES-C01` |
| Quality target | N | `JAMES-N01` |
| Assumption | A | `JAMES-A01` |
| Open item | O | `JAMES-O01` |

1. Use the project code from `docs/README.md`. Put the ID at the start of the line. For an assumption, use the **ID** column. **(script)**
2. Never reuse or renumber an ID. Mark a removed item `[retired]`, and keep it. **(script)** finds duplicates.

## Feature map

1. Each feature has a rank, the goal or constraint IDs that it serves, and the features that it depends on. Rank 1 is the most important. **(script)**
2. The map has no status. The status is in `docs/README.md`. **(script)**: each feature is in both files.
3. Build order: dependencies first, then rank. A feature starts only when the features that it depends on are Done. From the features that can start, start the one with the lowest rank number.
    A shared screen is a dependency when a feature needs another feature to create it. Put the creating feature in **Depends on**.
    The prerequisite work must be available on the feature branch. A later milestone also waits for the earlier milestone tests.
4. Each goal is served by one or more features, before the spec is Approved. **(script)**
5. **(script)** fails on a dependency loop and on a dependency that is not in the map. It warns when a feature depends on a feature with a higher rank number. That feature must then be built first.
6. Each feature has a number in the **Milestone** column. Each number is in the **Milestones** table. The first row is milestone 1. **(script)**
    A milestone groups features. A large feature splits into more features. Put each feature that milestone 1 does not need in a later milestone.
7. After you draft the feature specs, compare each **Goals:** line with **Serves**. Check that a requirement contributes to the goal's measure.
8. Compare each feature's **Related** rows of type **Depends on** with the map. Record only build prerequisites in the map. Keep references in **Related**. **(script)** warns when the feature dependencies differ.

## Scope check

Do it before the Draft is ready, and each time that the owner adds a source. A plan can grow larger than the product. This check keeps the first release small.

1. Find the earliest source: the first brief or request from the owner. It gives the core job of the product.
2. For each feature, find the earliest source that asks for it.
3. When only a later source asks for a feature, ask the owner: "Is this feature in milestone 1?" Record the answer as a closed open item.
4. Milestone 1 holds the smallest set of features that does the core job of the earliest source. Put each other feature in a later milestone.
5. Write the **Milestone 1 size:** line: the expected number of features, requirements, and tasks. The owner approves it with the spec. **(script)**: an Approved spec needs the line.
    The milestone size counts work, not money or time. It is not the run limit of the coordinator.
6. **(script)** counts the tasks in the task maps and the task files of milestone 1. It fails when a count is more than 125 percent of the milestone size. Then stop, and show the owner the counts.
7. The owner removes work, or approves a new milestone size. Record a new milestone size in **Changes**.
8. Plan tasks only for the current milestone: the first milestone in the table with a feature that is not Done. A feature in a later milestone keeps its feature spec, and gets no tasks.

## Traceability to features

1. Each feature spec has a `**Goals:**` line with one or more goal or constraint IDs. Maintenance work, such as a PHP upgrade, traces to the constraint that it keeps true. Never invent a goal to pass the check. **(script)**
2. A QA or SEC case can list a quality target, goal, or assumption ID in **Covers**. It does this when the case verifies it. **(script)** checks those IDs and warns about a quality target with no case.
3. When a goal method needs work, link its case, test plan, or task in **Verification:**. For manual or external measurement, state who measures it and what evidence to keep.
4. Give each new assumption an ID. Name its case, task, test plan, or evidence in **Verification**. Use existing evidence when it settles the assumption.
5. If unproved feasibility blocks implementation, plan a spike before the affected work. **(script)** warns when a tracked goal or numbered assumption has no verification reference.
6. A feature spec cannot be Approved before `PROJECT.md` is Approved. **(script)**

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
    Three more items block the approval: an intake file that is not in **Sources**, a feature with no milestone, and no **Milestone 1 size:** line. **(script)**
3. When the owner approves, write the name and the date on `**Approved by:**`. **(script)**
4. Only the owner approves a change to goals, non-goals, and constraints. An agent proposes the change. An agent can fix a link or a typing error.
5. A feature spec can conflict with the spec: it builds a non-goal, breaks a constraint, or misses a quality target. Then stop. Add an open item to the feature spec. The owner changes one of the two documents. **(reviewer)**
6. Record each approved change in **Changes**, with the date, the reason, and the approver.
7. When the owner settles a question directly, record its ID, the question, **Decision:**, and **Decided by:**. Add `[closed]` after the ID. Omit options and a recommendation when you did not present them.

## Review the spec

1. Review the spec when a feature changes to Done, and when a goal, non-goal, or constraint changes.
2. A review: confirm that each goal, non-goal, constraint, and quality target is still correct. Compare the feature map with the feature specs. Check new or changed terms against the glossary.
3. Then update `**Last review:**` and `**Done at last review:**` (the features that are Done in `docs/README.md`).
4. **(script)** warns when `docs/README.md` has a Done feature that is not on the `**Done at last review:**` line. A warning does not stop urgent work. It stays until someone does the review.

## When you change something

You own the ripple. Your change can affect other files: an ID, a goal, a feature, a status, or a decision record. Update each affected file in the same change. Run the checkers before you hand back the work. A broken link or a missing trace is a failure of your work.
