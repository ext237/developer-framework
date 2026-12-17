# Requirements document (REQ)

**Goal:** a developer or an agent knows exactly what to build, and why, without a decision of their own.

Copy [../assets/REQ-template.md](../assets/REQ-template.md) to start.

## Rules

1. Start with the goal: the outcome for the user, and why it matters. One to three sentences.
2. State the scope: what is included and what is not.
3. Write each requirement in the form and with the checks in the `asd-ste100` skill's `references/requirements.md`.
4. Give each requirement an ID: `**JAMES-001-R01**`. Put the ID at the start of the line.
5. Tag a requirement `[security]` when it involves permissions, input, personal data, files, secrets, or external services.
6. Write accessibility needs as requirements, such as "All controls must work with a keyboard only."
7. List dependencies: other features, services, or decisions this feature needs. Link to them.
8. Put each unresolved question in **Open items**, with an ID: `JAMES-001-O01`. Give its options, your recommendation, and the decision. A REQ with open items stays Draft.
9. When a person decides an open item, record the decision and the name. Update the requirements. Add `[closed]` after the item ID.
10. Write "None." under **Open items** when there are no questions.
11. Do not describe the implementation unless it is a real constraint. Say what, not how.
12. Keep examples separate from requirements, and label them as examples.
13. Write the `**Goals:**` line: the goal or constraint IDs from `docs/project/PROJECT.md` that the feature serves. Maintenance work traces to the constraint that it keeps true. When no goal or constraint fits, add an open item. Do not invent a goal.

## Change an approved REQ

1. Add a new requirement with the next unused number. Do not reuse a number.
2. To remove a requirement, add `[retired]` after its ID. Keep its text.
3. To change a requirement, retire the old one and add a new one, unless the change only fixes wording.
4. Record each change in the **Changes** table, with the date and the reason.
5. Update the QA and SEC cases that cover the changed requirements.
