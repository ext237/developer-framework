# UX document (UX)

**Goal:** a designer or a developer knows each screen, each state, and each step of the flow, so no state is left to a guess.

Apply the `docs-gui-design` skill. A UX document is required when the feature adds or changes screens, controls, states, or user flows that need design decisions. Obtain approval before task planning. Record the reason when no UX document is needed.
Copy [../assets/UX-template.md](../assets/UX-template.md) to start.

## Rules

1. Give each screen or flow an ID: `**JAMES-001-U01**`. Put the ID at the start of the line.
2. Link each item to the requirements it supports, with a `**Supports:**` line.
    For each screen, name the target platform and describe its regions, containers, controls, and their order. Describe resizing and scrolling. Use the interface skill for that platform.
3. Describe the flow as numbered steps: what the user does and what the screen shows.
4. Give each screen its own **States:** table, with one row for each state. The states are first use, empty, loading, partial, normal, error, and no permission. Write "Not applicable." for a state that the screen cannot have. Do not share one table between screens. **(script)**
5. Give the exact text for buttons, labels, and error messages when the wording matters.
6. For each control that changes data or state, write its interaction in four parts:
    - **Trigger:** the user action, or the system event, that starts it.
    - **Rules:** what changes, and in which order.
    - **Feedback:** what the user sees, hears, or feels. Name the entry in `docs/project/patterns.md` that it uses.
    - **Loops and modes:** how it changes after the first use, over time, or in a different state, such as offline.
7. Put mockups and images in the feature folder. Link to them. Give each image a text description.
8. Write accessibility notes for each screen: focus order, keyboard actions, and names for icon-only controls.
9. Put each accessibility need that must be tested in the feature spec as a requirement, so QA covers it.
10. A UX item is a description. A requirement in the feature spec controls when the two conflict.
11. For the **No permission** state, tell the reader which controls are absent or disabled. Specify any explanation and request-access action. Give required guidance in text that users can reach without hover. Link the interface requirement to the [permission rule](feature-spec.md#permission-requirements).
