# Clarity check

**Goal:** find each question about a feature spec before it is Approved, while a gap costs only a sentence to fix. Models do not find their own gaps well, so a separate reader does this check.

## When

1. One time before a feature spec moves from Draft to Approved.
2. After a change to an Approved feature spec: read only the changed requirements.

## Steps

1. Start a separate agent, not the author of the feature spec, on a `t2` model.
2. Give it the feature spec, the UX document if one exists, and the `PROJECT.md` items that the **Goals:** line names.
3. The reader reads the **Related** section first. It does not ask a question that a related document answers.
4. The reader writes each question that it must ask before it can plan the tasks. It uses the areas in the table below.
5. The reader also compares the **Digest:** with the requirements, and reports each difference.
6. The author adds each question as an open item, with **Source:** `Clarity check`, options, and a recommendation.
7. When the reader has no questions, write the reader and the date on the `**Clarity check:**` line: `Review agent, 2026-12-17.`
8. The owner answers the open items. The feature spec stays Draft until each one is closed.

## Areas

| Area | The reader asks |
| --- | --- |
| Scope | Is it clear what is in and what is out? Use the [feature boundary guidance](feature-spec.md#feature-boundary). |
| Actors | Is each role in the table? Does each permission requirement use a role from the table? |
| Data and states | Does each field have a type, limits, and sensitivity? Is each state in the state table? |
| Errors | Does each "When" requirement that can fail have its "If ..., then" partner? |
| Limits | Does each number have a unit and a **Why:**? |
| Screen text | Is the exact text given where the wording matters? |
| Integrations | Is each outside service named, with what it sends and receives? |
| Terms | Does each term have one meaning, from the `PROJECT.md` glossary? |
| Examples | Does an example show a rule that the requirement text does not state? |

## Reader prompt

> Read `<feature spec path>`. Read its **Related** section first. Do not write code.
> List each question that you must ask before you can plan the tasks. Use the areas in `clarity.md`.
> Do not ask a question that the feature spec or a related document answers.
> Do not answer a question with a guess. Report it.
> Compare the **Digest:** with the requirements, and report each difference.
> When you have no questions, write "No questions."
