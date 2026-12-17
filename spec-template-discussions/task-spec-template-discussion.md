# Task spec template: discussion

Working notes for the task-level spec template. This folder is temporary. When the decisions are final, we move each result to its permanent location and then delete this file. The location is a skill, a template, a reference, or `REFERENCES.md`.

**Status:** Parked on 2026-12-17. The research and the open decisions stay here. We continue after `feature-spec-template-discussion.md`, because the feature documents feed the tasks.
**Started:** 2026-12-17
**Owner:** Joe Lippeatt

**Before we continue here:** check each TS decision against the final feature decisions. Known links:

- TS-D03 (Controls) uses the actors, permissions, and data sensitivity that FS-D05 and FS-D06 put in the feature spec.
- TS-D04 (task types) uses the answer to FS-D02 (where a bug fix and maintenance work live).
- The source tags in **Changes** can point to a feature design document if FS-D09 adds one. That lowers the number of `new` choices in tasks.
- TS-D12 (pattern IDs in tasks) can use the pattern IDs that the UX document already names.

## 1. Why this document exists

**Scope of this discussion:** we design the task template and the process around it, not the tasks of one product. The test for each decision: can a developer build from the task, a person or an agent of any tier? Then the code must meet the spec. It must pass the code review, the QA run, and the security review on the first pass.

A task is the lowest document in the tree:

```text
PROJECT.md  ->  feature spec, QA, SEC, UX  ->  TASKS map  ->  task file  ->  code and tests
```

**This is a review and an upgrade, not a new template.** The `docs-tasks` skill already has a strong task template, a ready check with a cold reader, and a design check with source tags. It also has a work log, model tiers, and the question and escalation rules from issue #55. The research below agrees with most of it. Section 4 lists what stays. Section 5 lists the gaps. Section 7 gives the decisions to make.

**Order note:** the plan in `project-spec-template-discussion.md` puts the feature discussion before this one. The owner chose to do the task level first. The feature discussion is still open. Some decisions here (TS-D03, TS-D12) touch the feature SEC and QA documents. We check them again in the feature discussion.

## 2. Research method

We read three types of sources:

1. **Agent tool makers:** Anthropic (Claude Code), GitHub (Spec Kit, Copilot coding agent), and AWS (Kiro). They say what they see in many agent runs.
2. **Measured studies (2024 to 2026):** studies that measured agent results. They compared the results with the quality of the task text, the rules, or the tests. These are the strongest evidence. Most are small, with one model or one benchmark. We use them for direction, not for exact numbers.
3. **Expert practice from before agents:** agile task practice, code review practice (Google), and application security practice (OWASP, SAFECode, SEI). The agile sources are INVEST, SMART, SPIDR splitting, Specification by Example, and Definition of Ready and Done.

Section 9 has each source. We write our own text. We do not copy.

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

## 6. Proposed template structure (draft 1)

**File:** no change. `docs/features/<ID>-<description>/tasks/<task ID>-<description>.md`.

**Mark:** Same, Changed, or New against the current `task-template.md`.

| # | Section or line | Mark | Contents | Decision |
| --- | --- | --- | --- | --- |
| 1 | Header lines | Changed | Status, Feature, **Type**, Covers (R, Q, S, and N IDs), Automates, Depends on, Estimate, Tier, **Patterns**, Ready check | TS-D03, TS-D04, TS-D12 |
| 2 | Goal | Same | What works after the task that did not work before. | |
| 3 | Requirements | Same | The copied requirement text, with each ID. | |
| 4 | Current state | Same | Real paths and what each does now. | |
| 5 | Changes | Same, one new rule | Each file, with names and types, and a source tag. A rule shown in an example is also written here (TS-D06). | TS-D06 |
| 6 | Data and examples | Changed | Exact input and output. For data work: the rows before and after. | T15 |
| 7 | Errors | Same | Each failure and its exact result. | |
| 8 | Controls | New | Access, input, output, data, and limits. Each control with its refusal test. | TS-D03 |
| 9 | Acceptance tests | Changed | **Run:** line with the exact command. Protected test files. Optional property tests. | TS-D01, TS-D05, TS-D13 |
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

**TS-D01** How do we protect the acceptance tests?

**Context:** G1, T10. Today the developer writes the tests from the task's Given, When, Then, and can later change them.
**Options:**
A) No change. The reviewer reads the test changes.
B) **Test commit first, then the tests are locked.** The developer's first commit has only the acceptance tests. A script checks that they fail on that commit. After that commit, the developer does not change those test files. A needed test change is a **Question** to the coordinator. A script finds each later change to a protected file, and each new skip, `xfail`, or "expected failure" marker.
C) A separate agent (the `qa` agent) writes the acceptance tests before the developer starts. The developer cannot change them.
**Recommendation:** B for each task. Add C only for `t4` tasks, where an independent author of the tests is worth one more agent run. Special-casing test inputs cannot be found by a script, so it stays a reviewer check. Check marks: protected file changed (**script**), skip markers (**script**), tests fail on the test commit (**script**), special-cased inputs (**reviewer**).
**Decision:** Open.

**TS-D02** Do we add a "Keep working" section?

**Context:** G2. A task can pass its own tests and break a caller. The 2026-12-13 rule already reviews the changed code and the code that calls it.
**Options:**
A) New section **Keep working**: the existing test files that must still pass with no change. Also the public names (functions, routes, tables) that must keep their signature.
B) No section. The full test suite in the definition of done catches it.
C) One line in **Not in this task**.
**Recommendation:** A. It turns "the code that calls it" into named test files, so the developer runs them before hand-back. It also gives T8 a home: each item is a "do not change" fact. "None." is valid for a new file with no callers. Check marks: each path exists (**script**), the files are unchanged in the diff (**script**).
**Decision:** Open.

**TS-D03** Do we add a "Controls" section for security and limits?

**Context:** G3, T12. Issue #55 D5 already says a task gives the limits and the controls. The feature SEC document has the misuse cases. The task has no place for the control that the code must enforce.
**Options:**
A) New section **Controls** with fixed field lines: **Access**, **Input**, **Output**, **Data**, **Limits**. Each line is a fact with a source tag, or "None." Each control except "None." has an acceptance test that shows the refusal. **Covers:** can list SEC case IDs (`S`) and project quality targets (`N`, PS-D07).
B) Put the controls in **Changes** and **Errors**.
C) Keep security at the feature level only (SEC document).
**Recommendation:** A. A separate section lets a script check it, and lets the security reviewer read one place. **Script rule:** the trigger words are a route, a form, a file upload, a database query, and a login or permission check. A secret and an outside call are trigger words too. When **Changes** names one, each Controls line must be filled, or say "None." with a reason. A task with a `[security]` requirement must list at least one `S` ID in **Covers**. Check marks: lines present and filled (**script**), and trigger words (**script**). A refusal test for each control (**script**, by the `S` ID in **Automates**). The control is correct and complete (**reviewer**, the `security` agent).
**Decision:** Open.

**TS-D04** Do we add task types?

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
**Decision:** Open.

**TS-D05** Does each task give its own test command?

**Context:** G5, T5. The task map has the project test command. A `t0` or `t1` agent must also find the filter for this task.
**Options:**
A) Add a **Run:** line under **Acceptance tests**: the exact command for this task's tests.
B) No change. The handoff's **Done when:** line gives it.
**Recommendation:** A. The handoff copies the line. One home: the task. Check marks: line present (**script**), the command names the test file or the test names (**script**).
**Decision:** Open.

**TS-D06** Must each rule shown in an example also be written in words?

**Context:** G6, T7.
**Options:**
A) Yes. Writing rule: an example in **Data and examples** can show a rule, such as an order, a format, a limit, or a default. Then **Changes**, **Errors**, or **Controls** also states the rule in a sentence.
B) No. Examples are enough.
**Recommendation:** A. It costs one sentence for each rule. Check mark: **reviewer** (the ready check reader lists each rule that only an example shows).
**Decision:** Open.

**TS-D07** Do we set a length signal for a task file?

**Context:** G7. Long issue text is merged less (T2). But the facts must stay (T3), and minimal is not always short (T4).
**Options:**
A) A hard limit on words.
B) A warning only. The checker counts the words outside code blocks and warns above a number. The author then checks two things: Is there text that the code already says (T4)? Is the task two results (T2)?
C) No signal.
**Recommendation:** B. Start the warning at 800 words, and tune it from the lessons in issue #51. Never cut a fact to pass the warning. Split the task instead. Check mark: **script** (warning, not failure).
**Decision:** Open. Owner to confirm the start value.

**TS-D08** How do we mark tasks that can run at the same time?

**Context:** G8. Spec Kit writes a `[P]` marker by hand.
**Options:**
A) A `[P]` column in the task map.
B) A script calculates it. Two tasks can run at the same time when neither depends on the other (**Depends on**). Their **Changes** and **Keep working** lists must also share no file.
C) Nothing. Run tasks one at a time.
**Recommendation:** B. A hand-written marker is a second home for facts that **Depends on** and **Changes** already hold (H9 from the project discussion). The coordinator runs the script before it starts parallel worktrees. Check mark: **script**.
**Decision:** Open.

**TS-D09** What is a Done task?

**Context:** G9, T16.
**Options:**
A) **A frozen record.** At Done, the coordinator adds a **Done record** line: date, commit, and the hand-back link. Nobody changes the task after that. The code, the tests, and the feature spec are the truth. A later change is a new task. Agents read a Done task only for names and for its work log.
B) A living document. Update the task when the code changes later.
**Recommendation:** A. A living task file is a second copy of the code that goes out of date. The work log and the questions stay as the history. Check marks: Done record present on Done tasks (**script**), no change to a Done task file in a later commit (**script**).
**Decision:** Open.

**TS-D10** Does the hand-back report each acceptance test and each requirement?

**Context:** G10, T5, T9. Addy Osmani: have the agent compare its work with each requirement. AdhereBench: a passing patch does not show that the work followed the rules, so we check by script.
**Options:**
A) Add a table to the hand-back: each acceptance test name and its result, and each **Covers** ID with the test that shows it. `check_handback.py` compares the table with the task file.
B) No change. The checks table is enough.
**Recommendation:** A. It is a mechanical check, with no model call. It finds a test that the agent did not write, and a requirement with no test. Check mark: **script**.
**Decision:** Open.

**TS-D11** Do we add a change-size target?

**Context:** G11. Google's guidance prefers small changes and lets a reviewer reject a change only for its size. Smaller changes are reviewed faster and are easier to roll back.
**Options:**
A) Add an estimate of changed lines to each task.
B) Keep the 60-minute plan target. `usage_report.py` records the real changed lines (code and tests apart) in `activity.csv`. The reviewer flags a change above 400 changed lines of code (tests not counted). Two flags on the same feature start a Specification lesson (issue #51): the plan made tasks too large.
C) No change.
**Recommendation:** B. A line estimate before the code is a guess. A measure after the code is a fact. Check marks: record (**script**), flag (**script**).
**Decision:** Open. Owner to confirm 400 lines.

**TS-D12** Do interface tasks name their pattern entries?

**Context:** G12. The pattern register (`docs/project/patterns.md`, PR #38) and the read-first hook exist. The task does not name the entries.
**Options:**
A) A **Patterns:** header line with the register IDs that the task uses, or "None.". The script checks that each ID exists and is not `Replaced`.
B) No change. The read-first hook is enough.
**Recommendation:** A. It moves the choice from the build to the plan, where a `t3` model writes it. The hook stays as the second control. Check mark: **script**.
**Decision:** Open. Check against the issue #56 UI spec work.

**TS-D13** Do we allow other kinds of acceptance tests?

**Context:** G13, T15. Anthropic's Academy course recommends a visual check (screenshot against the mock) for interface work. A Claude Code team member's write-up on verification describes property-based tests for invariants, such as a balance that is never negative.
**Options:**
A) Each acceptance test can have a **Kind:** `example` (default), `property`, `browser`, or `visual`. A `t3` or `t4` task can have an invariant, such as money, counts, permissions, or dates. Then the task gives at least one `property` test with the invariant in words.
B) Example tests only.
**Recommendation:** A. A property test finds edge cases that the task author did not think of. Visual checks use the existing `web-testing` skill. Check marks: kind value (**script**), invariant present for `t3` and `t4` tasks with money or counts (**reviewer**).
**Decision:** Open.

## 8. Notes for the skills (to move later)

**Writing rules (first ideas, for `docs-tasks/references/write.md`):**

1. Write only the facts that a careful reader cannot learn from the code. Write each decision that the code cannot settle (T3, T4).
2. A rule shown in an example is also a sentence (TS-D06).
3. Write limits and boundaries as "do not" facts (T8).
4. For data work, give the rows before and after, and the exact query result (T15).
5. Never mix a refactor and a behavior change in one task (TS-D04).
6. Each control has a test that shows the refusal (TS-D03).

**Review checks to add (first ideas):**

| Check | Mark |
| --- | --- |
| Header has **Type**, and the lines that the type needs | script |
| **Controls** filled when **Changes** has a trigger word | script |
| `[security]` task lists an `S` ID | script |
| **Run:** line names this task's tests | script |
| **Keep working** paths exist | script |
| **Patterns** IDs exist and are not `Replaced` | script |
| Word count above the warning value | script (warning) |
| Protected test files unchanged after the test commit, no new skip markers | script (at hand-back) |
| Hand-back table agrees with the task | script (at hand-back) |
| No change to a Done task file | script |
| A rule only shown by an example | reviewer (ready check reader) |
| Controls are correct and complete | reviewer (`security`) |
| Special-cased test inputs | reviewer |

**Common failures to test in evals (first ideas):**

1. The developer edits an acceptance test to make it pass (TS-D01).
2. The developer adds a skip marker to a failing test (TS-D01).
3. The task author writes "None." in **Controls** for a task that adds a route (TS-D03).
4. The task author puts a rule only in an example, and the `t1` developer misses it (TS-D06).
5. A `refactor` task changes behavior (TS-D04).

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

## 10. Decision log

| Date | Decision | By |
| --- | --- | --- |
| 2026-12-17 | Do the task discussion before the feature discussion. Treat it as a review and an upgrade of `docs-tasks`, not a new template. | Joe |
| 2026-12-17 | Park this discussion. Keep the research and the open decisions. Do the feature discussion first, then come back. | Joe |
