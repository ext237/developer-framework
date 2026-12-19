# Reviewing feature documents

**Goal:** confirm that people and agents can find each feature's documents and that each requirement is tested.

This review checks the document system: names, places, status, and traceability.
For the quality of the writing, use the `asd-ste100` skill's `references/review.md`.
Do both when the author asks for a full documentation review.

## Procedure

1. Run `scripts/check_feature_docs.py docs`. Record the result.
2. Read `docs/README.md`. Confirm that it states the project code and lists each feature with its status.
3. Confirm that the project's `AGENTS.md` tells agents where the feature documents are.
4. For each feature, read the feature spec, then the QA, SEC, and UX documents.
5. Check the items in the table below. For feature scope, use the [feature boundary guidance](feature-spec.md#feature-boundary).
6. Report the findings with the `asd-ste100` review format: wording findings with one fix, and meaning findings with options.
7. Do not change a document status during the review.

## Checks

| Check | Finding when |
| --- | --- |
| Findable | A feature document is outside its feature folder, or the index does not list the feature. |
| Named | A folder or file name does not follow the naming rules in `SKILL.md`. |
| Status | A document other than the DEFECTS file has no status, or a document is Approved while its feature spec is Draft. |
| Approval | An Approved or Done document has no name and date on its `**Approved by:**` line. |
| Sources | The feature spec has no `**Sources:**` line, or the line links to nothing. |
| Exclusions | The SEC document skips an area from the "Cases to consider" table and does not list it in **Not tested**. |
| Goal | The feature spec does not start with a goal that states an outcome and a reason. |
| Scope | The feature spec has no "not included" list, or an item in it has no reason. |
| Digest | The digest does not agree with the requirements. |
| Clarity | The **Clarity check:** line of an Approved feature spec is not `<reader>, <date>.` |
| Forms | A requirement does not use one of the five forms in the `asd-ste100` skill's `references/requirements.md`. |
| Actors and data | A requirement uses a role or a field that is not in **Actors** or **Data**. |
| Related | A **Related** link is broken, or a related document is treated as work for this feature. |
| Design | A design trigger in `references/design.md` applies, but the feature has no DESIGN document. Check any **Design:** reason against the triggers. |
| Traced | A requirement has no QA case, or a `[security]` requirement has no SEC case. For a linked permission, confirm that the interface and security requirements refer to the same role and action. |
| Source coverage | A source rule is missing or weaker in the requirements, with no documented scope reason. |
| Valid links | A case covers a requirement that does not exist or is retired. |
| Tagged | A requirement involves permissions, input, personal data, files, or secrets but has no `[security]` tag. |
| Testable | A QA or SEC case has no measurable expected result. |
| Accessible | The feature has screens, but no requirement covers keyboard use, names, or zoom. |
| Open items | A feature spec with open items has a status other than Draft. |
| Copies | The same rule or requirement is stated in two documents. One must link to the other. |

The checker finds the naming, status, and traceability problems. The other checks need a reader.
