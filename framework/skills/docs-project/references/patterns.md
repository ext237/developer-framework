# Pattern register

**Goal:** one app has one design. Each need has one choice, and each interface behavior that repeats has one implementation. Each agent and each session builds it the same way.

The register is `docs/project/patterns.md`. It is the one source of truth for the design of the project. Setup makes it for a web project. When it does not exist, make it from [../assets/patterns-template.md](../assets/patterns-template.md).

## What controls the design

| Part | Where | What it holds |
| --- | --- | --- |
| Fixed rules | **Always** in each UI skill | Accessibility and consistency. Nothing overrides them, also not an Accepted choice. |
| The project's design | `docs/project/patterns.md` | Each concrete choice, such as a switch or a checkbox |
| Method and defaults | The other parts of the UI skills, and the template | How to choose, and the choice to start from |

Read the fixed rules and the register. Build from them. A value in a UI skill, such as a size or a position, is a default. Never change the design of a project to agree with a default.
When a choice breaks a fixed rule, follow the fixed rule, and tell the owner.

## Design choices

The **Design choices** table has one row for each need. The framework does not ask the owner design questions at setup. Decide each choice when the work first needs it.

1. Find the row for your need before you write interface code. Use its choice. Use one control type for each type of input in the app. When one setting uses a switch for on or off, each setting does.
2. Before you use a row with the status **Default**, search the code. When the code already uses one different choice, the code is correct. Write that choice in the row, with the status **Found**.
3. When the code uses two or more choices for one need, set the row to **Conflict**. List each choice and its files. Use the choice that more screens use, until the owner decides.
4. When the code has no choice, use the Default. Do not ask the owner, and do not change the status.
5. When no row exists, add a row. Take the choice from the template or from the UI skill, set the status **Provisional**, and then build it.
6. When the project has a design system or a component library, write its name in **Component library**. Use its components. Use the references of the `ui-components` skill only for the accessibility rules and tests.
7. Do not copy token values into the table. Name the token or the tokens file.
8. In **Source**, write where the choice comes from. Use `Framework`, `Code`, `Owner` with the date, or the ID of a decision record.

### Change a design choice

Only the owner changes an Accepted choice. In Claude Code, the guard hook stops a role agent from adding, changing, or removing a row with the status Accepted. Only the coordinator writes an Accepted row, when the owner decides.

A project rule that is not an interface design choice goes in `docs/project/charter.md`. The `team-workflow` skill's `references/coordinator.md` has the rules.

1. Find each place that uses the choice. Show the owner the list before you change the code.
2. Change the row, and change each place to agree. No place keeps the old choice, unless the owner approves an exception in the row.
3. When the change is too large for one task, the coordinator makes the tasks with the `docs-tasks` skill. The change is not Done while one place has the old choice.

## What goes in the Behaviors table

Add an entry for each behavior that more than one screen uses:

- The feedback for a user action. Examples: the result of a save, a busy state, or a copy to the clipboard.
- Notifications: toasts, notice boxes, banners, and dialogs. The `ui-notifications` skill gives the types.
- A confirmation before a delete, or before an action that cannot be undone.
- Empty, loading, and error states.
- How a form shows errors, help, and rules while the user types.
- Each other interaction that more than one feature uses, such as drag and drop, or an undo.

A behavior on one screen only goes in the feature's UX document. The `docs-features` skill has the rules.

## Before you write interface code

1. Read `docs/project/patterns.md`. When it does not exist, do steps 3 to 6 for each behavior that your task needs.
2. Find the entry for each behavior that your task needs. Use the call that the entry names. Do not make a second implementation.
3. When no entry exists, search the code for an implementation. Search for these words: `toast`, `notify`, `alert`, `dialog`, `banner`, `aria-live`, `role="alert"`, `role="status"`, and the names of the project's components.
4. When the code has one implementation, add an entry with the status **Found**. Write what the code does, not what it must do. Then use it.
5. When the code has two or more implementations, add one entry with the status **Conflict**. List each implementation and its files. Use the implementation that more screens use, until the owner decides. Do not add an implementation.
6. When the code has no implementation, choose the behavior. Use the related entries, the decision records, the UX document, and the skill for the behavior, such as `ui-notifications`. Add an entry with the status **Provisional**. Write the need, the choice, the reason, and the entries that the choice is **Based on**.

## Build each pattern behind one call

1. Put each pattern in one function or one component, such as `notify.saved(name)`. Each screen calls it. No screen builds the markup or the behavior again.
2. The entry names the call and its file.
3. A change to a pattern changes the function or the component, and the entry, in the same change.
4. An entry agrees with the design choices. Example: the toast of a save shows at the **Position of a toast**.

You can build on a Provisional entry before the owner accepts it. This is different from a Proposed decision record.

## Example entry

```markdown
## JAMES-P01: The result of a record save

**Status:** Provisional
**Accepted by:** Not accepted.

| Field | Value |
| --- | --- |
| Need | The user saves one record and must know the result. |
| Call | `notify.saving(button)` when the save starts. Then `notify.saved(name)` or `notify.saveFailed(reason)`, which also end the busy state. All in `src/ui/notify.js` |
| Behavior | Success: a toast with the text "[name] saved". It closes after 6 seconds. A polite live region announces it. |
| Failure | A notice box above the form, with the text "Record not saved: [reason]" and the next step. It stays until the user fixes the problem. Never a toast only. |
| Feedback before the result | `notify.saving(button)` shows the busy state of the Save button at once. The form cannot send a second time. |
| Based on | Position of a toast. The `ui-notifications` skill: a notice box for an error that stops the work. |
| Do not | Use `alert()`, add toast markup in a screen, or add a second toast library. |
| Exceptions | None. |
| Review | 1. Save a record. The toast shows, and a screen reader announces it. 2. Stop the network, then save. The notice box shows the reason, and the form keeps the data. |
| Links | [Feature IDs, decision records] |
```

## Status

The statuses are the same for a design choice and for a behavior. Only a design choice can be Default.

| Status | Meaning | Who sets it |
| --- | --- | --- |
| Default | The framework's choice. The project did not make a different choice. It needs no review. | Setup |
| Found | The code already does this. The entry records it. | An agent |
| Provisional | An agent chose the behavior. The owner must test and review it. | An agent |
| Conflict | The code does this in two or more ways. The owner must choose one. | An agent |
| Accepted | The owner tested the behavior and accepts it. | The owner only |
| Replaced | A newer entry replaces this entry. The entry links to the newer entry. | An agent or the owner |

1. A role agent never sets the status Accepted. The coordinator sets it only when the owner decides. The coordinator writes the owner's name and the date. They go on the **Accepted by:** line of an entry, or in the **Source** of a design choice.
2. An agent can change a Found, Provisional, or Conflict entry in its change.
3. These steps are for a behavior. "Change a design choice" has the steps for a design choice. To change an Accepted entry, add an entry with the status Provisional. Set the old entry to Replaced when the owner accepts the new entry.
4. When the owner rejects a Provisional entry, change the call to the owner's choice. Then set the status that the owner gives.
5. When the owner chooses one implementation for a Conflict entry, change each screen to use it. Remove the other implementations in the same change.
6. When one screen needs a different behavior, ask the owner. Record each approved exception in the entry.

## Report

1. In each hand-back and each report to the owner, list each entry that you added or changed. Give its ID and its status. Do the same for each design choice. Say when a choice is different from the framework default.
2. For each Provisional and Conflict entry, write the test steps for the owner in its **Review** field.
3. When a pattern applies to each project, write a framework suggestion in your report. Do not edit the skills. The owner changes the framework.

## Checks

1. Each control, position, size, and word in the change agrees with its row in **Design choices**. No change adds a second control type for the same type of input.
2. Each feedback, notification, and repeated interaction in the change uses the call of its entry.
3. Each new behavior has an entry with the status Found, Provisional, or Conflict, in the same change.
4. No agent set the status Accepted.
5. No change adds a second implementation of a behavior that has an entry.
6. Each Provisional and Conflict entry has its test steps.
7. When the change includes a new choice for a need, no place in the code has the old choice.
