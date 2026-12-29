# Design document (DESIGN)

**Goal:** decide how a large or risky feature is built one time, before the tasks. Then each task uses the same data model and contracts, and no task makes its own.

Copy [../assets/DESIGN-template.md](../assets/DESIGN-template.md) to start.

## When to write one

Write a design document when one or more of these is true:

1. The feature adds or changes a database schema.
2. The feature adds or changes a public API, an event, or a file format that other code uses.
3. The feature changes code in 2 or more modules.
4. There are 2 or more workable ways to build the feature.

Otherwise, use the task files for the design. A new or changed entity in **Data** can signal a schema change.
When no trigger applies, write `**Design:** Not needed. Reason: <reason>` in the feature spec. Explain why the new or changed entity does not trigger a design document.
`check_feature_docs.py` warns when **Data** marks an entity `(new)` or `(changed)` and there is no design document or reason.
The author and the reviewer check the triggers above. A reason does not remove a trigger.

## Rules

1. Write it after the feature spec is Approved, and before the task map.
2. Write it on a `t3` model. See the `docs-tasks` skill's `references/tiers.md`.
3. The feature spec is the "what". The design document is the "how". Do not change a requirement here. When the design needs a requirement change, add an open item to the feature spec.
4. Start the data model from the **Data** section of the feature spec. Use the same names.
5. Give each contract exactly: the route or event name, the input, and the output. Also give each error, with its status code and message.
6. List at least one real alternative under **Alternatives considered**, with the reason it was not chosen. **(script)**
7. Each choice that is hard to change also gets a decision record (ADR). Examples are a schema and a public API. The `docs-project` skill has the rules. The owner approves the design document when it has such a choice. When it has no such choice, the coordinator approves it. The approver writes **Status:** Approved and the **Approved by:** line.
8. Task files tag their design choices with the design document as the source: `[src: JAMES-004-DESIGN]`. The task design check then reviews fewer `new` choices.
    Only an Approved or Done design document is a source. While it is Draft, `check_tasks.py` counts each choice that cites it as `new`, and the design check reviews the choice. **(script)**
9. Link the design document from the **Related** section of the feature spec, with the type `Design`.
10. For every value exposed by a contract, error, report, screen message, API response, file, or event, identify its source in **Data**, **Actors**, an approved input or output definition, or a documented derivation rule. Do not invent a runtime value to make a message sound complete.


## Existing protected data in a new store

When a feature copies, derives, persists, logs, exports, indexes, caches, reports, or otherwise exposes existing protected data in a new location, compare the source's data-handling rules with the new location before task writing. Check applicable field allowlists, redaction or masking, sensitivity, length limits, access controls, tenant or account scope, retention and deletion, encryption, logging, export, and audit rules.

Reuse the source's canonical filtering, redaction, masking, or transformation function when one exists. If the new location intentionally differs, document the differing fields, reason, access, protections that still apply, and required owner or security approval. Add acceptance tests that inspect the new location itself. Do not apply this checkpoint to unrelated new non-sensitive data.

## Initialization lifecycle

When a feature performs one-time setup or stores a setup-completion state, define the lifecycle and authority before tasks are written. State the behavior for applicable first-use, existing-state, successful, repeated, interrupted, deleted, reset, restored, migrated, corrupt, and inconsistent states.

Choose and document the authoritative information: current state, a completion marker, a versioned setup record, an explicit user action, or a defined combination. Define whether an empty state is uninitialized, intentionally empty, reset, incomplete, corrupt, or unknown. Define safe retry and idempotency behavior. Do not recreate defaults or silently reverse user deletion unless the approved product behavior explicitly requires it.

## Concurrency checkpoint

Every design must briefly answer whether two processes, threads, agents, or background tasks can access the same mutable state. If no, state that no specialized concurrency work is needed. If yes or uncertain, identify each shared state item and every reader and writer, choose the owner of the state, define protection and reload-before-save behavior, document conflicts and crash recovery, and add concurrency-specific acceptance tests. Do not require this detailed process for a demonstrably single-process feature with no shared mutable state.
