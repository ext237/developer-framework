# Write one task

**Goal:** a developer or an agent who knows the language, but not this feature, starts to code after they read the task.

Write each task for the model of its **Tier:**. That model must build code from the task that meets the spec, is fast, is secure, and is well organized into logical classes and modules. There is no word limit. A task has each fact that the tier needs, and no text that the code or `AGENTS.md` already gives. The ready check on the task's own tier is the test. See [ready.md](ready.md).

Copy [../assets/task-template.md](../assets/task-template.md) to `tasks/<task ID>-<description>.md`.

## Sections

| Section | Contents | Not enough |
| --- | --- | --- |
| Header | Status, feature link, **Type**, covers (R, Q, S, and N IDs), automates, depends on, estimate, tier, **Patterns** | |
| **Goal** | What works after the task that did not work before. One or two sentences. | "Record field changes." |
| **Requirements** | The requirement text, copied from the feature spec, with each ID, its key examples, and its **Why:** line | "Core Services §11" |
| **Current state** | The existing paths and what each does. Use "None. New project." only for the first scaffold task with no earlier dependency. | "Confirm the paths before coding." |
| **Changes** | Each file to create or change. For each: the class, function, route, table, or screen, with names and types. | "Implement the result in Purpose." |
| **Data and examples** | One example input and the exact output: rows, JSON, or screen text | No example |
| **Errors** | Each failure, and what the code does: the status code, the message, or the log line | "Handle errors." |
| **Controls** | **Access**, **Input**, **Output**, **Data**, and **Limits**. Also **Accessibility** for a task that changes a screen. Each line is an exact control with values, or "None." and the reason. | "Follow security best practices." |
| **Acceptance tests** | The test file, a **Run:** line with the command for only these tests, and 1 to 4 tests. Each test has a name, a **Kind:**, and Given, When, Then with exact values. | "The events use stable field IDs." |
| **Keep working** | The existing test files that must pass with no change, and the public names that keep their signature. "None." for new code with no callers. | "Do not break anything." |
| **Not in this task** | Work that a reader can expect here, and the task that does it | "No duplicate history." |
| **Questions** | Each decision that blocks the task. "None." when there are none. During the build, the answered questions stay here. See [tiers.md](tiers.md). | Open questions in other sections |

## Rules

1. Say each thing in the names that the code uses. Put names, paths, and values in code spans.
2. Copy the requirement text. A developer must not open three other files to know what to build.
3. Read each path in **Current state** in the code. Mark each new file `(new)` in **Changes**.
4. Make the contract decisions. That is the purpose of the task. There are two classes of decision:
    - **Contract:** a public API, a stored data format, a behavior that the user sees, or a security control. The task fixes each one.
    - **Local:** a private name, a helper, an internal type, or defensive handling of bad input. The developer makes it with the language skill and standard practice. Do not write it in the task.

    End each list item in **Changes** and **Errors** with its source tag: `[src: JAMES-004-R01, new]`.
    A source is a feature spec or QA ID, or a task ID. It can be a decision ID such as `JAMES-ADR-004`, or a design document ID such as `JAMES-004-DESIGN`. It can also be a file in the repository, `new`, or `local`.
    `new` means that you made a contract choice, with no source in the project. The design check in [ready.md](ready.md) reviews each `new` choice. `local` marks a local choice that you must name, such as a file that a test needs. The design check does not review it.
    Bad or impossible input gets the safe result: refuse it, skip it, or send it to review. Examples are a NaN size and a damaged file. Write the rule once. Do not list each case.
    A task file is about as long as the code that it expects, or shorter.

Surface a meaningful technical or interface choice before implementation when it can affect user-visible behavior, data or storage, security or privacy, platform support, dependencies, architecture, product-affecting performance, maintenance, or reversibility. Give real options, a recommendation, tradeoffs, impact, reversibility, and the exact owner choice needed. Routine details within the approved direction may proceed without interruption and should be recorded for traceability.

5. Use the names from the tasks that this task depends on. Read their code when they are Done.
    An earlier Advisory finding or idea not proved is not a requirement. Do not design for it, unless the owner made it a requirement.
6. Give each acceptance test exact values. "It works" and "is recorded" are not values.
    Walk each test input through the rules of the task by hand, and compare the result with the expected value. Check an input that meets two rules first, such as text that matches two patterns.
7. Link each acceptance test to the QA case that it automates, when there is one.
   When a test and the code disagree, compare both with the task and the approved feature requirements. Requirements control the expected behavior. Do not assume the existing code or the test is correct.
   Correct the part that conflicts with the requirements. When the requirements do not settle the behavior, report the gap to the coordinator. Use the scope-gap procedure when the approved requirement must change.
8. Write each "do not" as a fact: "Do not call `Task::save()` events for history. `TaskService::update()` calls the recorder." Not: "Do not rely only on model events."
9. Do not copy project rules into the task. Test data, evidence, commit, and review rules go in `AGENTS.md` once.
10. Short sentences do not mean less information. Use more sentences, not fewer facts.
11. Give the expected result, not the steps to write the code. A task gives the result, the inputs and outputs, the limits, the acceptance tests, and the controls. The developer agent of each tier has its own process.
12. For a `t0` or `t1` task, also give the full signature of each public function. Give exact inputs with their outputs. In **Current state**, name one file to copy. For the first scaffold, give the file layout and target names instead.
    Write each rule as exact checks that a literal reader can follow. "Validate the date" is not a rule. "Split at `-`. Each part has only ASCII digits. The month is 1 to 12. Check the day against the calendar." is a rule.
    Name each trap of a library or function that the task uses, as a fact: "Do not use `strtotime()`: it changes February 30 to March 2." A trap of the whole language goes in the language skill, not in the task.
    Two patterns get the few lines of code in **Changes**, as an exception to item 11:
    - a changed copy of a large value: `var copy = settings`, then `copy.isSyncEnabled = false`;
    - an error that a nearby `catch` must not catch: the exact `do`/`catch` shape, with the check after the block.

    Give the type of each declaration in code that a task shows: `let values: [SQLiteValue] = [.text(id)]`, not `let values = [.text(id)]`.
13. An example in **Data and examples** can show a rule. Examples of a rule: an order, a format, a limit, or a default. Also write the rule in a sentence in **Changes**, **Errors**, or **Controls**. A model can miss a rule that only an example shows.
14. Do not repeat rules from `AGENTS.md` or from a skill. The agent loads those files already. More text costs tokens and does not give better code.
15. A task that changes a screen names the pattern register entries that it uses on its **Patterns:** line, from `docs/project/patterns.md`. Use the IDs from the UX document. When no UX document exists, use the register entries directly. Never use a `Replaced` entry.
16. When no pattern applies, write "None." and state why. Use the platform rules and the feature's accessibility requirements.
17. In **Depends on**, use full task IDs from this or another feature map.
18. Before handoff, self-review each example, pseudo-code fragment, and test value. Follow the project's formatting, naming, type, and data conventions. Mark intentionally non-literal pseudo-code. Do not present an illustrative code shape as required implementation.

## Task types

Write the **Type:** line. Each type adds the lines in this table. Put a refactor and a behavior change in separate tasks.

| Type | Also write | Rules |
| --- | --- | --- |
| `feature` | Nothing more. | |
| `bugfix` | **Defect:** the defect ID in `<feature ID>-DEFECTS.md`, such as `JAMES-004-D03`. For a bug found after release, the GitHub issue, such as `#42`. Also cover the requirement that the defect breaks. | Give the root cause in **Current state**, with the file and the line. The first acceptance test shows the defect and fails before the fix. For a security defect, give only the defect ID, the control, and the test. The attack details stay in the security advisory or in the `security-defects/` folder, because Git tracks the task file. |
| `refactor` | **Behavior change:** None. | The existing tests are the acceptance tests. List them in **Keep working**. |
| `spike` | **Question to answer:** one question. **Time box:** in minutes. **Output:** a decision note or a decision record draft, with its path. | No production code from a spike merges. Write the next tasks from its answer. A spike has no acceptance tests and no controls: write "None." in each with the reason. |
| `migration` | **Rollback:** how to undo the change. Or "Cannot undo." with the owner's approval and the date. **Backup:** where the backup is. | Give the rows before and after in **Data and examples**. A migration that moves or deletes data is `t4`. |

## Controls

**Goal:** the developer gets the exact control and its values. A general reminder, such as "make it secure", does not make code secure, and it makes the code fail more tests.

1. Write each line: **Access**, **Input**, **Output**, **Data**, and **Limits**. Add **Accessibility** when **Changes** names a screen file: a view, a template, a component, or a page.
2. Each line is a fact with values, and a source tag. Copy the control from the feature's SEC case, and add its `S` ID to **Covers**.
   For a shared project rule, cite the section in `architecture.md` or `AGENTS.md`. Give the exact value that applies to this task.
3. **Access** uses the role names in **Actors**. When the app has no roles, identify any permissions the task still uses. Examples include file permission, sandbox access, and access to a service.
4. Give the **Data** control for each field that the feature's **Data** section marks Personal or Secret. Say how the code stores it, logs it, and shows it.
5. Write "None." and the reason when a line does not apply. Some names make "None." wrong. These are a route, a form, a query, a login, a permission, a secret, a token, and an outside call. When **Changes** names one, "None." alone fails the checker.
6. Never write a general phrase, such as "best practices", "secure coding", or "industry standards". The checker fails it.
7. **Accessibility** gives the result for the user. For web work, cite the WCAG 2.2 success criterion. For native screens, cite the requirement and the platform guidance. Examples: the keyboard order, where the focus goes after an action, and the name of a control. Another example: the message that a screen reader announces. Do not give code steps.
8. A task with a `[security]` requirement lists at least one `S` ID in **Covers**.
9. Each control that is not "None." has an acceptance test that shows it. A test that shows a refusal gives the exact refusal result.

## Existing protected data in a new store

When **Changes** creates a new store or output for existing protected data, list the source representation and each inherited rule in **Controls** or **Data**. Reuse the source's canonical filtering, redaction, masking, or transformation function when one exists. State and justify any intentional difference, including its fields, reason, access, remaining protections, and approval.

Add acceptance tests that inspect the new destination itself. Test each applicable field allowlist, redaction, scope, access, length, retention, deletion, encryption, logging, export, and audit rule. A feature that creates unrelated new non-sensitive data does not need inherited cross-storage checks.

## Initialization lifecycle

When **Changes** performs one-time setup, creates defaults, seeds data, installs first-use configuration, runs a repair step, or uses a completion marker, state the authoritative source and exact behavior for applicable empty, repeated, interrupted, deleted, reset, restored, migrated, corrupt, and inconsistent states. Define whether retry does nothing, creates missing required items, reconciles, resumes, replaces, fails safely, or requires explicit approval. Do not assume an empty state always means setup should run again.

Add acceptance tests that cover each applicable lifecycle state, including deletion of generated data and interrupted setup. The tests must verify the selected product behavior at the destination itself and must not silently undo intentional user actions.

## Authoritative checks

When an existing linter or mechanical checker can express the task's goal, make it the task's completion authority. Do not create a separate one-time supervisor search as the source of truth.

Name all of the following in the task:

- The exact tool and rule or rule set
- The tool version and configuration
- The files or directories in scope
- The command that runs the check
- The expected completion result
- The initial findings from that command
- Any approved exclusions or versioned baseline

The supervisor, coder, runner, and reviewer use the same rule, version, configuration, command, and scope. Record the check output as task evidence. If any of those change, record the change and run the check again.

Scope a rule to the task when that is sufficient. Do not enable a broad project-wide rule that creates unrelated work without the owner's decision. When no existing checker can express a recurring goal, define one shared mechanical checker or test and document why an existing tool was insufficient.
## Acceptance tests

**Goal:** the developer never writes the tests that judge its own work.

Before indexing, unwrapping, casting, or dereferencing a value in a test, establish a hard precondition or use a safe test-framework helper. Do not use a soft expectation and then continue as though it passed. Make fixtures and stubs provide the state that the test requires.

1. The task author writes the acceptance test code, in the same pass as the task file. Write each test against the names, paths, and types in **Changes**, and the exact values in **Given**, **When**, and **Then**. The test must fail for the missing behavior.
   For a compiled target, follow the language skill. Add the smallest compiling signatures or fixture the tests need. Keep this scaffold editable by the developer. Run tests when the owner requests them and at the end of the milestone.
   For Swift, run `swiftlint lint --no-cache --strict <test-file>` on each new or changed acceptance test before Ready. Run it from the directory with the project's SwiftLint config.
2. Commit the test file with the task file. The ready check reads both.
3. After that commit, the test file is protected. The developer does not change, skip, or weaken a test in it. When a test must change, for example because a name must change, the developer hands back a **Question**. The hand-back checker fails a change to a protected test file, and each new skip marker.
4. Give the **Run:** line: the command that runs only this task's tests, with the test file or the test names.
5. Give each test a **Kind:**: `example`, `property`, `browser`, or `visual`.
6. Each test compares a result with an exact value. A test that only runs the code, or only checks for "no error", is not a test.
7. Write a `property` test for each rule that must always be true, in these tasks. The checker uses the same list.
    - each task that covers a `[security]` requirement, or has an `S` ID in **Covers**, on each tier. Examples: a user without the permission never gets the record; each value outside the allowed range is refused.
    - each `t3` or `t4` task with an **Invariants:** line that is not "None.".

    A filled **Controls** line alone does not make a `property` test necessary. For other tasks, `example` tests are enough when they show each rule. You can also write a `property` test for them.
8. Give each `t3` and `t4` task an **Invariants:** header line. List each rule about money, counts, permissions, dates, or other values with a large effect that must always be true. Example: "The total of each invoice equals the sum of its lines." When the task has no such rule, write "None." and the reason. The reviewer checks that the line is complete.

    Write the rule of each `property` test in words in the test's **Then:** line. Use generated inputs, or enumerate every value in a bounded domain. Include boundary values. Assert the same rule for each input. A few chosen examples do not qualify.
    Use an approved library or the language skill's native test runner. Get approval before you add a dependency.
9. A `browser` or `visual` test uses the `web-testing` skill.

## Words that hide a missing fact

Each of these words means that the author did not write the fact. Replace the word with the fact.

| Word | Replace with |
| --- | --- |
| "applicable", "relevant", "appropriate" | The list of items, by name |
| "the approved contract", "the approved runner" | The file path and the section |
| "required", "necessary" (with no list) | The list |
| "safe", "ordinary", "proper" | The rule that makes it so: "fields with `audit: true` in `config/audit.php`" |
| "as needed", "if needed", "where needed" | The condition |
| "etc." | The closed list |
| "confirm before coding" | The fact. Find it now, or add a question. |

## Test compilation

When the language and test runner support it, compile acceptance tests against the approved interface stubs before handoff. Use the project test toolchain. Do not add a reference implementation only to compile tests. Compilation does not replace execution against the finished code or any required behavioral test.

When a task uses a newer language, compiler, SDK, or runtime feature, state the material benefit, minimum toolchain version, exact signatures and error behavior, required annotations or syntax, and a small exact usage example. Add a compile check, stub, or integration harness before handoff. If the feature does not compile, correct the verified task or choose a simpler equivalent; do not silently remove required error information.
