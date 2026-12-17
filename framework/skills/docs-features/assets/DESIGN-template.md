# PROJ-000-DESIGN: Feature name

[One sentence: how the feature is built, for the task author and the reviewers.]

**Status:** Draft
**Approved by:** Not approved.
**Feature:** [PROJ-000-FEATURE.md](PROJ-000-FEATURE.md)

Replace `PROJ-000` with the feature ID, and `Feature name` with the feature's name. Save the copy as `PROJ-000-DESIGN.md` in the feature folder. Delete this line.

## Context

The code that exists now and the limits that it puts on the design. Link to `docs/project/architecture.md`. Do not copy it.

## Approach

The design in a few sentences: the parts, and how they work together.

## Data model

Each table, column, type, index, and key. Start from the **Data** section of the feature spec. Give each migration.

## Contracts

Each route, event, or file format that other code uses: the name, the input, the output, and each error with its status code and message.

## Alternatives considered

| Alternative | Why not |
| --- | --- |
| A design that can also work. | The reason it was not chosen. |

## Cross-cutting concerns

**Security:** How the design enforces the `[security]` requirements and the **Must not** column of **Actors**.
**Privacy:** How it treats the fields with the sensitivity Personal or Secret.
**Performance:** The quality targets from `PROJECT.md` that apply, and how the design meets them.
**Logging:** What the code logs, and what it must not log.

## Rollout

The migration order, the data changes, and how to undo them. Write "None." when there is nothing to roll out.

## Decisions

Each choice that is hard to change, with its decision record: `PROJ-ADR-001`. Write "None." when there are none.
