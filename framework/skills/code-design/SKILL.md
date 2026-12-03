---
name: code-design
description: Language-independent rules for code layout (four-space indents, a blank line and a comment before each major block), for splitting code into reusable, testable, maintainable functions and shared utility files, and for resolving structure-review flags. Use when writing, refactoring, or reviewing code in any language, or when a structure checker reports a function for review.
---

# Code design

Write functions that are reusable, testable on their own, and easy for a person to maintain.
Decide what becomes a function by what the code does, not by how many lines it has.
Example: a 100-line function holds four separate 25-line jobs. Make four functions, plus one short function that calls them.

## Layout for reading: framework rule

These rules apply to code, config files, templates, and code examples in each language. They replace the language's usual indent width.

1. Indent with 4 spaces. Do not use 2 spaces.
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

## Shared utility files

Shared utility files are good when they hold code used in several places. Prevent them from becoming dumping grounds:

1. A function goes in a utility file only when two or more modules, classes, or files use it. Until then, keep it next to the code it serves.
2. Give each utility file one topic, named for that topic: `date-format`, `money`, `slug`. Never a catch-all `utils`, `helpers`, or `common` file.
3. Keep utility functions small, pure where possible, and free of hidden side effects. A function that writes data or calls a service belongs in a named service, not a utility file.
4. When a utility file collects a second topic, split it.
5. When a utility is no longer used in more than one place, move it back next to its user.

## Component boundaries

When the project has `docs/project/architecture.md`, it lists the components and the allowed dependencies between them.

1. Read the allowed dependencies before you add an import or a call to another component.
2. Do not add a dependency that the document does not allow. Propose a decision record with the `docs-project` skill.
3. A reviewer reports each new import or call that the document does not allow.

## Quick tests

- **Name test:** you can name the function without "and". `validateAndSaveAndNotify()` is three functions.
- **Summary test:** a reader understands the function from the names of the functions it calls.
- **Test-file test:** you can unit-test the block without setting up the rest of the function. If so, and the block matters, extract it.
- **Review test:** a security reviewer can audit this logic by reading one function.

## Structure review flags

Language skills supply a checker that flags long functions, many branches, and deep nesting (more than three levels of control structures).
A flag is not a defect. It requires a review with one of two outcomes:

1. **Split:** extract the separable jobs, using the signals above.
2. **Document:** when the function must stay whole, add `structure-reviewed: <reason>` to its doc comment. Make sure the doc comment explains the structure.

Do not ignore a flag, and do not split code only to make the flag go away.
Deep nesting usually hides a named decision or a loop body that deserves its own function. Check that first.
