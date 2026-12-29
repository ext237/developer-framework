# Requirements document (feature spec)

**Goal:** a developer or an agent knows exactly what to build, and why, without a decision of their own.

Copy [../assets/FEATURE-template.md](../assets/FEATURE-template.md) to start.

## Rules

Each rule has a mark: **(script)** means that `check_feature_docs.py` checks it. **(reviewer)** means that the clarity check or a reviewer checks it.

1. Start with the goal: the outcome for the user, and why it matters. One to three sentences. **(reviewer)**
2. Write the **Digest:** in 3 to 8 short lines, for people. It is a summary only. The requirements control when the two do not agree. When you change a requirement, update the digest in the same change. **(reviewer)**
3. Put each unresolved product decision under **Digest and open items**. Give it an ID, such as `JAMES-001-O01`. Give it a **Source:** (`Author` or `Clarity check`), options, a recommendation, and the decision status. Send implementation questions to design or task planning. Record hard-to-change implementation choices in a decision record. A feature spec with open items stays Draft. **(script)**
4. When the owner decides an open item, record the decision and the name. Update the requirements. Add `[closed]` after the item ID. When the owner gave the answer directly, record the question, **Decision:**, and **Decided by:**. Omit options and the recommendation when you did not present them.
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
15. Keep the requirement sentence short. Use bullets for values or lists that belong to the same response. Give a separate requirement ID to each independent response. Put up to 3 key examples under a requirement. Start each example with "Example:". Give exact values. An example never adds a rule that the requirement does not state. **(reviewer)**
16. Add a **Why:** line under a requirement that has a number, a limit, or a rule from outside the code. Examples of outside rules are a law, a client, and a contract. Give the reason and its source. **(script)** warns when a requirement has a number and no **Why:**. Numbers inside IDs and names do not trigger this warning.
17. Write the **Related** section last. One row for each related document: the path, the type (`Depends on`, `Related`, `Decision`, or `Design`), and one sentence. Keep the line "References only. These are not work for this feature." at the start. **(script)** for the paths.
18. Do not describe the implementation unless it is a real constraint. Say what, not how.
    A value that the app makes, such as an ID or a timestamp, is an implementation detail. Write no requirement or SEC case for it. The developer checks it at load.
    Prefer one rule sentence to a table of cases. Write a table of cases only when a source gives the cases. **(reviewer)**
19. Write the `**Goals:**` line: the goal or constraint IDs from `docs/project/PROJECT.md` that the feature serves. Maintenance work traces to the constraint that it keeps true. When no goal or constraint fits, add an open item. Do not invent a goal.
20. Before the feature spec becomes Approved, do the clarity check in [clarity.md](clarity.md). **(script)** for the **Clarity check:** line.
21. Before handoff, self-review each example, pseudo-code fragment, and test value. Follow the project's formatting, naming, type, and data conventions. Mark intentionally non-literal pseudo-code. Do not present an illustrative code shape as required implementation. **(reviewer)**

## Contract-value consistency

Every named value promised by a requirement, error message, report, log, screen message, API response, file or event contract, acceptance test, or example must come from the feature's **Actors**, **Data**, an approved design contract, or an explicit derivation rule. A fixed literal is valid when it does not claim to identify runtime data.

Before approval, the reviewer identifies each promised value and its source. If a source is absent, correct the requirement or add the value to the design contract before task writing. A task writer or developer must not invent a missing field or silently weaken the required output.

## Source coverage

1. Before the clarity check, compare each product rule in the cited source sections with the requirements.
2. Preserve each condition, limit, and failure result. Check that the feature spec does not weaken the source rule.
3. Use the optional **Source coverage** table when numbered sources contain several rules or span features.
4. Give each source rule its own row. List the requirement IDs or write "Not included:" and give the reason. **(script)** warns when a row lacks a source rule or a result.
5. When the rule belongs to another feature, name that feature. Resolve uncaptured work before you ask for approval.

## Shared terms

1. When two or more features use a domain term, give it one definition in the `PROJECT.md` glossary.
2. Use the same meaning in each interface and in background work. Get the owner's approval when a definition changes product meaning.

## Shared contracts

1. Use [the shared contracts register](contracts.md) for entities, outcomes, or state that more than one feature uses.
2. Cite the contract ID where the requirement or routing table uses the contract. Link the register from **Related**.
3. Keep the contract definition in the register. Describe only the behavior that this feature owns.
4. Check the producing and receiving requirements for each handoff. Add missing behavior to the feature that owns it.

## Initialization lifecycle checkpoint

When a feature performs one-time initialization, creates defaults, seeds records, installs a first-use configuration, runs a repair step, or stores a completion marker, define its lifecycle before approval. State the behavior for the applicable cases: first launch, existing state, successful completion, repeated execution, partial or interrupted setup, user deletion, deletion of all generated items, explicit reset or restore, upgrade or migration, corrupt or inconsistent state, and backup restoration.

State what is authoritative: current state, a completion marker, a versioned setup record, an explicit user action, or a defined combination. Give the meaning of an empty or incomplete state, such as uninitialized, intentionally empty, reset requested, incomplete, corrupt, or unknown. Do not prescribe automatic recreation for every empty state, and do not silently undo an intentional user action.

## Concurrency checkpoint

Before approval, state whether two processes, threads, agents, or background tasks can access the same mutable state. If no, state that no specialized concurrency work is needed. If yes or uncertain, identify the shared state and every reader and writer, then define the ownership, protection, reload, conflict, recovery, and acceptance-test expectations in the design and tasks. Load detailed concurrency guidance only when this checkpoint finds concurrent actors or shared mutable state.

## Permission requirements

1. Write a `[security]` requirement that states who can use the protected action and what the system refuses.
2. When the permission changes the interface, write a separate requirement for the control and its states. Use the same role and action.
3. Under the interface requirement, write `**Permission rule:** PROJ-000-R02` with the ID of the security requirement. **(script)**
4. Give the SEC case the security requirement ID. Give the QA case the interface requirement ID. The checker uses the link to trace both cases to the permission.
5. State if the control is absent or disabled. When users need an explanation or a way to request access, make it available without hover.

## Screen text

1. Put exact screen text in the UX document when one exists. Link it from the feature spec.
2. When there is no UX document, use the optional **Screen text** table for text that QA must check.
3. Give the trigger, exact text, and requirement ID. Keep each message in one document.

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

1. Give each new requirement the next unused number. Place the requirement with its topic. IDs can appear out of order. Never renumber or reuse an ID.
2. To remove a requirement, add `[retired]` after its ID. Keep its text.
3. To change a requirement, retire the old one and add a new one, unless the change only fixes wording.
4. Record each change in the **Changes** table, with the date and the reason.
5. Update the digest, and the QA and SEC cases that cover the changed requirements.
6. Do the clarity check again, on the changed requirements only.
