---
name: asd-ste100
description: Clear-writing rules based on ASD-STE100 Simplified Technical English. Use when writing or revising agent instructions, skills, AGENTS.md files, task handoffs, requirements, test procedures, acceptance criteria, source comments, or other technical documents for agents or people.
license: MIT
metadata:
  author: "Joe Lippeatt"
  copyright: "Copyright (c) 2026 Joe Lippeatt"
  source: "https://github.com/ext237/developer-framework"
  notice: "Keep the license and copyright notice in each copy of this skill."
---

# Simplified Technical English (ASD-STE100)

**Goal:** a reader, human or agent, does the right thing the first time, without guessing.
Guessing causes wrong decisions, rework, and technical debt.
Short sentences, a stated goal, and explicit instructions remove the need to guess.

## Choose the level

| You are writing | Apply |
| --- | --- |
| Agent instructions: skills, references, `AGENTS.md`, task handoffs, prompts | All rules below, plus [references/agent-instructions.md](references/agent-instructions.md). Run the checker with `--profile controlled`. |
| Requirements, specifications, test procedures, acceptance criteria | All rules below, plus [references/rules.md](references/rules.md) and [references/requirements.md](references/requirements.md). Run the checker with `--profile controlled`. |
| Source comments and doc comments | [references/comments.md](references/comments.md) |
| READMEs, PR descriptions, reviews, other prose | The core rules, without word limits. Run the checker with `--profile general`. |
| A review or test of a document, yours or someone else's | [references/review.md](references/review.md). For requirements, add [references/requirements.md](references/requirements.md). |

## Core rules

1. **State the goal first.** Say what the result must be, and why, before the steps.
2. **One instruction per sentence.** Split "Do A and B, then C" into separate steps.
3. **Keep sentences short.** Instructions: 20 words or fewer. Descriptions: 25 words or fewer.
4. **Use the imperative and active voice.** "Check the nonce." Not "The nonce should be checked."
5. **Put the condition before the action.** "If the cache is empty, rebuild it."
6. **Say exactly what to do.** Replace vague words ("handle", "appropriate", "properly", "as needed") with the specific action, value, or limit.
7. **Use "must" or a direct command for requirements.** Do not use "should", "may", or "might" for something that is required.
8. **Use one term for one concept.** Do not switch between synonyms for variety.
9. **Name the thing.** Replace "it", "this", or "that" when more than one item can match.
10. **State units, limits, and exceptions in full.** "Retry 3 times, 2 seconds apart." Not "retry a few times."
11. **Use common words.** No idioms, slang, humor, or em dashes.
12. **Keep exact identifiers unchanged:** code names, file names, commands, error text, URLs.

## Before and after

| Unclear | Clear |
| --- | --- |
| "Handle errors appropriately." | If the API returns 4xx, show the error message to the user. If it returns 5xx, retry once, then log the error. |
| "Make sure the data is validated before it's saved, and that permissions are checked." | Validate the input. Check that the user can edit the record. Then save the record. |
| "You should probably avoid large queries." | Limit each query to 500 rows. |
| "Update it when it changes." | When the price table changes, clear the price cache. |

## Revising existing text

Read [references/revising.md](references/revising.md) before you rewrite text written by someone else.
Never change the meaning, a condition, an exception, or a permission while you improve the wording.

## Terms

Use [references/technical-terms.md](references/technical-terms.md) for the approved meaning of common software terms.
Add a project term there when a document introduces one.

## Check the text

```sh
python3 -I .agents/skills/asd-ste100/scripts/check_writing.py --profile controlled <files-or-folders>
```

Run this checker on the files that you created or changed, before you hand back the work. Fix each failure in those files.
The checker measures sentence length, vague words, and Markdown structure.
It cannot judge meaning, vocabulary, or grammar. A person or a second agent must review those.
Exit 0 means no failures. Exit 1 means failures. Warnings need review but do not fail.

## Conformance

These rules are based on ASD-STE100 Issue 9. They are not the full standard.
Do not claim formal ASD-STE100 conformance. Formal conformance needs the official rules and dictionary.
Get the official specification from [asd-ste100.org](https://www.asd-ste100.org/).
