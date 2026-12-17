# Decision records

**Goal:** a person who joins later knows what was decided, why, and which other options were rejected.

## When to write a record

Write a record for a choice that is hard to change later:

- A language, a framework, or a main library.
- A database, a storage method, or a data model that more than one feature uses.
- An external service or an API that the product depends on.
- A public contract: an API, a file format, or an extension point.
- A new component, or a new dependency between components.
- A change to authentication, authorization, or another security boundary.
- An exception to a framework rule, such as a technology skill rule.

Do not write a record for a choice that a single pull request can change back.

## Rules

1. Name the file with the project code, `ADR`, a 3-digit number, and a short description: `JAMES-ADR-004-use-redis-cache.md`.
2. Give each record a status: Proposed, Accepted, Rejected, or Replaced.
3. Write the problem first. Then give at least two options, with the gains and costs of each.
4. State the chosen option and the reason in a few sentences.
5. State the effect on security, performance, operations, and accessibility. Write "None" when there is no effect.
6. State how to go back, or why going back is not possible.
7. Link the requirements that the decision serves, and the tests that check it.
8. A person accepts the record. Write their name and the date on the `**Accepted by:**` line.
9. Never change an Accepted record, except to fix a link or a typing error.
10. To change a decision, write a new record. Set the old record's status to Replaced, and link to the new record.
11. Keep Rejected records. They show which options were already checked.
12. A record is never the only place that states a result. State the result in `architecture.md` or `docs/project/PROJECT.md`, and link to the record from that section.
13. Write the `**Stated in:**` line: a link to the file, then a comma, then the section heading in quotes. The decision template shows the format.
14. When a record becomes Accepted or Replaced, update the section that states the result, in the same change. Remove the links to a Replaced record from that section, and link to the new record.
15. `check_project_spec.py` in the `docs-features` skill checks the links in both directions. The reviewer checks that the section and the record mean the same thing.

## Sections

| Headings |
| --- |
| Problem, Options, Decision, Effects, Going back, Links |
