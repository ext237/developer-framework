# Controlled Technical Writing Standard

**Scope:** All human-readable text added to this Git repository.

Use ASD-STE100 Simplified Technical English, Issue 9, as the writing standard.
This includes instructions, requirements, code comments, reviews, test cases, help text, and issue descriptions.

Use the full standard as far as the task and available review tools permit.
Do not claim formal ASD-STE100 compliance without a complete check of the official rules and dictionary.

**Official source:** https://www.asd-ste100.org/STE_downloads.html

## Word selection

1. Use an approved word with its approved meaning and part of speech.
2. Use one term for one concept.
3. Use a short technical name when ordinary words cannot give the correct meaning.
4. Add project technical names to `docs/standards/TECHNICAL_TERMS.md`.
5. Define each new technical term before its first use.
6. Keep exact API names, filenames, error codes, schema names, and security requirements.
7. Do not use an idiom or an unnecessary synonym.
8. Do not use an em dash.
9. Use American English spelling.

The official dictionary is not included in this repository.
Do not copy the official dictionary without permission.

## Sentences and procedures

1. Use no more than 20 words in a procedural sentence.
2. Use no more than 25 words in a descriptive sentence.
3. Give only one instruction in each procedural sentence.
4. Use an active verb and name the actor when the actor is necessary.
5. Keep the subject close to its verb.
6. Use the same name for a component in all related documents.
7. Avoid unclear references such as "it", "this", and "they".
8. Give each procedure a clear start condition.
9. Put procedural steps in the order of execution.
10. State the result that the user or agent must observe.
11. State the failure result when failure changes the next action.

Do not remove a required security condition to make a sentence shorter.
Split a complex requirement into separate statements without changing its meaning.

## Markdown structure

1. Use one document title.
2. Use headings in a logical order.
3. Give each link a descriptive name.
4. Give each applicable image an accurate text alternative.
5. Define each table column.
6. Use code blocks for commands and literal program text.
7. Give each approved requirement a stable ID when the project uses requirement IDs.
8. Separate approved requirements from examples and proposals.

## Writing review before Git publication

1. Read the current official ASD-STE100 rules and dictionary.
2. Do a check of each changed document with `python3 tools/check_documentation.py`.
3. Do a manual check of word choice, sentence structure, grammar, and technical terms.
4. Compare all requirements with their approved source documents.
5. Confirm that error cases, permissions, and exceptions did not change.
6. Record the reviewer and the result in the PR.
7. Block acceptance when a required writing check fails.

The script checks sentence length, punctuation, heading structure, and selected unclear terms.
Use `--json` when an agent needs machine-readable results.
These checks cannot validate the official dictionary or full grammar.

The script checks only selected mechanical rules.
The script cannot confirm full ASD-STE100 conformance.
The independent reviewer must confirm the meaning of the text.

Use the approved document format for each new specification or procedure.
Use `docs/standards/TECHNICAL_TERMS.md` for project terminology.

## File references and document locations

1. Use the repository's canonical path for every referenced file.
2. Update links when an approved file move changes its location.
3. Use the exact spelling and case of filenames in examples and commands.
4. Keep user-facing documents in the approved `docs/` owner.
5. Keep the root `README.md` focused on human project use.
6. Keep agent task instructions in `AGENTS.md` and the approved agent documents.
7. Do not create competing `documentation/`, `doc/`, and `docs/` directories.
8. Use the selected technology guide to document each new file's location and owner.
