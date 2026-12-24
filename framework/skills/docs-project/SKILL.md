---
name: docs-project
description: Documents about how the product is built and why - the architecture document, components and their allowed dependencies, decision records, the pattern register for interface behavior that repeats (feedback, notifications, confirmations), and design discussions that apply to more than one feature. Use before writing interface code that shows feedback or a notification, before a change to the structure of the code, when choosing a framework, a service, a storage method, or a public contract, when recording a design discussion, or when reviewing these documents. Feature requirements use the docs-features skill.
license: MIT
metadata:
  author: "Joe Lippeatt"
  copyright: "Copyright (c) 2026 Joe Lippeatt"
  source: "https://github.com/ext237/developer-framework"
  notice: "Keep the license and copyright notice in each copy of this skill."
---

# Project documents

**Goal:** a new developer or agent knows how the product is built, and why, before they change it.

## Layout

```text
docs/project/
    PROJECT.md                         The project spec: goals, non-goals, constraints. The docs-features skill controls it.
    architecture.md                    The components, how they connect, and the allowed dependencies.
    settings.md                        The settings register. The settings skill controls it.
    contracts.md                       Shared entities, outcomes, and state used by multiple features.
    patterns.md                        The pattern register: the design choices, and one implementation for each interface behavior that repeats.
    decisions/
        JAMES-ADR-001-use-postgres.md  One decision for each file. ADR: architecture decision record.
    design/
        2026-12-03-checkout-flow.md    Notes from a design discussion, with the date first.
```

1. The project code is the one in `docs/README.md`. The `docs-features` skill defines it.
2. Never reuse a decision number. Use the next free number.
3. Design notes for one feature go in that feature's folder. Interface notes go in its UX document, and technical design goes in its DESIGN document. The `docs-features` skill has the rules. Put notes in `design/` only when they apply to more than one feature.

## Always apply

1. Read `architecture.md` before you change the structure of the code: components, their connections, storage, or services.
2. Update `architecture.md` in the same change as the code that changes the structure.
3. Write a decision record when a choice is hard to change later. See [references/decisions.md](references/decisions.md) for the list.
4. Never change an accepted decision record. To change a decision, write a new record that replaces it.
5. A **Proposed** decision is not authority. Do not build on it until a person accepts it.
6. A decision does not change a requirement. Change the requirement with the `docs-features` skill.
7. A design discussion is not authority. Record its result as a decision or a requirement change.
8. Write all project documents with the `asd-ste100` skill.
9. Read `patterns.md` before you write interface code. Use its design choices, and the entry for each behavior that repeats. When no entry exists, follow [references/patterns.md](references/patterns.md).
10. An agent never sets a pattern entry or a design choice to Accepted. Only the owner does.
11. You own the ripple. Your change can affect other files: a component, a decision, or a pattern entry. Update each affected file in the same change. Run the checkers before you hand back the work.
12. A decision record is never the only place that states a result. `architecture.md` or `PROJECT.md` states the result, such as "The product uses PostgreSQL". The record gives the reasons and the rejected options. Links go in both directions. The record's `**Stated in:**` line names the file and the section. That section links to the record. When a record becomes Accepted or Replaced, update that section in the same change.

Add these lines to the project's `AGENTS.md`:

> Read `docs/project/architecture.md` before you change the structure of the code. Record hard-to-change choices in `docs/project/decisions/`.
>
> Read `docs/project/patterns.md` before you write or change interface code.

## Read more only when needed

| When the task involves | Read | Template |
| --- | --- | --- |
| The architecture document, components, allowed dependencies | [references/architecture.md](references/architecture.md) | [assets/architecture-template.md](assets/architecture-template.md) |
| Shared entities, outcomes, and state | [Shared contracts](../docs-features/references/contracts.md) | [Contract register](../docs-features/assets/contracts-template.md) |
| Decision records | [references/decisions.md](references/decisions.md) | [assets/decision-template.md](assets/decision-template.md) |
| The pattern register: design choices and repeated behavior | [references/patterns.md](references/patterns.md) | Apple or mixed: [assets/platform-patterns-template.md](assets/platform-patterns-template.md). Web only: [assets/patterns-template.md](assets/patterns-template.md) |
| Design discussion notes | [references/design.md](references/design.md) | [assets/design-notes-template.md](assets/design-notes-template.md) |
| Reviewing project documents | [references/review.md](references/review.md) | |
