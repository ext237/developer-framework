---
name: code-design
description: Language-independent rules for code layout (four-space indents, a blank line and a comment before each major block), for splitting code into reusable, testable, maintainable functions and shared utility files, and for resolving structure-review flags. Use when writing, refactoring, or reviewing code in any language, or when a structure checker reports a function for review.
license: MIT
metadata:
  author: "Joe Lippeatt"
  copyright: "Copyright (c) 2026 Joe Lippeatt"
  source: "https://github.com/ext237/developer-framework"
  notice: "Keep the license and copyright notice in each copy of this skill."
---

# Code design

Write functions that are reusable, testable on their own, and easy for a person to maintain.
Decide what becomes a function by what the code does, not by how many lines it has.

## Layout for reading: framework rule

These rules apply to code, config files, templates, and code examples in each language. They replace the language's usual indent width.

1. Indent with 4 spaces.
2. Put a blank line before each major code block. Then put a short comment that says what the block does. Then put the code.
3. A major code block is a function, a class, a CSS rule group, or a config section. A group of steps in a long function is also one.
4. Write the block comment in plain words, as a person types a note. Say what the block does for the task, not how the code works. It does not need to explain the design.
5. Do not comment for the sake of a rule. Small rules inside a commented CSS section and one-line helpers need no comment of their own.
6. Line comments still follow the `asd-ste100` skill's `references/comments.md`: they say why.

Exception: a platform standard that requires tabs, such as the WordPress coding standards, keeps tabs. Set the editor tab width to 4.

```js
// Load the saved theme, or use the system setting.
function readTheme() {
    const saved = localStorage.getItem("theme");
    return saved ?? "system";
}

// Apply the theme to the page and update the switch.
function applyTheme(theme) {
    document.documentElement.dataset.theme = theme;
    updateSwitch(theme);
}
```

## Formatters and linters

1. Use the formatter and linter settings in the repository. Do not use your own settings.
2. Run them in check mode on the files that you changed.
3. Do not reformat code that the task does not change.
4. Do not turn off a warning without a reason. Write ` -- <reason>` after the suppression, or a comment that starts with `Reason:` on the line before it.
5. Give each `TODO`, `FIXME`, or `HACK` note a task, defect, or issue ID: `TODO(JAMES-004-T03): add the archive filter`. Without an ID, do the work now or remove the note.
6. Remove debug statements and merge conflict markers before you hand back the work. Debug statements include `debugger`, `breakpoint()`, `var_dump()`, `print_r()`, and `dd()`.
7. The `code-review` skill's `scripts/check_diff.py` finds these problems in the review. Its `references/diff-checks.md` lists each check.

## Names

1. Use one name for one idea. Use the names in the feature spec and in the code that exists.
2. Name a Boolean for its true state: `isArchived`, `hasAccess`.
3. Put the unit in the name when the value has one: `timeoutSeconds`, `maxUploadBytes`.
4. Do not use temporary names, initials, or abbreviations that the project does not define.
5. Do not rename a public name without the owner's approval. Public names include API fields, routes, database columns, and settings.

## Security-sensitive logic: hard rule

Put each piece of security-sensitive logic in its own named function. A review fails when it is inline.
Security-sensitive logic includes:

- Permission and ownership checks.
- Input validation and sanitizing.
- Output encoding decisions.
- Query building.
- Token and signature checks.
- Cryptography.
- File path and redirect target decisions.

A reviewer must be able to find, read, and test each one alone.

## Secrets: hard rule

Never put an API key, a token, a password, or a private key in a file that Git tracks. This includes code, tests, fixtures, examples, comments, and documents.
Read each secret from an environment variable or the platform's secret store. The `settings` skill's `references/deployment.md` has the rules.
A secret in a change fails the merge. Nobody can accept it as an exception. When a secret reaches a commit, tell the owner at once: the owner rotates it, also when the commit is not pushed.
A test value that looks like a secret also fails the scan. Build it when the test runs, such as `"sk_" + "test"`. Do not add an allowlist entry.

## Extract a function when the code

| Signal | Why | Example |
| --- | --- | --- |
| Is used in more than one place, or a planned change will reuse it | One fix applies everywhere | Formatting an address, building a cache key |
| Turns inputs into one result | A pure calculation is the easiest code to test | `calculateLateFee(balance, days)` |
| Makes a decision that deserves a name | The name explains the decision | `canEditInvoice(user, invoice)` instead of a six-part condition |
| Needs a long comment to explain it | The comment is a function name and doc comment waiting to happen | "Reconcile partial refunds against…" |
| Changes for a different reason than the code around it | Changes stay in one place | Validation rules beside output formatting |
| Talks to the outside world | Separating side effects from logic makes both testable | Database, HTTP, file, and email calls |
| Is at a different level of detail than its neighbors | The caller reads like a summary | `placeOrder()` calling `validateCart()`, `chargeCard()`, `sendReceipt()` |

## Do not extract when

1. The only gain is a shorter function. A one-use helper with no meaningful name or test only moves the reader around.
2. The steps must stay together: a transaction, or a lock that is taken and released. Splitting hides that rule.
3. The function is long but flat, and a reader follows it in one pass. Examples: a mapping table, or a dispatch over many event types.

When a large file or function makes the assigned change hard to understand, consider separating distinct responsibilities within the approved task scope. Do not split a file or function only because it exceeds a line count, and do not require a refactor before every task. Keep transaction, lock, and security behavior intact.

## Shared utility files

1. A function goes in a utility file only when two or more modules, classes, or files use it. Until then, keep it next to the code it serves.
2. Give each utility file one topic, named for that topic: `date-format`, `money`, `slug`. Never a catch-all `utils`, `helpers`, or `common` file.
3. Keep utility functions small, pure where possible, and free of hidden side effects. A function that writes data or calls a service belongs in a named service, not a utility file.
4. When a utility file collects a second topic, split it.
5. When a utility is no longer used in more than one place, move it back next to its user.

## Newer language features

Do not reject a newer language, compiler, SDK, or runtime feature merely because it is new. Use it when it gives a material benefit, such as safer behavior, stronger correctness, meaningful performance, or a necessary capability. When it gives no material benefit, use the simpler form that the project and coding model understand well.

A specification that selects a newer feature must state its concrete benefit, the minimum toolchain version, exact type signatures and error behavior, any required annotations or syntax, a small exact usage example, and a compile check, stub, or integration harness that proves the call pattern. If the feature does not compile, repair the verified specification or choose a simpler equivalent. Do not silently remove error information or weaken the required behavior.

## Know the checks before you write code

Read these checks before you write code.

1. The feature spec, QA, and SEC documents.
2. The `references/review.md` file and the "Security review checks" of each technology skill that the change uses.
3. The `code-review` skill's `references/general.md`.
4. The `definition-of-done` skill's "Done means" list.
5. The `performance` and `logging` skills, when the change touches data, requests, or errors.
6. The `definition-of-done` skill's `references/release.md`, when the change has a data migration or a feature flag.

When a check is not clear, ask before you write the code, not after the review.

## Tests

1. Do not write the tests that judge your own code. The task author writes the acceptance tests of the task. `qa` and `security` write the tests for their cases. Write other unit tests only in the test files that the task's **Changes** section names.
2. A test checks a result, not only that the code runs without an error.
3. Do not delete, skip, or weaken a test, or change an expected result, without approval from someone other than you. Never commit a focused test, such as `test.only()`.
4. A test that passes on a retry after a failure is a flaky test. Keep the failure in the results, and find the cause with the `defects` skill.
5. Do not use fixed waits, such as `sleep`. Wait for the result or the event.
6. Use separate test data for each test, so that tests do not change each other's results.
7. Send bad values and the exact limits to each new or changed input. Make each condition true at least one time and false at least one time. The `code-review` skill's `references/general.md` gives the examples.

## Active state, locks, and process watching

When work can be active across processes or sessions, the real lock is the source of truth. A sidecar status or metadata file may describe the holder, but its existence must never decide whether the resource is held. Keep process watching separate from lock ownership.

Use one framework-level process-watch abstraction. When the framework starts a child, retain its handle and use the runtime's portable `poll()` or `wait()` method. When watching by PID is required, setup must detect and record the strongest safe platform method available, using conservative polling only as a documented fallback. Acquire and hold the real lock through the protected operation, and report permission or I/O errors instead of treating them as an available lock.

## Errors and failures

1. Decide what the code does for input that is wrong, missing, denied, out of date, or sent twice.
2. Never report success for an operation that failed.
3. Put writes that must succeed together in one transaction.
4. Make an operation safe to repeat when a user or a job can send it again. The second request gives the same result.
5. When work stops before it ends, clean up what it started: files, locks, and partial records.
6. Keep secrets and personal data out of error messages. The `logging` skill has the rules.
7. Do not catch an error and ignore it. When the code must ignore an error, put a comment in the `catch` or `except` block that says why.

## When rules compete

Meet each requirement. When two choices compete, use this order:

1. Security and correct results.
2. Accessibility and reliability.
3. Performance.
4. Code that a person can read and change in one pass.
5. Speed of delivery.

When two requirements cannot both be met, stop and ask the owner.

## Fixes

Fix a defect where it starts, not where it shows. A check that skips code when a value is wrong is not a fix. Find out why the value is wrong. The `defects` skill gives the method.

## Component boundaries

When the project has `docs/project/architecture.md`, it lists the components and the allowed dependencies between them.

1. Read the allowed dependencies before you add an import or a call to another component.
2. Do not add a dependency that the document does not allow. Propose a decision record with the `docs-project` skill.
3. A reviewer reports each new import or call that the document does not allow.
4. Use the project's one system for each job: permissions, logging, settings, scheduled jobs, and the interface components. Do not add a second one.

## Classes, modules, and files

Divide code by job, not by size. Line counts do not decide where code goes.

1. Give each class or module one job. A reader can say it without "and".
2. Keep the code that changes for one reason together. Separate code that changes for different reasons.
3. Put a class or a module in its own file, as the language's convention says.
4. When a file collects a second job, move that job to its own class or module.
5. Keep each function short enough to read in one pass. The structure review flags below help.
6. Use composition before inheritance. Inherit only when the child is a true kind of the parent.
7. Depend on the public methods of another class, not on its internal data.

## Files and folders

1. Read the folder tree before you add a file or a folder.
2. Use the path that the platform or the build tool requires. Then use the project's convention.
3. Put each kind of file in one folder. Do not add a second folder for the same job.
4. Create a folder only when its first file needs it.
5. Name a file for what it does. Never use names such as `new`, `temp`, `final2`, or a date.
6. Keep generated files apart from source files. Never edit a generated file by hand. Do not commit build output, logs, or caches, unless the project requires them.
7. Do not copy a file to make a broken link or import work. Fix the link.
8. Do not move, rename, or reformat files that the task does not change.
9. Ask the owner before you change a public path, such as a URL or a package path.
10. Do not put the local path of one computer in a file, such as a path in `/Users/` or `C:\Users\`. Use a path from the project root, or a setting.
11. The framework folders do not ship with the project: `.agents/skills/`, `.agents/agents/`, `.claude/skills`, `.claude/agents/`, `.codex/agents/`, and `.claude/hooks/`. Never put project code, tests, or assets in them. Never import, link, or name a path in them in a project file. This includes comments and project documents. To use a skill asset, copy it into the project, then use the copy. Name a skill by its name, such as "the `ui-components` skill".

## Quick tests

- **Name test:** you can name the function without "and". `validateAndSaveAndNotify()` is three functions.
- **Summary test:** a reader understands the function from the names of the functions it calls.
- **Test-file test:** you can unit-test the block without setting up the rest of the function. If so, and the block matters, extract it.
- **Review test:** a security reviewer can audit this logic by reading one function.

## Structure review flags

Each language skill names the linter or the checker that flags long functions, many branches, and deep nesting (more than three levels of control structures).
A flag is not a defect. It requires a review with one of two outcomes:

1. **Split:** extract the separable jobs, using the signals above.
2. **Document:** when the function must stay whole, explain the structure in its doc comment. Then mark the function as reviewed, with the reason:
    - With a linter, turn off the flagged rule for that function only, with the linter's comment. JavaScript: `/* eslint-disable <rule> -- <reason> */` before the function and `/* eslint-enable <rule> */` after it. Swift: `// swiftlint:disable:next <rule>`, with the line `/// Reason: <reason>` at the end of the doc comment, directly before it.
    - With a language skill's checker, add `structure-reviewed: <reason>` to the doc comment.

Do not ignore a flag, and do not split code only to make the flag go away.
Deep nesting usually hides a named decision or a loop body that deserves its own function. Check that first.
