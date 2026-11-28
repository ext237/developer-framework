# Controlled technical writing policy

**Scope:** Requirements, specifications, agent instructions, development task instructions, QA and security test procedures, and acceptance criteria.

Apply the [general writing standard](general-writing.md) to all text.
Use the mandatory `asd-ste100` skill to write, revise, or review controlled documents.
Follow [skill selection](skill-routing.md) before work begins.
The skill defines the detailed writing procedure and uses ASD-STE100 Issue 9.

Preserve the approved behavior, permissions, conditions, exceptions, and technical identifiers.
Give each instruction one action and an observable result.
Use the approved project templates and stable IDs.
Do not invent a requirement to remove ambiguity.
Record material unresolved requirements in Open Items.

Run the selected Markdown checker with `--profile controlled` on changed controlled documents.
Require independent review of vocabulary, grammar, source meaning, and coverage.
Do not claim formal ASD-STE100 conformance without the complete official rules and dictionary check.
The mechanical checker does not certify conformance.
Keep incomplete checks visible and apply the approved acceptance policy.

Ordinary code comments and general prose use the general standard.
Apply this controlled policy when a comment itself defines a mandatory procedure or acceptance criterion.
