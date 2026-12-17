# Design document (DESIGN)

**Goal:** decide how a large or risky feature is built one time, before the tasks. Then each task uses the same data model and contracts, and no task makes its own.

Copy [../assets/DESIGN-template.md](../assets/DESIGN-template.md) to start.

## When to write one

Write a design document when one or more of these is true:

1. The feature adds or changes a database schema.
2. The feature adds or changes a public API, an event, or a file format that other code uses.
3. The feature changes code in 2 or more modules.
4. There are 2 or more workable ways to build the feature.

Otherwise, do not write one. The task files hold the design of a small feature.
`check_feature_docs.py` warns when the **Data** section of the REQ has a `(new)` or `(changed)` entity and the feature has no design document.

## Rules

1. Write it after the REQ is Approved, and before the task map.
2. Write it on a `t3` model. See the `docs-tasks` skill's `references/tiers.md`.
3. The REQ is the "what". The design document is the "how". Do not change a requirement here. When the design needs a requirement change, add an open item to the REQ.
4. Start the data model from the **Data** section of the REQ. Use the same names.
5. Give each contract exactly: the route or event name, the input, the output, and each error with its status code and message.
6. List at least one real alternative under **Alternatives considered**, with the reason it was not chosen. **(script)**
7. Each choice that is hard to change, such as a schema or a public API, also gets a decision record (ADR). The `docs-project` skill has the rules. The owner approves the design document when it has such a choice.
8. Task files tag their design choices with the design document as the source: `[src: JAMES-004-DESIGN]`. The task design check then reviews fewer `new` choices.
9. Link the design document from the **Related** section of the REQ, with the type `Design`.
