# Clarity check

**Goal:** find each question about a feature spec before it is Approved, while a gap costs only a sentence to fix. Models do not find their own gaps well, so a separate reader does this check.

## When

1. One time before a feature spec moves from Draft to Approved.
2. After a change to an Approved feature spec: read only the changed requirements.

## Steps

1. Start a separate agent, not the author of the feature spec, on a `t2` model.
2. Give it the feature spec, the UX document if one exists, and the `PROJECT.md` items that **Goals** names. Include the cited source sections. Include any shared contracts that the feature uses.
3. The reader reads the **Related** section first. It does not ask a question that a related document answers.
4. The reader reports incorrect or missing behavior and unresolved product decisions. Use the areas in the table below.
5. Compare the **Digest:** and the cited source rules with the requirements. Report differences and missing rules.
6. The author fixes findings that the current sources answer. Fix wording and traceability gaps without asking the owner.
    A fix that adds a requirement needs the owner's approval. Give the owner the list of new requirement IDs, and ask one time. A framework rule alone does not add a requirement.
7. Add an open item only when an unresolved product decision needs the owner. Give it **Source:** `Clarity check`, options, and a recommendation.
8. Send implementation questions to the feature design or task author. Use a spike task when the implementation needs research.
9. After you fix the findings and close the open items, write the reader and date on the `**Clarity check:**` line.
10. The feature spec stays Draft until each open item is closed.

## Areas

| Area | The reader asks |
| --- | --- |
| Scope | Is it clear what is in and what is out? Use the [feature boundary guidance](feature-spec.md#feature-boundary). |
| Actors | Is each role in the table? Does each permission requirement use a role from the table? |
| Data and states | Does each field have a type, limits, and sensitivity? Is each state in the state table? |
| Necessity | Does an owner sentence, a security control, or a data-loss risk need this requirement? If not, report it. The author deletes it, or leaves the choice to the developer. |
| Errors | Does each "When" requirement have its "If ..., then" partner, when the failure has a result that the user sees or an effect on data? |
| Limits | Does each number have a unit and a **Why:**? |
| Screen text | Is the exact text in the UX document or the feature spec where the wording matters? |
| Integrations | Does each outside service name what it sends and receives? Does each shared contract name both sides of the handoff? |
| Terms | Do shared domain terms agree with the glossary? Check named terms in bold or code spans. Skip paths and code identifiers. |
| Examples | Does an example show a rule that the requirement text does not state? |

## Reader prompt

> Read `<feature spec path>`. Read its **Related** section first. Read the cited sources and shared contracts. Do not write code.
> List gaps or differences in what the feature must do. Use the areas in `clarity.md`.
> Report each requirement that no owner sentence, security control, or data-loss risk needs. Do not propose a new requirement for a gap that the developer can decide.
> Cite the current source when it answers a finding. Do not ask the owner to repeat a decision.
> List each unresolved product decision separately. Do not ask how to build the feature.
> Compare the **Digest:** and cited source rules with the requirements. Report differences and omissions.
> Check shared terms against the glossary. Check that the feature contributes to each goal it names.
> When you have no findings, write "No findings."
