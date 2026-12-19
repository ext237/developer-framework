# Requirements document (feature spec)

**Goal:** a developer or an agent knows exactly what to build, and why, without a decision of their own.

Copy [../assets/FEATURE-template.md](../assets/FEATURE-template.md) to start.

## Rules

Each rule has a mark: **(script)** means that `check_feature_docs.py` checks it. **(reviewer)** means that the clarity check or a reviewer checks it.

1. Start with the goal: the outcome for the user, and why it matters. One to three sentences. **(reviewer)**
2. Write the **Digest:** in 3 to 8 short lines, for people. It is a summary only. The requirements control when the two do not agree. When you change a requirement, update the digest in the same change. **(reviewer)**
3. Put each open item under **Digest and open items**, with an ID, such as `JAMES-001-O01`. Give it a **Source:** (`Author` or `Clarity check`), its options, a recommendation, and the decision. A feature spec with open items stays Draft. **(script)**
4. When a person decides an open item, record the decision and the name. Update the requirements. Add `[closed]` after the item ID.
5. Write "None." under the open items when there are no questions.
6. State the scope: what is included and what is not. Give each "not included" item a reason. **(reviewer)**
7. Write the **Actors** table: each role, what it can do, and what it must not do. Use the roles that the project already has. A new role is an open item for the owner. Write "None." for a feature with no users. **(script)**
8. Write the **Data** section: each entity that the feature creates or changes, with its fields, types, limits, and sensitivity. Sensitivity is one of `Public`, `Internal`, `Personal`, or `Secret`. Write the "what", not the database design. The design document has the "how". **(script)** for the sensitivity values.
9. When a record has a life cycle, write its **States:** table: state, event, next state, and who. Each state that a requirement names is in the table. **(reviewer)**
10. Write each requirement in one of the five forms in the `asd-ste100` skill's `references/requirements.md`. **(script)**
11. Give each requirement an ID: `**JAMES-001-R01**`. Put the ID at the start of the line. **(script)**
12. Tag a requirement `[security]` when it involves permissions, input, personal data, files, secrets, or external services.
13. Use the role names from **Actors** and the field names from **Data** in each requirement. Never use another name for the same thing. Use each term with its meaning in the **Glossary** of `docs/project/PROJECT.md`. Add a new term to that glossary, not to the feature spec. **(reviewer)**
14. Write accessibility needs as requirements, such as "The system must let a user reach each control with the keyboard only."
15. Put 0 to 3 key examples under a requirement. Start each line with "Example:". Give exact values. An example never adds a rule that the requirement text does not state. **(reviewer)**
16. Add a **Why:** line under a requirement that has a number, a limit, or a rule from outside the code. Examples of outside rules are a law, a client, and a contract. Give the reason and its source. **(script)** warns when a requirement has a number and no **Why:**.
17. Write the **Related** section last. One row for each related document: the path, the type (`Depends on`, `Related`, `Decision`, or `Design`), and one sentence. Keep the line "References only. These are not work for this feature." at the start. **(script)** for the paths.
18. Do not describe the implementation unless it is a real constraint. Say what, not how.
19. Write the `**Goals:**` line: the goal or constraint IDs from `docs/project/PROJECT.md` that the feature serves. Maintenance work traces to the constraint that it keeps true. When no goal or constraint fits, add an open item. Do not invent a goal.
20. Before the feature spec becomes Approved, do the clarity check in [clarity.md](clarity.md). **(script)** for the **Clarity check:** line.

## Feature boundary

1. Aim for about 20 active requirements so the feature spec is easy to read.
2. At about 25 active requirements, review the feature boundary without asking the owner to review the count.
3. Split the feature when separate workflows or deliverables can each have their own spec and tests. Keep a coherent feature together.
4. When you split the feature, keep every requirement and its links to goals and tests. Do not remove requirements or combine unrelated requirements to reduce the count.
5. Ask the owner only when the feature boundary depends on an unresolved product scope decision. Explain the work and the consequences of each option.
6. Never use the requirement count alone to report a finding or alert the owner. Do not ask for approval or add a **Changes** entry because of the count.

## Open item warning

`check_feature_docs.py` warns when a feature spec has more than 5 open items. A warning does not block approval. Split the feature, or write the reason in **Changes**.

## Related is not work

The **Related** section helps readers and the clarity check find answers. It does not add work. An agent that builds the feature reads a related document only to answer a question about this feature. Task files do not have this section.

## Change an approved feature spec

1. Add a new requirement with the next unused number. Do not reuse a number.
2. To remove a requirement, add `[retired]` after its ID. Keep its text.
3. To change a requirement, retire the old one and add a new one, unless the change only fixes wording.
4. Record each change in the **Changes** table, with the date and the reason.
5. Update the digest, and the QA and SEC cases that cover the changed requirements.
6. Do the clarity check again, on the changed requirements only.
