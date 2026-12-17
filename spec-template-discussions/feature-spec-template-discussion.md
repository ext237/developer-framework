# Feature spec template: discussion

Working notes for the feature-level spec templates. This folder is temporary. When the decisions are final, we move each result to its permanent location and then delete this file. The location is a skill, a template, a reference, or `REFERENCES.md`.

**Status:** All decisions made and moved to the framework (2026-12-17). See section 11. Keep this file as the record of the reasons until all the template discussions are done.
**Started:** 2026-12-17
**Owner:** Joe Lippeatt

## 1. Why this document exists

**Scope of this discussion:** we design the feature templates and the process around them, not the features of one product. The test for each decision: does the feature document give developers, QA, and security a clear, testable, and complete "what"? Then the tasks below it need few new decisions.

The feature level sits between the project and the tasks:

```text
PROJECT.md  ->  feature folder (feature spec, UX, QA, SEC)  ->  TASKS map  ->  task files  ->  code and tests
```

**In this discussion:** the feature spec, the UX document, a possible feature design document, and a possible "feature set" level. **Not in this discussion:** the details of the QA and SEC documents. They will have their own discussions, not started yet (`qa-spec-template-discussion.md` and `security-spec-template-discussion.md`). Here we only decide what the feature spec must give them.

**This is a review and an upgrade, not a new template.** The `docs-features` skill already has a feature spec with goal, scope, IDs, `[security]` tags, open items, and change rules. It has a requirement form and a 10-point quality check (`asd-ste100/references/requirements.md`). It has an optional UX document with screen states and interactions. It has traceability up to `PROJECT.md` and down to QA and SEC cases. The research agrees with most of it. Section 4 lists what stays. Section 5 lists the gaps.

**Related:** the task discussion is parked (`task-spec-template-discussion.md`). Some feature decisions here change task decisions there. Its status line lists the links.

## 2. Research method

The same three types of sources as the task discussion:

1. **Agent tool makers and their critics:** GitHub Spec Kit and AWS Kiro. Also Birgitta Böckeler's review of both on martinfowler.com.
2. **Measured studies:** requirement ambiguity and code generation, and issue quality for agents.
3. **Expert practice:** requirements engineering (EARS, INCOSE), and agile discovery (Example Mapping, Specification by Example, story mapping). Also design documents (Google), UI states (Scott Hurff), test design (ISTQB), and threat modeling (Shostack).

Section 9 has each source. We write our own text. We do not copy.

## 3. What the research says (the principles)

| # | Habit | Evidence | Source |
| --- | --- | --- | --- |
| F1 | **Ambiguity costs more than length.** A requirement with two readings gives wrong code, also with examples. | A 1,304-task benchmark found a large gap in results between clear and ambiguous requirements. A second study found that small ambiguities made models write wrong code even when input and output examples were present. | Orchid (arXiv 2604.21505), arXiv 2505.07270 |
| F2 | **Models do not find their own gaps.** A separate reader must look for them before approval. | In Ambig-SWE, most models could not tell a complete task from an incomplete one. Only one model reached 84% accuracy. Spec Kit adds a separate "clarify" step before the plan for this reason. | arXiv 2502.13069, Spec Kit |
| F3 | **Use a small, fixed set of requirement patterns.** Write error behavior as its own pattern. | EARS has five patterns: always true, event (When), state (While), unwanted behavior (If, then), and optional feature (Where). Its authors list missing error behavior as a common defect of free text. Kiro writes its acceptance criteria in EARS. | Mavin et al. (EARS, 2009), AWS Kiro |
| F4 | **Rules with key examples.** Each rule gets a few concrete examples. Many rules mean "split the feature". Many questions mean "not ready". | Example Mapping uses four card colors: the story, its rules, examples for each rule, and questions. Specification by Example uses key examples as both the specification and the tests. | Matt Wynne, Gojko Adzic |
| F5 | **Name the data and its states.** Entities, fields, limits, and the life cycle of each record. | Spec Kit has a "Key Entities" section. In backend generation, data-layer errors were the top cause of logic errors, approximately 48%. ISTQB test design uses state transitions for life cycles. | Spec Kit, arXiv 2605.06445, ISTQB |
| F6 | **Slice the feature into small, separately testable results.** The first slice is the thinnest path from start to end. | Spec Kit gives each user story a priority and an "independent test", so that one story alone is a working MVP. Jeff Patton calls the thinnest end-to-end path the "walking skeleton". | Spec Kit, Jeff Patton |
| F7 | **Keep "what" and "how" apart, and give the "how" a home when it is hard.** | Google design docs give context, goals and non-goals, the design, the alternatives considered, and cross-cutting concerns such as security and privacy. Kiro and Spec Kit both have a design or plan step between requirements and tasks. Böckeler found it hard to know when a spec must stay functional and when to add technical detail. | Google design docs, Kiro, Spec Kit, Böckeler |
| F8 | **Record the reason when the reason is not obvious.** | INCOSE's guide defines attributes for each requirement, such as rationale and source, next to its 42 writing rules. A rationale says why the requirement exists and what was assumed. | INCOSE GtWR v4, LSU course notes |
| F9 | **Size the process to the work.** | Böckeler saw Kiro turn a small bug into 4 user stories and 16 acceptance criteria. She found Spec Kit's many files tedious to review. The O'Reilly article on the right amount of spec: more spec for deterministic work, less for exploratory work. | Böckeler, O'Reilly |
| F10 | **Design each screen in all its states.** | Scott Hurff's "UI stack": ideal, empty, error, partial, and loading. | Scott Hurff |
| F11 | **Ask the four threat questions at the feature level.** | What are we working on? What can go wrong? What are we going to do about it? Did we do a good job? OWASP recommends this frame as a neutral start. | Shostack, OWASP |
| F12 | **Self-contained and short beats long and linked.** | In 3,180 Copilot pull requests, self-contained issues merged approximately 17% more. Issues that gave expected and edge behavior merged approximately 11% more. Long issue text merged less. | arXiv 2512.21426 |

## 4. What the current feature documents already do well (no change)

| Current rule (in `docs-features`) | Habit it meets |
| --- | --- |
| The feature spec starts with the goal: an outcome for the user, and why. | F12 |
| **Included** and **Not included** lists. | F9, F12 |
| One "must" in each requirement. The 10-point quality check: singular, testable, unambiguous, complete, consistent, bounded, error behavior, permission. | F1, F3 |
| The banned vague words ("fast", "etc.", "should"). | F1 |
| **Open items** with options, a recommendation, and a decision. A feature spec with open items stays Draft. | F2 |
| `[security]` tag, and a SEC case for each tagged requirement. | F11 |
| A UX document with screen states and the four-part interaction (trigger, rules, feedback, loops and modes). | F10 |
| A `**Goals:**` line up to `PROJECT.md`, and **Covers** lines down from QA and SEC. | F12 (no copies) |
| Retire and add, never renumber, with a **Changes** table. | Living document rule |

## 5. Gaps found

| # | Gap | Habit | Decision |
| --- | --- | --- | --- |
| G1 | The plan for this folder asks if we need a "feature set" level (release, milestone, or epic). Not decided. | F6, F9 | FS-D01 |
| G2 | It is not written where a bug fix and maintenance work live: a feature, a defect record, or both. | F9 | FS-D02 |
| G3 | The requirement form has one pattern ("When ... must"). States, error behavior, and optional parts do not fit it. | F3 | FS-D03 |
| G4 | Rule 12 keeps examples apart from the requirements. A reader cannot see which example belongs to which rule. | F4 | FS-D04 |
| G5 | Actors and permissions are spread across requirements and the SEC threat summary. No single list of roles and what each can do. | F11, F12 | FS-D05 |
| G6 | No section for the data: entities, fields, limits, sensitivity, and the life cycle of a record. | F5 | FS-D06 |
| G7 | No slices. The order of the work is first decided in the task map, after the feature spec is approved. | F6 | FS-D07 |
| G8 | No place for the reason behind a number or a rule. An agent can "fix" a limit that looks wrong. | F8 | FS-D08 |
| G9 | No home for the feature's technical design (data model, API contract, alternatives) between the feature spec and the tasks. Today the task author makes these choices one task at a time. The design check then finds conflicts between tasks. | F7 | FS-D09 |
| G10 | No cold-reader check on the feature spec before approval. Tasks have one, feature specs do not. | F2 | FS-D10 |
| G11 | No signal for a feature that is too large or not ready. | F4, F9 | FS-D11 |
| G12 | The UX states have no "partial" state and no first-use state. | F10 | FS-D12 |
| G13 | No feature-level success measure. Spec Kit has one. Do we need it? | F9 | FS-D13 |

**What the framework already has for each decision (review of 2026-12-17):**

| Decision | Already covered | Where |
| --- | --- | --- |
| FS-D03 EARS | Partly. One form ("When ... must"), and an "error behavior" check. | `asd-ste100/references/requirements.md` |
| FS-D04 Examples under rules | No. Rule 12 keeps examples apart. | `feature-spec.md` rule 12 |
| FS-D05 Actors | Partly. Actors are in the SEC threat summary. A "permission" check on each requirement. | SEC template, `requirements.md` |
| FS-D06 Data | No. The architecture template has no data model. | |
| FS-D07 Slices | Partly, at the task level only: the first task is the thinnest end-to-end path. | `docs-tasks/references/plan.md` |
| FS-D08 Why line | No. | |
| FS-D09 Design document | Partly. Decision records (ADRs) for hard choices. Design notes for one feature go in its UX document. No place for API and data contracts. | `docs-project` |
| FS-D10 Clarity check | Partly. A document review exists, but no cold reader before approval. | `docs-features/references/review.md` |
| FS-D11 Size signals | Partly. More than 15 tasks: split the feature. | `docs-tasks/references/plan.md` |
| FS-D12 UX states | Partly. Five states, without partial and first use. | UX template |
| FS-D13 Success measure | Yes. Project goals and quality targets have the measures. | `PROJECT.md` |

## 6. Proposed feature spec structure (draft 1)

**File:** no change. `docs/features/<ID>-<description>/<ID>-FEATURE.md`.

| # | Section | Mark | Contents | Decision |
| --- | --- | --- | --- | --- |
| 1 | Header lines | Same | Status, Approved by, Sources, Goals | |
| 2 | Goal | Same | The outcome for the user, and why. One to three sentences. | |
| 2a | Digest and open items | New | A short summary for people, and all open items with recommendations (author and clarity check). | FS-D14 |
| 3 | Scope | Changed | **Included** and **Not included**. Each "not included" item has a reason. | Same as PROJECT non-goals |
| 4 | Actors | New | Table: role, what it can do, what it must not do. | FS-D05 |
| 5 | Data | New | Entities and fields (type, required, limits, sensitivity). A state table for each record with a life cycle. "None." when the feature stores nothing. | FS-D06 |
| 6 | Requirements | Changed | EARS patterns. Key examples under each rule. Optional **Why:** line. | FS-D03, FS-D04, FS-D08 |
| 7 | Slices | New | The results in build order. Slice 1 is the walking skeleton. Each slice lists its requirement IDs. | FS-D07 |
| 8 | Changes | Same | Date, change, reason. | |
| 9 | Related | New | Path, type, and one sentence for each related document. References only. Replaces Dependencies. | FS-D15 |

**Other documents in the feature folder:**

| Document | Mark | When | Decision |
| --- | --- | --- | --- |
| UX | Changed | Optional, as now. Add the partial and first-use states. | FS-D12 |
| DESIGN | New | Optional, with fixed triggers. | FS-D09 |
| QA, SEC | Later | Their own discussions. | |

**Example of the new parts (illustration only, not final text):**

```markdown
## Actors

| Role | Can | Must not |
| --- | --- | --- |
| Company admin | See and export the history of each task in the company. | See tasks of other companies. |
| Staff | See the history of the tasks assigned to them. | Export history. |
| Client | Nothing in this feature. | See any history. |

## Data

**Entity:** `task_field_change` (new)

| Field | Type | Required | Limits | Sensitivity |
| --- | --- | --- | --- | --- |
| `task_id` | integer | Yes | Existing task | Internal |
| `field` | text | Yes | One of: `title`, `status`, `due_date` | Internal |
| `old_value`, `new_value` | text | No | 0 to 2,000 characters | Internal |
| `changed_by` | integer | Yes | Existing user | Personal |

**States:** None. A row never changes after it is written.

## Requirements

**JAMES-004-R01** When a user saves a task with a changed `title`, `status`, or `due_date`, the system must write one `task_field_change` row for each changed field.

- Example: the title changes from "Call" to "Call Bob". One row: `field = title`, `old_value = Call`, `new_value = Call Bob`.
- Example: the user saves with no change. No row.

**JAMES-004-R02** If the history write fails, then the system must not save the task change.
**Why:** the client's auditor needs a complete history (source: kickoff notes, 2026-12-02).

**JAMES-004-R03** If the history write fails, then the system must show "The change was not saved. Try again."

## Slices

1. **Walking skeleton:** one title change is saved and shown in the history list. JAMES-004-R01, JAMES-004-R05.
2. **All fields and errors:** JAMES-004-R02, JAMES-004-R03.
3. **Export:** JAMES-004-R06, JAMES-004-R07.
```

## 7. Decisions to make

We decide these one at a time. Each item has options and a recommendation. Each new rule has a check mark: **script** or **reviewer** (PS-D15).

**FS-D01** Do we add a "feature set" level between the project and the feature?

**Context:** G1. The plan for this folder asks this question. Other names: epic, release, milestone.
**Options:**
A) No new level. The `PROJECT.md` feature map (rank, dependencies, goals) already orders the features. Add an optional **Milestone** column to the feature map when the project uses milestones. A large feature splits into features, as now (more than 15 tasks).
B) A new folder level `docs/sets/<ID>/` with its own spec, between the project and the features.
C) A tag only: a **Set:** line in each feature spec.
**Recommendation:** A. A set document has no facts that the feature map and the feature specs do not already hold. It is one more file to read and keep in step (Böckeler's review burden). Check mark: milestone names in the map exist in the **Milestones** table (**script**).
**Decision:** A, decided 2026-12-17 by Joe. No feature set level. Optional **Milestone** column in the `PROJECT.md` feature map. A large feature splits into features.

**FS-D02** Where do a bug fix and maintenance work live?

**Review of the framework (2026-12-17).** Most of this is already in the skills and agents:

| Case | Already in the framework | Where |
| --- | --- | --- |
| Code review or security review finds a problem before the merge | One findings file for each task. One handoff to the developer with all findings. Each reviewer checks its own findings on the fix commit. Lessons from Blocking and Major findings. | `team-workflow` "Review stage", `.agents/runs/<task ID>/findings.md` |
| QA or SEC test fails before the merge | QA and security write a defect record for each failure. The developer must not change a QA or SEC test. | `qa` and `security` agents, `developer` agent "You must not" rule 3 |
| A problem in the live system | An incident record in `docs/incidents/`. It leads to 0 or more defects. | `docs-incidents` |
| A defect (any source) | Reproduce with a failing test, fix the cause, record each attempt, stop after 2 failed attempts. Security defects never in a public issue. | `defects` |
| Where defect records go | One tracker for each project, chosen in setup: `docs/defects/` files (default) or GitHub issues. | `setup/interview.md` (`defect_tracker`), project `AGENTS.md` |
| Maintenance with no behavior change | A feature spec that traces to the constraint that it keeps true. | `docs-features/references/feature-spec.md` rule 13 |

**Gaps found in the review:**

1. **Two rules disagree.** `defects/references/records.md` says a defect found and fixed in the same change needs no record. The `qa` agent says to write a record for each failure. A QA failure before the merge is normally fixed in the same change.
2. **The loop has no limit.** The review stage sends findings back to the developer. It does not say what happens when the fix fails the check again. The `defects` skill stops after 2 failed attempts. The review stage has no such rule.
3. **The QA loop is not written.** The coordinator's order of work says "`qa` and `security` test", then the definition of done. It does not say that a failed case goes back to the developer in the same way as review findings.
4. **The default tracker.** The owner's view: a bug found after release is a GitHub issue. The setup default is `docs/defects/` files.

**Owner's view (2026-12-17):** a bug found after release is a GitHub issue that is tracked and fixed. A defect found by code review, security review, or QA goes back in a loop to the agent that owns the fix. Then it goes to the reviewer again.

**Proposed changes (to decide one at a time):**

- **FS-D02a** Before the merge, a failed QA or SEC case uses the same loop as review findings. The case goes into the task's findings file, the developer fixes it, and the same agent tests again. No defect record when the fix is in the same change. A record only when the change merges without the fix. This fixes gaps 1 and 3.
  **Decision (2026-12-17, Joe), replaces the proposal above:** each defect gets a record, from any source (review, security, QA, or after release). The agent that fixes it reads the record. Defect records live in one place for each project, easy for a person to find. Do not spread them across run folders and directories. Remove the "no record when fixed in the same change" rule. The findings file in `.agents/runs/` stays only as the raw output of a review, and links to the records.
  **Decision (2026-12-17, Joe), where the records live:**
  1. A bug reported after release is a GitHub issue.
  2. Defects found during development go in one file for each feature, in the feature folder: `<feature ID>-DEFECTS.md`, such as `JAMES-004-DEFECTS.md`. Each defect keeps its full history in that file: finding, rejection, repair, and each round. No GitHub issue for a development defect.
  3. Security defects: a draft GitHub security advisory, when the repository can have one. The DEFECTS file gets a one-line pointer. Otherwise, the Git-ignored `security-defects/` folder (rule 4). This replaces the first idea: the DEFECTS file in a private repository. A private repository cannot have an advisory, and it can become public later.
  4. The documentation agent does a check one time, when the first feature folder is created. It finds out if a private GitHub security advisory can be created. When it cannot, the agent adds this line to the project's `AGENTS.md`: `Security defects: <feature folder>/security-defects/ (Git-ignored)`, and adds `security-defects/` to `.gitignore`. The skills read the `AGENTS.md` line. The agent does not edit the installed skills, because they are locked and an update replaces them. (Decided 2026-12-17, Joe.)
- **FS-D02b** Loop limit. **Closed 2026-12-17 (Joe): not a feature documentation question, and already covered.** With FS-D02a, each defect has a record, so the `defects` skill rule applies: after 2 failed attempts, stop and escalate. The coordinator already sends a task that fails its tests again to the next tier up (`team-workflow/references/coordinator.md` rule 5).
- **FS-D02c** After release, a defect is always a GitHub issue with the label `defect`. A security defect is a draft GitHub security advisory, never a public issue. `docs/defects/` files stay only for projects with no GitHub. This fixes gap 4. It changes the setup default.

**Original options (before the review):**
A) **By type of change.**
   - New or changed behavior: a feature (a new feature spec, or new requirements in an existing feature spec).
   - A defect, when the code does not do what an Approved requirement says: a defect record. Also a `bugfix` task in the folder of the feature that owns the broken requirement. No feature spec change.
   - Maintenance with no behavior change, such as an upgrade or a refactor: a feature spec, as now. It traces to the constraint it keeps true. Its requirements are the facts that must stay true.
B) Each change is a feature with a feature spec, also a one-line fix.
C) Defects and maintenance live outside `docs/features/`.
**Recommendation:** A. A defect does not change the "what", so it needs no feature spec change. It still needs a test and a link to the requirement that it breaks. Check marks: a `bugfix` task names a defect ID and a requirement ID (**script**).
**Decision:** Decided 2026-12-17 by Joe. See FS-D02a, FS-D02b, and FS-D02c above. This also answers task decision TS-D04.

**FS-D03** Do we use the five EARS patterns for requirements?

**Context:** G3, F3. The current form is one EARS pattern (event-driven).
**Options:**
A) Use the five patterns, with fixed opening words:

| Pattern | Form |
| --- | --- |
| Always | The `<system>` must `<response>`. |
| Event | When `<trigger>`, the `<system>` must `<response>`. |
| State | While `<state>`, the `<system>` must `<response>`. |
| Unwanted behavior | If `<condition>`, then the `<system>` must `<response>`. |
| Optional part | Where `<setting or option is on>`, the `<system>` must `<response>`. |

   "If, then" is only for unwanted behavior: errors, failures, and misuse. Patterns can combine in this order: While, When.
B) Keep the one current form.
C) User stories ("As a ... I want ... so that ...") with acceptance criteria.
**Recommendation:** A. A script can check the opening words. The "If, then" pattern makes the error behavior visible: for each "When" requirement that can fail, the reviewer looks for its "If" partner. User stories (C) give the "why", but our Goal line and the FS-D08 **Why:** line already do that. Check marks: each requirement starts with one of the 5 forms (**script**), a "When" requirement that can fail has an "If" partner (**reviewer**).
**Decision:** A, decided 2026-12-17 by Claude (owner delegated: use it if it is an industry standard). EARS is a published standard pattern set (Rolls-Royce, RE 2009) in wide use, and Kiro uses it for agent specs. The fixed opening words give an agent one reading of each requirement, and let a script check the form. Keep "must" (not "shall"), as `asd-ste100` already says.

**FS-D04** Do key examples go under each requirement?

**Context:** G4, F4, task habit T7 (a rule shown only in an example is often missed).
**Options:**
A) Allow 0 to 3 example lines directly under a requirement. Each starts with "Example:" and gives exact values. The requirement text still states the full rule. QA cases start from these examples.
B) Keep the examples in a separate section, as now (rule 12).
C) Require examples for each requirement.
**Recommendation:** A. The example sits next to its rule, so a reader and a script can pair them. Required examples (C) add text to simple rules. Change rule 12 to: "Label each example. Put it under its requirement. An example never adds a rule that the requirement text does not state." Check marks: example lines start with "Example:" (**script**), an example adds no new rule (**reviewer**, in the FS-D10 clarity check).
**Decision:** A, decided 2026-12-17 by Claude (delegated). An example next to its rule is read together with the rule in a coding session.

**FS-D05** Do we add an **Actors** section?

**Context:** G5, F11. Permissions are in single requirements. The SEC threat summary also lists actors. That is two homes.
**Options:**
A) An **Actors** table in the feature spec: role, what it can do, and what it must not do. Role names come from the roles that the project already has. A new role is an open item for the owner. The SEC threat summary links to this table, and does not copy it.
B) No change.
**Recommendation:** A. The "must not" column gives security and QA their denied-user cases directly. Each permission requirement uses a role name from the table. Check marks: table present, or "None." for a feature with no users (**script**), each role in a `[security]` requirement is in the table (**script**).
**Decision:** A, decided 2026-12-17 by Claude (delegated). One home for roles; gives QA and security their denied-user cases.

**FS-D06** Do we add a **Data** section?

**Context:** G6, F5. Data-layer errors were the top cause of logic errors in the backend study.
**Options:**
A) A **Data** section. For each entity that the feature creates or changes, it has a field table: field, type, required, limits, and sensitivity. A record can have a life cycle. Then it also has a state table: state, event, next state, and who can do it. "None." when the feature stores nothing.
B) Put the data model in the design document only (FS-D09).
C) No change.
**Recommendation:** A, at the "what" level: fields and rules, not table indexes or column types of one database. The design document (FS-D09) adds the "how" when it exists. The sensitivity column (Public, Internal, Personal, Secret) feeds the SEC document and the task **Controls** (TS-D03). The state table lets QA write state-transition cases. Check marks: sensitivity value from the closed list (**script**), each state in a requirement is in the state table (**script**), fields are complete (**reviewer**).
**Decision:** A, decided 2026-12-17 by Claude (delegated). Data-layer errors are the top cause of logic errors in the measured study.

**FS-D07** Do we add **Slices** to the feature spec?

**Context:** G7, F6. Today the task map first decides the build order.
**Options:**
A) A **Slices** section: a numbered list of results in build order. Slice 1 is the walking skeleton. Each slice names its requirement IDs and can be tested alone. The task map then splits each slice into tasks.
B) User stories with priorities (P1, P2), as in Spec Kit.
C) No change. The task map decides.
**Recommendation:** A. The owner approves the order of value with the feature spec, before the tasks. A slice is a natural place to stop when time runs out. It is shorter than a set of user stories. Check marks: each requirement is in one slice (**script**), each task in the task map names its slice (**script**).
**Decision:** A, decided 2026-12-17 by Claude (delegated). The owner approves the order of value with the feature spec.
**Reversed 2026-12-17 by Joe:** no slices. A slice adds a layer between the feature and its tasks that gives little value. Removed from the template, the rules, the clarity check, the review, and `check_feature_docs.py`.

**FS-D08** Do we add a **Why:** line to requirements?

**Context:** G8, F8.
**Options:**
A) Optional. Required when the requirement has a number, a limit, or a rule from outside the code (law, a client, a contract). The line gives the reason and its source.
B) Required for each requirement.
C) No change.
**Recommendation:** A. A reason stops an agent from "correcting" a limit that looks wrong. It also helps the coordinator answer a task question without the owner. A reason for each obvious requirement (B) is noise. Check marks: a requirement with a digit has a **Why:** line or a `[src: ...]` tag (**script**, warning), the reason is true (**reviewer**).
**Decision:** A, decided 2026-12-17 by Claude (delegated). A reason stops an agent from "fixing" a limit that looks wrong.

**FS-D09** Do we add an optional feature design document?

**Context:** G9, F7. Today each task file makes its own design choices (names, data shapes, routes). The task design check (issue #55 D7) then looks for conflicts between tasks. Spec Kit (plan, data model, contracts) and Kiro (design.md) both put a design step here.
**Options:**
A) An optional `<ID>-DESIGN.md`. It is required when one of these is true:
   - the feature adds or changes a database schema;
   - the feature adds or changes a public API, an event, or a file format that other code uses;
   - the feature changes code in 2 or more modules;
   - there are 2 or more workable ways to build it.

   Contents: context, approach, data model, contracts (routes, payloads, errors), alternatives considered, cross-cutting concerns (security, privacy, performance, logging), and rollout or migration. A `t3` model writes it. The owner approves it when it has a choice that is hard to change. Such a choice also gets a decision record (ADR), as PS-D14 says.
B) No design document. The design stays in the task files and the ADRs.
C) A required design document for each feature.
**Recommendation:** A. The tasks then tag their choices `[src: JAMES-004-DESIGN]` in place of `new`. The task design check finds fewer conflicts, because the contract is decided once. Required for each feature (C) is the overkill that Böckeler warns about. Check marks: the triggers (**script**), alternatives section not empty (**script**), and the design is sound (**reviewer**, `t3`). For the triggers, the script can find schema files and routes in the task **Changes** lists, and warns when no DESIGN exists.
**Decision:** A, decided 2026-12-17 by Joe.

**FS-D10** Do we add a clarity check before a feature spec is Approved?

**Context:** G10, F1, F2. Tasks have a cold-reader ready check. feature specs do not.
**Options:**
A) A separate agent, not the author, reads the feature spec before it moves to Approved. It also reads the UX document and the `PROJECT.md` items that the feature spec names. It writes each question that it must ask before it can plan tasks. It uses a fixed list of areas: scope, actors, data and states, and each requirement's error behavior. The other areas are limits, screen text, integrations, terms, and examples that add rules. Each question becomes an open item. The owner answers.
B) The owner's review only.
C) A full agent review of all the feature documents.
**Recommendation:** A, one time for each approval, on a `t2` model. On a later change, the check reads only the changed requirements. This is the cheapest place to find a gap: before any task file or code exists. Check marks: the `**Clarity check:**` line has a reader and a date before Approved (**script**), the questions (**reviewer**).
**Decision:** A, decided 2026-12-17 by Joe. The clarity check reads the **Related** section (FS-D15) first, and does not ask a question that a related document already answers.

**FS-D11** Do we add size and readiness signals?

**Context:** G11, F4, F9. In Example Mapping, many rules mean "split", and many questions mean "not ready".
**Options:**
A) Warnings from the checker: more than 20 active requirements, more than 4 slices, or more than 5 open items. A warning does not block approval. The author writes a reason, or splits the feature.
B) Hard limits.
C) No signals.
**Recommendation:** A. The numbers are a start, to tune from the lessons in issue #51. They agree with the current "more than 15 tasks: split the feature" rule. Check mark: **script** (warning).
**Decision:** A, decided 2026-12-17 by Claude (delegated). Warnings only, at 20 requirements, 4 slices, 5 open items. Tune from the lessons in issue #51.

**FS-D12** Do we add the partial and first-use states to the UX document?

**Context:** G12, F10.
**Options:**
A) Add **Partial** and **First use** to the states table. Partial means some data, less than the screen is made for, such as 1 row in a chart. First use means the user has never used the feature. "Not applicable." is a valid answer for each state.
B) No change.
**Recommendation:** A. It costs two table rows. A missing state is a common "awkward UI" defect. Check mark: each state row present (**script**).
**Decision:** A, decided 2026-12-17 by Claude (delegated).

**FS-D13** Does a feature get its own success measure?

**Context:** G13. Spec Kit has numbered, measurable success criteria for each feature.
**Options:**
A) No new section. A measurable outcome is a project goal measure (`G`), a project quality target (`N`), or a requirement with a number. The feature names them on its **Goals:** line and in its requirements.
B) A **Success measures** section in each feature spec.
**Recommendation:** A. Each measure has one home (H9). A feature measure that is not a requirement cannot be tested in the feature. If it can be tested, it is a requirement.
**Decision:** A, decided 2026-12-17 by Claude (delegated). No feature success section.

**FS-D14** A digest and the open items at the top of the feature spec. **Owner proposal, 2026-12-17.**

1. Below the header and the goal, above the scope: **Digest and open items**.
2. **Digest:** a very short summary of the requirements, for people. Plain words, 3 to 8 lines.
3. **Open items:** all open items, each with its recommendation. One list for the items from the author and from the clarity check (FS-D10). Each item has a source: `Author` or `Clarity check`.
4. The digest is a summary only. The requirements control when the two do not agree. The author of each requirement change updates the digest in the same change (ripple rule). The clarity check also compares the digest with the requirements.

**Decision:** Approved 2026-12-17 by Joe, with rule 4 (Claude's addition, to stop the digest and the requirements from drifting apart).

**FS-D15** A **Related** section at the end of the feature spec. **Owner proposal, 2026-12-17.**

1. The last section of the feature spec. One row for each related document: the file path, and one sentence on how it is related.
2. It replaces the **Dependencies** section, with a **Type** column: `Depends on`, `Related`, `Decision`, or `Design`. One list, not two.
3. The clarity check reads it, so it does not ask a question that a related document answers.
4. The section starts with this line: "References only. These are not work for this feature."
5. Task files do not have this section. A task keeps only its link to the feature spec and its **Depends on** line.

**Decision:** Approved 2026-12-17 by Joe, with rule 2 (Claude's addition: merge with **Dependencies**).

## 8. Notes for the skills (to move later)

**Writing rules (first ideas, for `docs-features/references/feature-spec.md`):**

1. Use the five requirement patterns (FS-D03).
2. Put key examples under their requirement. An example never adds a rule (FS-D04).
3. Use the role names from the **Actors** table, and the field names from the **Data** table, in each requirement. Never use a synonym.
4. Give each "Not included" item a reason.
5. Use the terms from the `PROJECT.md` glossary. Add a new term to the glossary, not to the feature spec.
6. Write the "what" in the feature spec. Write the "how" in the DESIGN document (FS-D09).

**Review checks to add (first ideas):**

| Check | Mark |
| --- | --- |
| Each requirement starts with one of the five forms | script |
| Example lines start with "Example:" | script |
| **Actors** present, and each role in a `[security]` requirement is in it | script |
| **Data** sensitivity values from the closed list | script |
| Each state named in a requirement is in the state table | script |
| Each requirement is in one slice | script |
| A requirement with a number has **Why:** or a source tag | script (warning) |
| DESIGN triggers met, but no DESIGN document | script (warning) |
| Clarity check line before Approved | script |
| Size signals | script (warning) |
| UX states table complete | script |
| A "When" requirement that can fail has an "If" partner | reviewer |
| An example adds no rule | reviewer (clarity check) |
| The design is sound, with real alternatives | reviewer (`t3`) |

**Common failures to test in evals (first ideas):**

1. The author writes an error case as a "When" requirement with "or show an error" at the end (two requirements in one).
2. An example shows a rule that the requirement text does not state.
3. A requirement uses a role name that is not in the **Actors** table.
4. The author puts table indexes and SQL types in the **Data** section (the "how" in the "what").
5. The clarity check reader answers its own questions with guesses.

## 9. Sources

Ideas only. We write our own text. Move these to `maintenance/REFERENCES.md` when the template is final.

**Agent tool makers and their critics:**

- [GitHub Spec Kit templates (spec, plan, checklist)](https://www.mintlify.com/github/spec-kit/advanced/templates) (Spec Kit already in REFERENCES.md)
- [Kiro specs: requirements, design, tasks](https://kiro.dev/docs/specs/concepts)
- [AWS Builder Center: Kiro specs use EARS for acceptance criteria](https://builder.aws.com/content/3Lza1kaz2WAzNe0FAOgi6hfpsFC/spec-driven-development-with-kiro-planning-a-small-feature-from-a-spec)
- [Birgitta Böckeler, Understanding Spec-Driven-Development: Kiro, spec-kit, and Tessl](https://www.martinfowler.com/articles/exploring-gen-ai/sdd-3-tools.html)
- [O'Reilly Radar, The right amount of spec for agentic development](https://oreilly.com/radar/the-right-amount-of-spec-for-agentic-development)

**Measured studies:**

- [Orchid: the impact of requirement ambiguity on LLM code generation (arXiv 2604.21505)](https://www.alphaxiv.org/abs/2604.21505)
- [Automated repair of ambiguous problem descriptions (arXiv 2505.07270)](https://arxiv.org/pdf/2505.07270)
- [Ambig-SWE: interactive agents and underspecified tasks (arXiv 2502.13069)](https://arxiv.org/html/2502.13069v1)
- [What Makes a GitHub Issue Ready for Copilot? (arXiv 2512.21426)](https://arxiv.org/html/2512.21426)
- [Constraint decay in backend code generation (arXiv 2605.06445)](https://arxiv.org/html/2605.06445)

**Expert practice:**

- [EARS: Easy Approach to Requirements Syntax (Mavin et al., RE 2009)](https://en.wikipedia.org/wiki/Easy_Approach_to_Requirements_Syntax)
- [INCOSE Guide to Writing Requirements v4, summary sheet](https://www.incose.org/docs/default-source/working-groups/requirements-wg/guidetowritingrequirements/incose_rwg_gtwr_v4_summary_sheet.pdf)
- [LSU space systems course notes: rationale and verification method for each requirement](https://laspace.lsu.edu/laaces/wp-content/uploads/2022/01/L22.02_Writing_Requirements.pdf)
- [Matt Wynne, Introducing Example Mapping](https://cucumber.io/blog/example-mapping-introduction)
- [Specification by Example (Gojko Adzic)](https://en.wikipedia.org/wiki/Specification_by_example)
- [Jeff Patton, User Story Mapping (walking skeleton and release slices)](https://www.oreilly.com/library/view/user-story-mapping/9781491904893/)
- [Malte Ubl, Design Docs at Google](https://www.industrialempathy.com/posts/design-docs-at-google/)
- [Scott Hurff, the UI stack (five states)](https://www.scotthurff.com/posts/why-your-user-interface-is-awkward-youre-ignoring-the-ui-stack/)
- [ISTQB test design techniques (equivalence partitions, boundaries, decision tables, state transitions)](https://www.uio.no/studier/emner/matnat/ifi/IN3240/v26/forelesninger/chapter-4-part-1.pdf)
- [Adam Shostack, The Four Question Framework for Threat Modeling](https://shostack.org/files/papers/The_Four_Question_Framework.pdf)
- [OWASP Threat Modeling Project](https://owasp.org/www-project-threat-modeling)

## 10. Decision log

| Date | Decision | By |
| --- | --- | --- |
| 2026-12-17 | Do the feature discussion now. Park the task discussion until the feature decisions are made. Keep QA and SEC details for their own discussions. | Joe |
| 2026-12-17 | FS-D01: no feature set level; optional Milestone column in the feature map. | Joe |
| 2026-12-17 | FS-D02a: each defect gets a record, from any source; one place for each project, easy for people to find. | Joe |
| 2026-12-17 | FS-D03, FS-D04 to FS-D08, FS-D11 to FS-D13: decided by Claude, owner delegated the technical choices. | Joe |
| 2026-12-17 | FS-D09: optional feature design document with fixed triggers. | Joe |
| 2026-12-17 | FS-D10: clarity check before approval. FS-D14: digest and open items at the top. FS-D15: Related section at the end, replaces Dependencies. | Joe |
| 2026-12-17 | FS-D02c: post-release bugs are GitHub issues; development defects go in `<feature ID>-DEFECTS.md` with the full history. Security defects go in a private advisory when the repository is public. | Joe |

## 11. Where each decision went (2026-12-17)

| Decision | Location |
| --- | --- |
| feature spec template (FS-D03 to FS-D08, FS-D14, FS-D15) | `framework/skills/docs-features/assets/FEATURE-template.md` |
| feature spec rules | `framework/skills/docs-features/references/feature-spec.md` |
| FS-D03 five forms | `framework/skills/asd-ste100/references/requirements.md` |
| FS-D09 design document | `docs-features/references/design.md`, `assets/DESIGN-template.md`, `docs-project` `SKILL.md` rule 3, `team-workflow/references/coordinator.md` step 2, `docs-tasks` source tag `JAMES-004-DESIGN`. `design.md` rule 7: who approves. Rule 8: only an Approved design is a source; `check_tasks.py` counts a choice from a Draft design as `new`. |
| FS-D10 clarity check | `docs-features/references/clarity.md`, `**Clarity check:**` line, coordinator step 1 |
| FS-D12 UX states | `docs-features/assets/UX-template.md`, `references/ux.md` rule 4 |
| FS-D01 milestone column | `docs-features/assets/PROJECT-template.md`, `references/project.md` feature map rule 6 |
| FS-D02 defects | `defects` `SKILL.md` "Records", `references/records.md`, and `assets/DEFECTS-template.md`. `team-workflow` review stage steps 3, 6, 7, and coordinator step 6. The `qa` and `security` agents, and the `AGENTS-template.md` defect lines. `setup/interview.md`, `install.py`, and `answers-template.json` (default `github` for bugs after release). `WORKING-WITH-AGENTS.md`, and the `definition-of-done` records table. Hook path group `records`: QA and security can both write security defect records. A security defect never goes in the DEFECTS file: `team-workflow` step 3, coordinator step 6, `qa` agent rule 4, `DEFECTS-template.md`, `AGENTS-template.md`, `WORKING-WITH-AGENTS.md`. |
| Checkers | `check_feature_docs.py`, `check_project_spec.py` (milestones), `check_tasks.py` (DESIGN source). Tests: `maintenance/tests/framework/test_check_feature_docs.py`, `test_install.py` |
| Sources | `maintenance/REFERENCES.md`, "Feature spec" |

**Moved later:** writing rule 5 (glossary terms): `docs-features/references/feature-spec.md` rule 13. FS-D07 (slices) was reversed on 2026-12-17 and removed.
