# Shared contracts

**Goal:** features that share an entity, outcome, or state use one definition and agree on who acts.

Create `docs/project/contracts.md` from [the template](../assets/contracts-template.md) when two or more features use a shared contract.
Start the register before you write the affected feature specs. Add entries when you discover a new contract during feature work.

## Rules

1. Give each contract a stable ID with the project code and `K`, such as `JAMES-K01`. Do not reuse IDs.
2. List the owner feature, the shared name or code, and the definition. Keep behavior within one feature in its feature spec.
3. For an entity, list the shared fields and what they mean. Keep implementation details in the DESIGN document.
4. For an outcome, name the producing and receiving features. State when the producer emits the code and what the consumer does.
5. For shared state or a lock, name the feature that owns it. State who can change it and when.
6. Cite the ID in each requirement or routing table that uses the contract. Link the register from **Related**.
7. During clarity review, compare both sides of each handoff. Resolve missing producers, consumers, or owners before you approve the affected features.
8. Update the contract and the affected features in the same change. Update the cases that test the change.

The feature checker warns about unknown contract IDs and incomplete register rows. The clarity reader checks that each shared outcome is registered.
