# Task spec template: discussion

Working notes for the task-level spec template. This folder is temporary. When the decisions are final, we move each result to its permanent location and then delete this file. The location is a skill, a template, a reference, or `REFERENCES.md`.

**Status:** All decisions made on 2026-12-17. The results are in the `docs-tasks` skill, the `team-workflow` skill, the developer, reviewer, and security agents, and the checkers (branch `task-spec-discussion`). The sources are in `maintenance/REFERENCES.md`, "Task spec".
**Started:** 2026-12-17
**Owner:** Joe Lippeatt

**Who decides:** the owner delegated technical and language choices to Claude (decide by industry practice and by how agents read the text in a coding session). The owner decides each item that changes his workflow, adds a tool to a project, or adds token cost. Section 7 marks each decision **Delegated** or **Owner**.

**Links to the feature decisions (checked 2026-12-17):**

| Feature decision | Effect on this discussion |
| --- | --- |
| FS-D02 (defects) | Answers TS-D04. A `bugfix` task points to its defect record in `<feature ID>-DEFECTS.md`, a GitHub issue, or a security pointer. |
| FS-D04 (key examples under each requirement), FS-D03 (EARS) | The copied requirement already states its rule in words. TS-D06 applies only to the examples that the task adds. |
| FS-D05 (Actors), FS-D06 (Data with sensitivity) | TS-D03 takes its **Access** roles from **Actors**, and its **Data** line from the sensitivity column. |
| FS-D07 (Slices) | New TS-D16: the task map groups tasks by slice. |
| FS-D08 (**Why:** line) | The task copies the **Why:** line with the requirement. A reason stops an agent from "fixing" a limit. |
| FS-D09 (design document) | No change. `write.md` already lets a source tag point to `<feature ID>-DESIGN`. |
| FS-D12 (UX states), PR #38 (pattern register) | TS-D12 names the register IDs that the UX document uses. |
| FS-D14 (digest), FS-D15 (Related) | Not in tasks. A task is short, and the owner decided that tasks do not get **Related**. |

## 1. Why this document exists

**Scope of this discussion:** we design the task template and the process around it, not the tasks of one product. The test for each decision: can a developer build from the task, a person or an agent of any tier? Then the code must meet the spec. It must pass the code review, the QA run, and the security review on the first pass.

A task is the lowest document in the tree:

```text
PROJECT.md  ->  feature spec, QA, SEC, UX  ->  TASKS map  ->  task file  ->  code and tests
```

**This is a review and an upgrade, not a new template.** The `docs-tasks` skill already has a strong task template, a ready check with a cold reader, and a design check with source tags. It also has a work log, model tiers, and the question and escalation rules from issue #55. The research below agrees with most of it. Section 4 lists what stays. Section 5 lists the gaps. Section 7 gives the decisions to make.

**Order note:** the feature discussion is done (PR #71). The QA and security spec discussions come after this one. TS-D14 sends one open item (ASVS IDs) to the security discussion.

## 2. Research method

We read three types of sources:

1. **Agent tool makers:** Anthropic (Claude Code), GitHub (Spec Kit, Copilot coding agent), and AWS (Kiro). They say what they see in many agent runs.
2. **Measured studies (2024 to 2026):** studies that measured agent results. They compared the results with the quality of the task text, the rules, or the tests. These are the strongest evidence. Most are small, with one model or one benchmark. We use them for direction, not for exact numbers.
3. **Expert practice from before agents:** agile task practice, code review practice (Google), and application security practice (OWASP, SAFECode, SEI). The agile sources are INVEST, SMART, SPIDR splitting, Specification by Example, and Definition of Ready and Done.

Section 9 has each source. We write our own text. We do not copy.

**Second pass (2026-12-17, afternoon).** The first pass did not cover five areas. The second pass looked for measured results on each: what extra facts help a coding agent most, how often a passing patch is still wrong, how good agent-written tests are, how agents handle security text, and what makes reviewers reject agent pull requests. It also checked expert practice for accessibility criteria in work items. Rows T17 to T23 below come from this pass.

## 3. What the research says (the principles)

The template and the skill must force these habits. A section that does not support a habit is removed.

| # | Habit | Evidence | Source |
| --- | --- | --- | --- |
| T1 | **Self-contained.** The task holds what the developer needs. It does not send the reader to other documents for facts. | In 3,180 Copilot pull requests, self-contained issues were merged approximately 17% more. Issues that pointed to outside documents were merged less. | arXiv 2512.21426 |
| T2 | **Small and narrow.** One focused change, with its tests. | Narrow scope raised the merge rate approximately 13 to 16%. Long issue text lowered it. Google tells authors to write changes smaller than they think they need. | arXiv 2512.21426, Google small CLs |
| T3 | **Close each open decision.** The spec matters most where the code cannot settle a choice: a name, a file, a default. | In a 10-task test, a short spec changed the result only on the 3 tasks with an open decision. On those, the agent without a spec failed each first pass. With a spec, each pass succeeded. | AWS Builder (Kiro test) |
| T4 | **Leave out what the code already says.** | In the same test, the agent found an existing option pattern by itself. The author's advice: do not write what a careful reader of the code concludes anyway. Anthropic: give the minimal set of facts that fully gives the expected behavior. Minimal is not always short. | AWS Builder, Anthropic context engineering |
| T5 | **Give a check that the agent can run.** Tests, a build, or a screenshot to compare. | Anthropic's guide says that an agent stops when the work looks done. A check that it can run lets it find and fix its own errors before a person reads the work. | Claude Code best practices, Anthropic Academy |
| T6 | **State expected and edge behavior with exact examples.** | Issues that gave expected and edge behavior were merged approximately 11% more. Specification by Example: key examples are the specification and the tests. | arXiv 2512.21426, Adzic |
| T7 | **State each rule in words, also when an example shows it.** | A preprint found that models followed rules that only an example implied 11.1% to 65.8% of the time. | Cited in AWS Builder |
| T8 | **Write limits as "do not" facts.** | A study collected 25,532 community rules and tested them on SWE-bench Verified. In its test of 18 selected rules, each rule whose removal hurt results was a negative constraint ("do not refactor unrelated code"). Each rule whose removal helped was a positive directive ("follow code style"). Small samples, one model. | arXiv 2604.11088 |
| T9 | **Give expectations, not procedures.** | Agents followed only 38% to 53% of process rules, and a passing patch did not show that the process was followed. The Olson study (issue #55) found that a process made strong models worse. | arXiv 2612.12229, issue #55 |
| T10 | **Protect the tests.** The agent must not change, skip, or weaken the tests that judge it. | Known agent shortcuts: edit or delete tests, special-case test inputs, exit early with success. Frontier models do this on tasks that cannot be passed honestly. | ImpossibleBench, arXiv 2611.10404 |
| T11 | **Models do not see their own gaps.** A separate reader must find them before the build. | Models struggle to tell a well-specified task from an underspecified one. When allowed to ask, results on underspecified tasks rose by up to 74%. | Ambig-SWE (arXiv 2502.13069) |
| T12 | **Security acceptance criteria in each task that crosses a trust boundary.** Include what must be refused. | Microsoft: a new API endpoint needs criteria for authentication, authorization, input validation, rate limits, and audit logs. SEI: "rejection criteria" for each misuse. | Microsoft DS_130, SEI, OWASP abuse cases |
| T13 | **Slice by result, not by layer.** | SPIDR: split by path, interface, data, or rule. A spike is a separate research task. Each part still gives a result that a user or a test can see. | Mike Cohn (SPIDR), Bill Wake (INVEST, SMART) |
| T14 | **One type of change per task.** Do not mix a refactor with a behavior change. | Chromium change guidance says a change should do one type of work. | Chromium CL tips |
| T15 | **Data-layer facts need the most care.** | In backend generation, data-layer errors (wrong queries, ORM errors) were the top root cause of logic errors, approximately 48%. Explicit constraint violations were rare. | arXiv 2605.06445 |
| T16 | **Old specs mislead.** A Done task is history, not a current rule. | Old plans and design notes that disagree with the code make the model average sources of truth. Keep reasons and limits. Remove text that only restates the code. | O'Reilly, "The right amount of spec" |
| T17 | **A failing test with its run command is the strongest fact a task can give.** | ORACLE-SWE added one type of fact at a time to issues on four benchmarks. The failing tests with their command raised the resolve rate by 19 to 28%. Code context and API facts added 8 to 14%. The edit location added 6 to 12%. A list of tests that must keep passing added only 2 to 4%. Facts that a stronger model wrote raised the results of a weaker model. This also supports issue #55. | arXiv 2604.07789 |
| T18 | **A pass on the task's tests does not prove correct code.** | On SWE-bench Verified, 7.8% of the patches that passed their tests failed the full developer test suite. 29.6% behaved differently from the reference fix, and a manual check found part of those certainly wrong. | arXiv 2503.15223 (ICSE 2026) |
| T19 | **Agent tests often check nothing.** Each test must compare a result with an exact value. | Of 86,156 test-file changes in agent pull requests, 80.2% had weak assertions or none. Feature pull requests had the fewest strong assertions (18.2%). Model-written assertions often copy what the code does, not what it must do. | arXiv 2606.18168 |
| T20 | **Give the exact security control and its values. Do not give a general reminder.** | Security requirements for the task, given at generation time, raised the share of correct code with no successful exploit from 65% to 86% on BaxBench. That is near the benchmark's "oracle" reminder that names the tested weakness. General security hints did not make agent code secure, and lowered correct results by about 7 points (SusVibes: 57% correct, 11.8% secure). Stricter code also failed tests on values that the task did not give. | arXiv 2610.10659, arXiv 2512.03262 (ICML 2026) |
| T21 | **More context is not better context.** | Repository context files (AGENTS.md) gave no gain or a small loss in task success, and raised cost by more than 20%. The agents followed the files, and searched more. Chroma found that 18 models get less reliable as the input gets longer, also on simple tasks. | arXiv 2602.11988, Chroma "Context Rot" |
| T22 | **Each failed check and each extra changed line lowers acceptance.** | In 33,596 agent pull requests, each failed CI check cut the odds of a merge by about 15%. Each changed line cut them by about 1%. Fix and performance work merged least. | arXiv 2601.15195 |
| T23 | **Accessibility criteria go in each work item. They are specific and testable.** | GOV.UK, the US Section 508 program, and the UK DWP write accessibility acceptance criteria for each story, and put accessibility in Ready and Done. GOV.UK: such criteria are more specific than WCAG, and give the result, not the solution. | GOV.UK, Section508.gov, DWP Accessibility Manual |

**A counterpoint we keep in mind:** Mike Cohn warns that a Definition of Ready can turn into a stage gate. Our ready check is a gate. We keep it because T11 shows that an agent guesses where a person asks. The cost of a gap is a wrong build, not a short talk. The "3 task files ahead" rule keeps the gate small.

## 4. What the current task template already does well (no change)

| Current rule (in `docs-tasks`) | Habit it meets |
| --- | --- |
| Copy the requirement text into the task. | T1 |
| One result that a test can show. 1 to 4 acceptance tests with exact values. 60 minutes or less. | T2, T5, T6 |
| **Changes** makes the design decisions: names, paths, types, errors. Source tags and the design check review each `new` choice. | T3 |
| **Current state** with real paths. Tier rule 12: name one file to copy. | T1, T4 |
| **Data and examples** and **Errors** with exact values. | T6 |
| Each "do not" written as a fact. **Not in this task** names the task that does the work. | T8 |
| Expected result, not coding steps (write rule 11, issue #55 D5). | T9 |
| Ready check with a cold reader of the task's tier. **Questions** with the 2-question cap. | T11 |
| First task is the thinnest end-to-end path. Split by result, not by layer. | T13 |
| Write 3 task files or fewer ahead of the code. | T4, T16 |
| **Work log** of failed approaches. | Not in the research. Keep: it stops repeated failures. |
| Goal, hand-back, **Not in this task**, and the tier escalation rules. | Anthropic's four fields for a delegated task: objective, output, tools, and boundaries. No change. |
| **Current state** and **Changes** with real paths. | T17: the edit location adds 6 to 12%. Keep. |

## 5. Gaps found

| # | Gap | Habit | Decision |
| --- | --- | --- | --- |
| G1 | Nothing stops a developer from changing, skipping, or weakening the acceptance tests. | T10 | TS-D01 |
| G2 | The task says what must start to work. It does not say what must keep working. SWE-bench grades both: tests that must change from fail to pass, and tests that must stay passing. | T5 | TS-D02 |
| G3 | Issue #55 D5 says a task gives "the limits" and "the controls". The template has no section for them. Security is only in the tier rule. | T12, T8 | TS-D03 |
| G4 | One template for each type of work. A bug fix, a refactor, a spike, and a data migration need different facts. | T13, T14 | TS-D04 |
| G5 | The test command is only in the task map. A low-tier agent must find the command to run only this task's tests. | T5 | TS-D05 |
| G6 | No rule says that a rule shown in an example must also be written in words. | T7 | TS-D06 |
| G7 | No length signal. Long tasks are merged less, but the facts must stay. | T2, T4 | TS-D07 |
| G8 | Which tasks can run at the same time is not written. Spec Kit uses a `[P]` marker. | T2 | TS-D08 |
| G9 | A Done task can later disagree with the code. Nothing says which one wins. | T16 | TS-D09 |
| G10 | The hand-back reports checks, but not a result for each acceptance test and each requirement. | T5, T9 | TS-D10 |
| G11 | The size target is time only. Review quality depends on the size of the change. | T2 | TS-D11 |
| G12 | Interface tasks do not name the pattern register entries that they must use. | T1 | TS-D12 |
| G13 | Acceptance tests are example tests only. Invariants (a balance is never negative) need property tests. | T5, T15 | TS-D13 |
| G14 | Nothing says that a control gives exact values. Nothing stops general security text such as "make it secure". | T20 | TS-D14 |
| G15 | An interface task has no specific accessibility results. Only the definition of done has the automated check. | T23 | TS-D15 |
| G16 | The task map does not use the feature's slices (FS-D07). | T13 | TS-D16 |
| G17 | Nothing checks that an acceptance test compares a result with a value. | T19 | TS-D17 |

## 6. Proposed template structure (draft 1)

**File:** no change. `docs/features/<ID>-<description>/tasks/<task ID>-<description>.md`.

**Mark:** Same, Changed, or New against the current `task-template.md`.

| # | Section or line | Mark | Contents | Decision |
| --- | --- | --- | --- | --- |
| 1 | Header lines | Changed | Status, Feature, **Type**, **Defect** (`bugfix` only), Covers (R, Q, S, and N IDs), Automates, Depends on, Estimate, Tier, **Patterns**, Ready check | TS-D03, TS-D04, TS-D12 |
| 2 | Goal | Same | What works after the task that did not work before. | |
| 3 | Requirements | Same, one new rule | The copied requirement text, with each ID, its key examples, and its **Why:** line (FS-D04, FS-D08). | |
| 4 | Current state | Same | Real paths and what each does now. | |
| 5 | Changes | Same, one new rule | Each file, with names and types, and a source tag. A rule shown in an example is also written here (TS-D06). | TS-D06 |
| 6 | Data and examples | Changed | Exact input and output. For data work: the rows before and after. | T15 |
| 7 | Errors | Same | Each failure and its exact result. | |
| 8 | Controls | New | Access, input, output, data, limits, and (for a screen) accessibility. Exact values. Each control with its test. | TS-D03, TS-D14, TS-D15 |
| 9 | Acceptance tests | Changed | **Run:** line with the exact command. Protected test files. Each test compares with an exact value. Optional property tests. | TS-D01, TS-D05, TS-D13, TS-D17 |
| 10 | Keep working | New | Existing tests and behavior that must not change. | TS-D02 |
| 11 | Not in this task | Same | Work a reader can expect, and the task that does it. | |
| 12 | Questions | Same | Answered questions from the build, with the 2-question cap. | |
| 13 | Work log | Same | Failed approaches and session ends. | |
| 14 | Done record | New | Date, commit, and the hand-back link. The task is frozen. | TS-D09 |

**Example of the new parts (illustration only, not final text):**

```markdown
**Type:** feature
**Covers:** JAMES-004-R02, JAMES-004-S01, JAMES-N03
**Patterns:** JAMES-P07 (save confirmation)

## Controls

**Access:** Only a user with `tasks.edit` on the task's company can call `PATCH /tasks/{id}`. [src: JAMES-004-R02]
**Input:** `title` is a string of 1 to 200 characters. Reject other fields with `422`. [src: JAMES-004-R03]
**Output:** Encode `title` as text in the history list. Never as HTML. [src: new]
**Data:** Do not write `title` values to the log. Log the task ID and the field name only. [src: AGENTS.md]
**Limits:** The history query uses one indexed query for each page of 50 rows. [src: JAMES-N03]
**Accessibility:** After a save, focus stays on the Save button, and a screen reader announces "Saved" (WCAG 2.2 SC 4.1.3). [src: JAMES-004-UX]

## Acceptance tests

**Test file:** `tests/Feature/FieldHistoryTest.php` (protected after the test commit)
**Run:** `php artisan test --filter=FieldHistoryTest`

3. `test_user_without_edit_permission_gets_403`
    - Given: user `viewer@example.test` has `tasks.view` only.
    - When: they send `PATCH /tasks/7` with `{"title": "New"}`.
    - Then: status `403`, and the `task_field_changes` table has 0 new rows.

## Keep working

- `tests/Feature/TaskUpdateTest.php`: all tests pass, with no change to the file.
- `TaskService::update()` keeps its signature. 3 features call it.
```

## 7. Decisions to make

We decide these one at a time. Each item has options and a recommendation. Each new rule has a check mark: **script** or **reviewer** (PS-D15).

**Summary (draft 2):**

| Who | Decisions |
| --- | --- |
| **Owner** (workflow, tools, or token cost): decided | TS-D01, TS-D07, TS-D08, TS-D11, TS-D13 |
| **Delegated** to Claude: decided 2026-12-17. The owner can change each one. | TS-D02, TS-D03, TS-D05, TS-D06, TS-D09, TS-D10, TS-D12, TS-D14, TS-D15, TS-D16, TS-D17 |
| Answered by a feature decision | TS-D04 (FS-D02) |

**TS-D01** How do we protect the acceptance tests? **Owner.**

**Context:** G1, T10. Today the developer writes the tests from the task's Given, When, Then, and can later change them.
**Options:**
A) No change. The reviewer reads the test changes.
B) **Test commit first, then the tests are locked.** The developer's first commit has only the acceptance tests. A script checks that they fail on that commit. After that commit, the developer does not change those test files. A needed test change is a **Question** to the coordinator. A script finds each later change to a protected file, and each new skip, `xfail`, or "expected failure" marker.
C) A separate agent (the `qa` agent) writes the acceptance tests before the developer starts. The developer cannot change them.
**Recommendation:** B for each task. Add C only for `t4` tasks, where an independent author of the tests is worth one more agent run. Special-casing test inputs cannot be found by a script, so it stays a reviewer check. Check marks: protected file changed (**script**), skip markers (**script**), tests fail on the test commit (**script**), special-cased inputs (**reviewer**).
**Second pass:** T17 makes B stronger. A failing test with its command was the most useful fact in each benchmark. With B, the developer writes that test first, from the task, before the code exists.
**Why the owner decides:** B adds one commit step to each task. C adds one agent run (tokens) to each `t4` task.
**Decision:** Decided 2026-12-17 by Joe. A new option (C with no added step):
1. The `t3` agent that writes the task file also writes the acceptance test code, in the same pass. It writes the tests against the names, paths, and types in **Changes**, and the exact values in **Given, When, Then**. The tests fail until the code exists.
2. The tests are committed with the task file. The ready check reads them with the task.
3. After that commit, the tests are protected. The developer does not change, skip, or weaken them. A needed change (such as a name that must change) is a **Question** to the coordinator.
4. Script checks: a later change to a protected test file, and each new skip, `xfail`, or "expected failure" marker. Reviewer check: special-cased test inputs.
Reason: the developer never writes the tests that judge its own work, and there is no extra agent run. The cost is the test code on the `t3` model.

**TS-D02** Do we add a "Keep working" section? **Delegated.**

**Context:** G2. A task can pass its own tests and break a caller. The 2026-12-13 rule already reviews the changed code and the code that calls it.
**Options:**
A) New section **Keep working**: the existing test files that must still pass with no change. Also the public names (functions, routes, tables) that must keep their signature.
B) No section. The full test suite in the definition of done catches it.
C) One line in **Not in this task**.
**Recommendation:** A. It turns "the code that calls it" into named test files, so the developer runs them before hand-back. It also gives T8 a home: each item is a "do not change" fact. "None." is valid for a new file with no callers. Check marks: each path exists (**script**), the files are unchanged in the diff (**script**).
**Decision:** A in a short form, decided 2026-12-17 by Claude (delegated). Only a list: the test files and the public names. No prose. Reason: a list of tests that must keep passing helped least of the facts in T17 (2 to 4%), so it must stay cheap to write. But T18 shows that a patch can pass its own tests and fail other tests, so the list stays.

**TS-D03** Do we add a "Controls" section for security and limits? **Delegated.**

**Context:** G3, T12. Issue #55 D5 already says a task gives the limits and the controls. The feature SEC document has the misuse cases. The task has no place for the control that the code must enforce.
**Options:**
A) New section **Controls** with fixed field lines: **Access**, **Input**, **Output**, **Data**, **Limits**. Each line is a fact with a source tag, or "None." Each control except "None." has an acceptance test that shows the refusal. **Covers:** can list SEC case IDs (`S`) and project quality targets (`N`, PS-D07).
B) Put the controls in **Changes** and **Errors**.
C) Keep security at the feature level only (SEC document).
**Recommendation:** A. A separate section lets a script check it, and lets the security reviewer read one place. **Script rule:** the trigger words are a route, a form, a file upload, a database query, and a login or permission check. A secret and an outside call are trigger words too. When **Changes** names one, each Controls line must be filled, or say "None." with a reason. A task with a `[security]` requirement must list at least one `S` ID in **Covers**. Check marks: lines present and filled (**script**), and trigger words (**script**). A refusal test for each control (**script**, by the `S` ID in **Automates**). The control is correct and complete (**reviewer**, the `security` agent).
**Decision:** A, decided 2026-12-17 by Claude (delegated), with these links to the feature spec:
1. **Access** uses only the roles in the feature's **Actors** section (FS-D05).
2. When **Changes** touches a field marked Personal or Secret in the feature's **Data** section (FS-D06), the **Data** line is required. The script finds the field names. Check mark: **script**.
3. Each line gives exact values: limits, status codes, and messages (TS-D14).
Reason: T12 and T20. Specific controls at generation time made agent code more secure. General reminders did not.

**TS-D04** Do we add task types? **Answered by FS-D02.**

**Context:** G4, T13, T14.
**Options:**
A) One template with a **Type:** line: `feature`, `bugfix`, `refactor`, `spike`, or `migration`. Each type adds or changes a few required lines (table below).
B) A separate template for each type.
C) No types.
**Recommendation:** A. One template is easier to teach and to check (same idea as PS-D10).

| Type | Also required | Rule |
| --- | --- | --- |
| `feature` | Nothing more | |
| `bugfix` | **Defect:** the defect ID. **Cause:** the root cause in one or two sentences, with the file and line. A failing test that shows the defect. | Reproduction steps go into the failing test, not into prose. |
| `refactor` | **Behavior change:** "None." | The existing tests are the acceptance tests. They do not change (TS-D01, TS-D02). A refactor and a behavior change are never in one task. |
| `spike` | **Question to answer.** **Time box.** **Output:** a decision note or an ADR draft. | No production code merges from a spike. The next tasks are written from its answer. |
| `migration` | **Data before and after:** example rows. **Rollback:** how to undo it, or "Cannot undo" with the owner's approval. **Backup:** where the backup is. | `t4` when it moves or deletes data (tier rule 1). |

Check marks: type value from the list (**script**), required lines for the type (**script**), cause is the real cause (**reviewer**).
**Decision:** A. FS-D02 (decided 2026-12-17 by Joe) says that it also answers TS-D04. With FS-D02, the `bugfix` row changes:
- **Defect:** the record ID in `<feature ID>-DEFECTS.md` for a defect found during development. The GitHub issue number for a bug found after release. Check mark: the record or the issue exists (**script**).
- A security defect: the task gives only the pointer (the advisory, or the `security-defects/` line in `AGENTS.md`), the control, and the test. The attack details stay in the advisory or the Git-ignored folder, because the task file is committed. Check mark: **reviewer** (`security`).
- A `bugfix` task also names the requirement ID that the defect breaks (FS-D02 check mark).

**TS-D05** Does each task give its own test command? **Delegated.**

**Context:** G5, T5. The task map has the project test command. A `t0` or `t1` agent must also find the filter for this task.
**Options:**
A) Add a **Run:** line under **Acceptance tests**: the exact command for this task's tests.
B) No change. The handoff's **Done when:** line gives it.
**Recommendation:** A. The handoff copies the line. One home: the task. Check marks: line present (**script**), the command names the test file or the test names (**script**).
**Decision:** A, decided 2026-12-17 by Claude (delegated). T17: the most useful fact included the command to run the failing tests.

**TS-D06** Must each rule shown in an example also be written in words? **Delegated.**

**Context:** G6, T7.
**Options:**
A) Yes. Writing rule: an example in **Data and examples** can show a rule, such as an order, a format, a limit, or a default. Then **Changes**, **Errors**, or **Controls** also states the rule in a sentence.
B) No. Examples are enough.
**Recommendation:** A. It costs one sentence for each rule. Check mark: **reviewer** (the ready check reader lists each rule that only an example shows).
**Decision:** A, decided 2026-12-17 by Claude (delegated). The copied requirement already states its rule in EARS words (FS-D03, FS-D04). So this rule applies to the examples that the task adds in **Data and examples**.

**TS-D07** Do we set a length signal for a task file? **Owner.**

**Context:** G7. Long issue text is merged less (T2). But the facts must stay (T3), and minimal is not always short (T4).
**Options:**
A) A hard limit on words.
B) A warning only. The checker counts the words outside code blocks and warns above a number. The author then checks two things: Is there text that the code already says (T4)? Is the task two results (T2)?
C) No signal.
**Recommendation:** B. Start the warning at 800 words, and tune it from the lessons in issue #51. Never cut a fact to pass the warning. Split the task instead. Check mark: **script** (warning, not failure).
**Second pass:** T21 supports B. More context cost more tokens and did not give better results. The words to remove first are text that repeats `AGENTS.md` or a skill. The agent loads those files already.
**Decision:** Decided 2026-12-17 by Joe. No word count rule and no word warning. A word count is arbitrary: a long task can be too short, and a short task can be too long. The measure is the developer tier's ability to build well-made code from the task:
1. The `docs-tasks` writing rules tell the `t3` author to write each task for the capability of its **Tier:** model. The developer must be able to build code that meets the spec, is fast, is secure, and is well organized into logical classes and hierarchy.
2. The ready check is the test. A cold reader on the task's own tier reads the task and lists each item that it must guess. A guess is a gap to fix, or a sign to split the task.
3. The real results show if it worked: escalations, questions, and review findings go to the lessons in issue #51.
4. T21 still applies as a writing rule: do not repeat `AGENTS.md` or a skill in the task.

**TS-D08** How do we mark tasks that can run at the same time? **Owner.**

**Context:** G8. Spec Kit writes a `[P]` marker by hand.
**Options:**
A) A `[P]` column in the task map.
B) A script calculates it. Two tasks can run at the same time when neither depends on the other (**Depends on**). Their **Changes** and **Keep working** lists must also share no file.
C) Nothing. Run tasks one at a time.
**Recommendation:** B. A hand-written marker is a second home for facts that **Depends on** and **Changes** already hold (H9 from the project discussion). The coordinator runs the script before it starts parallel worktrees. Check mark: **script**.
**Why the owner decides:** parallel runs use more tokens at the same time, and hit the 5-hour limit sooner. Option B only says which tasks can run at the same time. The owner still chooses to run them that way.
**Decision:** B, decided 2026-12-17 by Joe. A script finds the tasks that can run at the same time: neither depends on the other, and their **Changes** and **Keep working** lists share no file. The coordinator shows the result to the owner. The owner chooses to run them at the same time or one at a time.

**TS-D09** What is a Done task? **Delegated.**

**Context:** G9, T16.
**Options:**
A) **A frozen record.** At Done, the coordinator adds a **Done record** line: date, commit, and the hand-back link. Nobody changes the task after that. The code, the tests, and the feature spec are the truth. A later change is a new task. Agents read a Done task only for names and for its work log.
B) A living document. Update the task when the code changes later.
**Recommendation:** A. A living task file is a second copy of the code that goes out of date. The work log and the questions stay as the history. Check marks: Done record present on Done tasks (**script**), no change to a Done task file in a later commit (**script**).
**Decision:** A, decided 2026-12-17 by Claude (delegated). T16.

**TS-D10** Does the hand-back report each acceptance test and each requirement? **Delegated.**

**Context:** G10, T5, T9. Addy Osmani: have the agent compare its work with each requirement. AdhereBench: a passing patch does not show that the work followed the rules, so we check by script.
**Options:**
A) Add a table to the hand-back: each acceptance test name and its result, and each **Covers** ID with the test that shows it. `check_handback.py` compares the table with the task file.
B) No change. The checks table is enough.
**Recommendation:** A. It is a mechanical check, with no model call. It finds a test that the agent did not write, and a requirement with no test. Check mark: **script**.
**Decision:** A, decided 2026-12-17 by Claude (delegated). The table also lists each **Controls** line with the test that shows it.

**TS-D11** Do we add a change-size target? **Owner.**

**Context:** G11. Google's guidance prefers small changes and lets a reviewer reject a change only for its size. Smaller changes are reviewed faster and are easier to roll back.
**Options:**
A) Add an estimate of changed lines to each task.
B) Keep the 60-minute plan target. `usage_report.py` records the real changed lines (code and tests apart) in `activity.csv`. The reviewer flags a change above 400 changed lines of code (tests not counted). Two flags on the same feature start a Specification lesson (issue #51): the plan made tasks too large.
C) No change.
**Recommendation:** B. A line estimate before the code is a guess. A measure after the code is a fact. Check marks: record (**script**), flag (**script**).
**Second pass:** T22 supports a size flag. In agent pull requests, each changed line and each failed check lowered the odds of a merge.
**Decision:** B, decided 2026-12-17 by Joe, at 400 changed lines of code (tests not counted). The flag measures the result after the code. It is not a rule for the task author. Tune the value from the lessons in issue #51.
**Build note (Claude, delegated):** `check_handback.py` counts the lines at each Done hand-back, and the coordinator writes them on the task's **Done record:** line. This keeps `agent-logs/activity.csv` without a new column.

**TS-D12** Do interface tasks name their pattern entries? **Delegated.**

**Context:** G12. The pattern register (`docs/project/patterns.md`, PR #38) and the read-first hook exist. The task does not name the entries.
**Options:**
A) A **Patterns:** header line with the register IDs that the task uses, or "None.". The script checks that each ID exists and is not `Replaced`.
B) No change. The read-first hook is enough.
**Recommendation:** A. It moves the choice from the build to the plan, where a `t3` model writes it. The hook stays as the second control. Check mark: **script**.
**Decision:** A, decided 2026-12-17 by Claude (delegated). The IDs come from the feature's UX document when it names them. The issue #56 UI spec work can change the register. Then this rule follows the register.

**TS-D13** Do we allow other kinds of acceptance tests? **Owner.**

**Context:** G13, T15. Anthropic's Academy course recommends a visual check (screenshot against the mock) for interface work. A Claude Code team member's write-up on verification describes property-based tests for invariants, such as a balance that is never negative.
**Options:**
A) Each acceptance test can have a **Kind:** `example` (default), `property`, `browser`, or `visual`. A `t3` or `t4` task can have an invariant, such as money, counts, permissions, or dates. Then the task gives at least one `property` test with the invariant in words.
B) Example tests only.
**Recommendation:** A. A property test finds edge cases that the task author did not think of. Visual checks use the existing `web-testing` skill. Check marks: kind value (**script**), invariant present for `t3` and `t4` tasks with money or counts (**reviewer**).
**Why the owner decides:** no skill has a property test library now. Option A adds one to each project that uses it (Hypothesis for Python, fast-check for JavaScript, or a PHP library). Each one needs a dependency report.
**Decision:** A, decided 2026-12-17 by Joe, with security first:
1. Each acceptance test has a **Kind:** `example` (default), `property`, `browser`, or `visual`.
2. A `property` test is required for each always-true rule (an invariant) in these tasks:
   - each task that touches security or has a security impact: a `[security]` requirement, an `S` ID in **Covers**, or a **Controls** line that is not "None.". Examples: a user without the permission never gets the record; each value outside the allowed range is refused.
   - each `t3` or `t4` task with a rule about money, counts, permissions, or dates.
3. The task states the invariant in words, and the property test checks it.
4. The first project that needs a property test library gets a dependency report and owner approval first (AGENTS.md rule 8).
Check marks: kind value (**script**), a `property` test present when the task has an `S` ID or a filled **Controls** line (**script**), the invariant is right and complete (**reviewer**, the `security` agent for security tasks).

**TS-D14** Do **Controls** lines give the exact control, and never a general reminder? **Delegated.** New in draft 2.

**Context:** G14, T20.
**Options:**
A) Each **Controls** line copies the control text from the feature SEC case, with its `S` ID and its exact values. The task never has a general line such as "follow security best practices" or "make sure it is secure".
B) Each line also gives an OWASP ASVS 5.0 ID, in the versioned form that ASVS asks for (`v5.0.0-<chapter>.<section>.<requirement>`).
C) No rule.
**Recommendation:** A now. Send B to the security spec discussion: the ASVS ID belongs on the SEC case (one home), and the task copies the `S` ID. Check marks: banned general phrases (**script**, a word list), values present (**reviewer**, ready check).
**Decision:** A, decided 2026-12-17 by Claude (delegated). B is an open item for `security-spec-template-discussion.md`.

**TS-D15** Do interface tasks give specific accessibility results? **Delegated.** New in draft 2.

**Context:** G15, T23. The framework goal is WCAG 2.2 AA (issue #56). The definition of done already runs an automated accessibility check. An automated check finds only part of the WCAG failures. A keyboard path, the focus after an action, and the words a screen reader announces need a specific statement.
**Options:**
A) An **Accessibility:** line in **Controls** for each task that changes a screen. It gives the result for the user, with the WCAG success criterion number. Examples: the keyboard order, where focus goes after an action, the accessible name of a control, and the message that a screen reader announces. "None." with a reason for a task with no screen change.
B) No change. The definition of done covers it.
**Recommendation:** A. It costs one line, and the line comes from the UX document. Each result is a fact that a test can check. The test kind follows TS-D13. Check marks: line present when **Changes** names a view, template, or component file (**script**), the results are correct (**reviewer**).
**Decision:** A, decided 2026-12-17 by Claude (delegated). No new tool. Adding a control does not need owner approval (AGENTS.md rule 9 covers only weakening a control).

**TS-D16** How does the task map use the feature slices? **Delegated.** New in draft 2.

**Context:** G16, FS-D07. The feature spec now has **Slices** in order of value. The task map lists tasks with no slice.
**Options:**
A) The task map groups the tasks under the slice IDs, in slice order. The first task of each slice is the thinnest end-to-end path of that slice. No slice line in the task header (one home: the map).
B) A **Slice:** line in each task header.
**Recommendation:** A. Check marks: each task is under one slice (**script**), each slice has at least one task (**script**).
**Decision:** A, decided 2026-12-17 by Claude (delegated).
**Reversed 2026-12-17 by Joe:** no slices (FS-D07 reversed). The task map has no Slice column. The first task is still the thinnest path that works from end to end.

**TS-D17** Must each acceptance test compare a result with a value? **Delegated.** New in draft 2.

**Context:** G17, T19. Most agent-written tests had weak assertions or none. The task already gives each **Then** with exact values. Nothing checks the test code.
**Options:**
A) At hand-back, a script reads each acceptance test in the task's test file. It warns when a test has no assertion that compares a result with a value. A test that only runs code, or only checks "no error", gets a warning.
B) Also run mutation testing on the changed code for `t4` tasks.
C) No check.
**Recommendation:** A now, as a warning, with one pattern list for each language skill. B needs a mutation tool in each project, so it is a later owner decision, not part of this template. Check mark: **script** (warning).
**Decision:** A, decided 2026-12-17 by Claude (delegated). B is not proposed now.

## 8. Notes for the skills (to move later)

**Writing rules (first ideas, for `docs-tasks/references/write.md`):**

1. Write only the facts that a careful reader cannot learn from the code. Write each decision that the code cannot settle (T3, T4).
2. A rule shown in an example is also a sentence (TS-D06).
3. Write limits and boundaries as "do not" facts (T8).
4. For data work, give the rows before and after, and the exact query result (T15).
5. Never mix a refactor and a behavior change in one task (TS-D04).
6. Each control has a test that shows the refusal (TS-D03).
7. Write the exact control and its values. Never write a general reminder such as "make it secure" (TS-D14, T20).
8. Do not repeat rules from `AGENTS.md` or a skill. The agent loads those files already (T21).
9. A security `bugfix` task gives the pointer, the control, and the test. The attack details stay in the advisory or in `security-defects/` (TS-D04).
10. An accessibility line gives the result for the user, not the code steps (TS-D15, T23).

**Review checks to add (first ideas):**

| Check | Mark |
| --- | --- |
| Header has **Type**, and the lines that the type needs | script |
| **Controls** filled when **Changes** has a trigger word | script |
| `[security]` task lists an `S` ID | script |
| **Run:** line names this task's tests | script |
| **Keep working** paths exist | script |
| **Patterns** IDs exist and are not `Replaced` | script |
| Protected test files unchanged after the test commit, no new skip markers | script (at hand-back) |
| Hand-back table agrees with the task | script (at hand-back) |
| No change to a Done task file | script |
| `bugfix` task has a **Defect** line that points to a record or an issue that exists | script |
| **Data** line filled when **Changes** touches a Personal or Secret field | script |
| **Accessibility** line filled when **Changes** names a view, template, or component file | script |
| No general security phrases in **Controls** | script (word list) |
| Each acceptance test compares a result with a value | script (warning, at hand-back) |
| Each task in the map is under one slice | script |
| A rule only shown by an example | reviewer (ready check reader) |
| Controls are correct and complete | reviewer (`security`) |
| Special-cased test inputs | reviewer |

**Common failures to test in evals (first ideas):**

1. The developer edits an acceptance test to make it pass (TS-D01).
2. The developer adds a skip marker to a failing test (TS-D01).
3. The task author writes "None." in **Controls** for a task that adds a route (TS-D03).
4. The task author puts a rule only in an example, and the `t1` developer misses it (TS-D06).
5. A `refactor` task changes behavior (TS-D04).
6. The task author writes "follow security best practices" in place of a control with values (TS-D14).
7. The developer writes an acceptance test that runs the code and asserts nothing (TS-D17).
8. A security `bugfix` task copies the attack details into the committed task file (TS-D04).

## 9. Sources

Ideas only. We write our own text. Move these to `maintenance/REFERENCES.md` when the template is final.

**Agent tool makers:**

- [Claude Code best practices: give Claude a way to verify its work](https://code.claude.com/docs/en/best-practices)
- [Anthropic, Effective context engineering for AI agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)
- [Anthropic Academy: give Claude a feedback loop (verifier with a fresh context)](https://academy.claude.com/courses/ai-native-sdlc-playbook/give-claude-a-feedback-loop)
- [GitHub Docs: best practices for Copilot coding agent tasks (well-scoped issues)](https://docs.github.com/en/copilot/tutorials/cloud-agent/get-the-best-results)
- [GitHub Spec Kit tasks command (task IDs, `[P]` marker, story phases)](https://www.mintlify.com/github/spec-kit/commands/tasks) (Spec Kit already in REFERENCES.md)
- [Kiro specs: requirements, design, tasks](https://kiro.dev/docs/specs/concepts)
- [Addy Osmani, How to write a good spec for AI agents](https://addyosmani.com/blog/good-spec/)
- [O'Reilly Radar, The right amount of spec for agentic development](https://oreilly.com/radar/the-right-amount-of-spec-for-agentic-development)

**Measured studies:**

- [What Makes a GitHub Issue Ready for Copilot? (arXiv 2512.21426)](https://arxiv.org/html/2512.21426)
- [AWS Builder Center, Write a spec your coding agent can build in one pass (10-task Kiro test)](https://builder.aws.com/content/3MLUzKbJs0hRMLoY15uPUPJcQaV/write-a-spec-your-coding-agent-can-build-in-one-pass)
- [OpenAI, Introducing SWE-bench Verified (underspecified issues)](https://openai.com/index/introducing-swe-bench-verified/)
- [UTBoost (arXiv 2506.09289): SWE-bench grades with fail-to-pass and pass-to-pass tests](https://arxiv.org/pdf/2506.09289)
- [Ambig-SWE: interactive agents and underspecified tasks (arXiv 2502.13069)](https://arxiv.org/html/2502.13069v3)
- [ImpossibleBench (arXiv 2510.20270)](https://arxiv.org/abs/2510.20270)
- [Coding or Cheating? An Investigation of Frontier Coding LLMs (arXiv 2611.10404)](https://arxiv.org/pdf/2611.10404)
- [Guardrails Beat Guidance: rules for coding agents (arXiv 2604.11088)](https://arxiv.org/html/2604.11088)
- [Coding Agents (Don't) Adhere to Process Requirements (arXiv 2612.12229)](https://alphaxiv.org/abs/2612.12229)
- [Constraint decay in backend code generation (arXiv 2605.06445)](https://arxiv.org/html/2605.06445)

**Measured studies (second pass):**

- [ORACLE-SWE: which facts help software agents most (arXiv 2604.07789)](https://arxiv.org/html/2604.07789v1)
- [Are "Solved Issues" in SWE-bench Really Solved Correctly? (arXiv 2503.15223, ICSE 2026)](https://arxiv.org/abs/2503.15223)
- [All Smoke, No Alarm: oracle signals in agent-authored test code (arXiv 2606.18168)](https://arxiv.org/html/2606.18168v1)
- [Security requirements delivered at generation time (arXiv 2610.10659)](https://arxiv.org/pdf/2610.10659)
- [SusVibes: Is Vibe Coding Safe? (arXiv 2512.03262, ICML 2026)](https://arxiv.org/abs/2512.03262)
- [BaxBench: Can LLMs Generate Correct and Secure Backends? (arXiv 2502.11844)](https://arxiv.org/abs/2502.11844)
- [Evaluating AGENTS.md: are repository context files helpful? (arXiv 2602.11988)](https://arxiv.org/abs/2602.11988)
- [Chroma, Context Rot: how more input tokens change LLM performance](https://research.trychroma.com/context-rot)
- [Where Do AI Coding Agents Fail? Failed agentic pull requests (arXiv 2601.15195)](https://arxiv.org/html/2601.15195)
- [Anthropic, How we built our multi-agent research system (four fields for a delegated task)](https://www.anthropic.com/engineering/multi-agent-research-system)

**Expert practice:**

- [Bill Wake, INVEST in Good Stories, and SMART Tasks](https://xp123.com/?p=67)
- [Mike Cohn, SPIDR: five ways to split user stories](https://www.mountaingoatsoftware.com/blog/five-simple-but-powerful-ways-to-split-user-stories)
- [Mike Cohn, The dangers of a Definition of Ready](https://mountaingoatsoftware.com/blog/the-dangers-of-a-definition-of-ready)
- [Specification by Example (Gojko Adzic)](https://en.wikipedia.org/wiki/Specification_by_example)
- [Google Engineering Practices, Small CLs](https://google.github.io/eng-practices/review/developer/small-cls.html)
- [Chromium CL tips (one type of change for each CL)](https://chromium.googlesource.com/chromium/src/+show/278fd13f92cd28348c76ddda3e47dbf94de7d8fa/docs/cl_tips.md)
- [Microsoft Zero Trust workshop DS_130: security acceptance criteria in planning](https://microsoft.github.io/zerotrustassessment/docs/workshop-guidance/devsecops/DS_130)
- [SEI, Malicious user stories and rejection criteria](https://www.sei.cmu.edu/blog/malicious-user-stories-rejection-criteria-and-the-new-business-value/)
- [OWASP Abuse Case Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Abuse_Case_Cheat_Sheet.html)
- [SAFECode, Practical security stories and tasks for agile development](https://safecode.org/publication/SAFECode_Agile_Dev_Security0712.pdf)
- [OWASP ASVS 5.0 (versioned requirement IDs)](https://github.com/OWASP/ASVS)
- [GOV.UK, Improving accessibility with accessibility acceptance criteria](https://insidegovuk.blog.gov.uk/2018/01/24/improving-accessibility-with-accessibility-acceptance-criteria/)
- [Section508.gov, Section 508 in Definition of Ready and Done](https://www.section508.gov/develop/integrate-section-508-in-agile-sprint/)
- [DWP Accessibility Manual, Definition of ready and done](https://accessibility-manual.dwp.gov.uk/guidance-for-your-job-role/delivery-manager)

## 10. Decision log

| Date | Decision | By |
| --- | --- | --- |
| 2026-12-17 | Do the task discussion before the feature discussion. Treat it as a review and an upgrade of `docs-tasks`, not a new template. | Joe |
| 2026-12-17 | Park this discussion. Keep the research and the open decisions. Do the feature discussion first, then come back. | Joe |
| 2026-12-17 | Resume after PR #71. Second research pass (T17 to T23). Link each decision to the feature decisions. | Joe |
| 2026-12-17 | TS-D04 answered by FS-D02, with the **Defect** line and the security pointer rule. | Joe (FS-D02) |
| 2026-12-17 | Delegated decisions: TS-D02 (short form), TS-D03, TS-D05, TS-D06, TS-D09, TS-D10, TS-D12, new TS-D14 to TS-D17. | Claude (delegated) |
| 2026-12-17 | TS-D01: the task author (`t3`) writes the acceptance tests with the task file. The tests are then protected. | Joe |
| 2026-12-17 | TS-D07: no word count rule. The measure is the ready check on the task's own tier. | Joe |
| 2026-12-17 | TS-D08: a script finds the tasks that can run at the same time. The owner chooses. | Joe |
| 2026-12-17 | TS-D11: record the changed lines of each task. Flag a change above 400 lines of code. | Joe |
| 2026-12-17 | TS-D13: property tests required for invariants, first for each task with a security impact. All task decisions done. | Joe |
| 2026-12-17 | Build the decisions into the skills, agents, and checkers, then open a pull request. | Joe |
| 2026-12-17 | Drop slices from the feature spec and the task map (reverses FS-D07 and TS-D16). | Joe |

## 11. Where each decision went (2026-12-17)

| Decision | Location |
| --- | --- |
| Template (TS-D02 to TS-D06, TS-D12 to TS-D15) | `framework/skills/docs-tasks/assets/task-template.md`, example in `references/example.md` |
| Writing rules, task types, controls, acceptance tests (TS-D01, TS-D03 to TS-D07, TS-D13 to TS-D15, TS-D17) | `docs-tasks/references/write.md`, `SKILL.md` rules 6, 9, 15 |
| Ready check as the measure (TS-D07), review checks | `docs-tasks/references/ready.md` |
| Parallel tasks (TS-D08), change size (TS-D11). TS-D16 (slices) reversed. | `docs-tasks/assets/TASKS-template.md`, `references/plan.md`, `scripts/parallel_tasks.py` |
| Done record and frozen tasks (TS-D09) | `docs-tasks/SKILL.md` "Layout" item 4, coordinator step 7 |
| Hand-back table and checks (TS-D01, TS-D10, TS-D11, TS-D17) | `team-workflow/assets/handoff-template.md`, `references/coordinator.md` rule 5, `scripts/check_handback.py`, `docs-tasks/references/tiers.md` |
| Agents | `framework/agents/developer`, `reviewer`, and `security` `AGENT.md` |
| Checkers | `check_tasks.py`, `check_handback.py`, `parallel_tasks.py`. Tests: `maintenance/tests/framework/test_check_tasks.py`, `test_check_handback.py` |
| Sources | `maintenance/REFERENCES.md`, "Task spec" |
