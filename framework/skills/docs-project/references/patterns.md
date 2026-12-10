# Pattern register

**Goal:** each interface behavior that occurs more than one time has one implementation. Each agent and each session builds it the same way.

The register is `docs/project/patterns.md`. Make it from [../assets/patterns-template.md](../assets/patterns-template.md) the first time that a project needs an entry.

## What goes in the register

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

Because each pattern has one call, a change to a Provisional entry changes one place. For this reason, you can build on a Provisional entry before the owner accepts it. This is different from a Proposed decision record.

## Status

| Status | Meaning | Who sets it |
| --- | --- | --- |
| Found | The code already does this. The entry records it. | An agent |
| Provisional | An agent chose the behavior. The owner must test and review it. | An agent |
| Conflict | The code does this in two or more ways. The owner must choose one. | An agent |
| Accepted | The owner tested the behavior and accepts it. | The owner only |
| Replaced | A newer entry replaces this entry. The entry links to the newer entry. | An agent or the owner |

1. An agent never sets the status Accepted. Only the owner writes the name and the date on the **Accepted by:** line.
2. An agent can change a Found, Provisional, or Conflict entry in its change.
3. To change an Accepted entry, add an entry with the status Provisional. Set the old entry to Replaced when the owner accepts the new entry.
4. When the owner rejects a Provisional entry, change the call to the owner's choice. Then set the status that the owner gives.
5. When the owner chooses one implementation for a Conflict entry, change each screen to use it. Remove the other implementations in the same change.
6. When one screen needs a different behavior, ask the owner. Record each approved exception in the entry.

## Report

1. In each hand-back and each report to the owner, list each entry that you added or changed. Give its ID and its status.
2. For each Provisional and Conflict entry, write the test steps for the owner in its **Review** field.
3. When a pattern applies to each project, write a framework suggestion in your report. Do not edit the skills. The owner changes the framework.

## Checks

1. Each feedback, notification, and repeated interaction in the change uses the call of its entry.
2. Each new behavior has an entry with the status Found, Provisional, or Conflict, in the same change.
3. No agent set the status Accepted.
4. No change adds a second implementation of a behavior that has an entry.
5. Each Provisional and Conflict entry has its test steps.
