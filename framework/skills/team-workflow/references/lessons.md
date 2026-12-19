# Lessons for the framework

**Goal:** when a framework file lets a defect occur, the framework gets the fix, so that each project gets it.

A lesson records why the instructions let a problem occur. A defect record is about the code. A rule for this project only goes in the **Lessons** section of `AGENTS.md`. A lesson is about a framework file: a skill, an agent file, or a template.

## When to write a lesson

Write a lesson for each of these:

- A Blocking or Major finding.
- A defect with a **Missed by** value that is not "None". The `defects` skill has the field.
- A finding that was false.

Do not write a lesson for a Minor or an Advisory finding.

## Stage

Give the first stage where the problem started. A defect that the review found is a success of the review. Give the stage where the defect started.

| Stage | Use when |
| --- | --- |
| **Specification** | The code agrees with the feature spec, QA, SEC, UX, or task file. But that file is wrong, not complete, unclear, in conflict with itself, or cannot be tested. |
| **Build** | The specification is correct and clear, but the result of the developer is wrong. |
| **Review** | A reviewer missed a real defect that a later stage found, or reported a finding that is false. |

## Cause

Give one cause for the instructions of that stage. The cause sets the type of change.

| Cause | Meaning | Type of change |
| --- | --- | --- |
| **Missing rule** | No instruction covers the problem. | Add a rule. Remove or merge other text when you can. |
| **Not loaded** | A rule exists, but its file did not load. | Change the skill `description`, or the "Read more only when needed" table. Do not add text. |
| **Ignored rule** | The rule loaded, but the agent did not obey it. | Do not add a second copy. Make the rule easier to see, make the file shorter, or add a check. |
| **Unclear rule** | The agent obeyed a different meaning of the rule. | Write the rule again, or add one short example. |
| **Wrong rule** | The rule caused the problem. | Change or remove the rule. A change to a control needs the framework owner's approval. |
| **Missing input** | The agent did not have necessary information, such as an owner decision that nobody asked for. | Ask for the information earlier: in setup, in a specification skill, or in the handoff. |
| **Needs a check** | An instruction is not a good control for this problem. | Add a hook, a linter rule, a script check, or a test. |
| **No change needed** | The instructions and the specification were correct. The agent made an error, and the normal review found it. | Record the lesson. Never send it. |

## Who writes the lesson

1. The reviewer suggests the stage and the cause for each Blocking and Major finding. The `code-review` skill's `references/findings.md` has the format.
2. The agent that fixed the problem confirms the stage and the cause, because the fix shows the real cause. It writes the lesson fields in its hand-back, while it has the full context. For a false finding or a missed defect, the agent that confirms it writes the fields.
3. At the end of the task, the coordinator copies each lesson to `docs/project/lessons.md`, and does the steps in "Repeats". Use [../assets/lessons-template.md](../assets/lessons-template.md) for a new register. Replace `JAMES` with the project code, and remove the example entry.
4. The coordinator lists each lesson that it recorded or sent in the report to the owner. The owner is told, but not asked.

## Key

The key finds lessons to compare with a new occurrence. It has 4 fixed parts:

```text
<stage> / <cause> / <framework file> / <section heading>
Build / Ignored rule / framework/skills/php/references/security.md / Input
```

1. Give the framework file by its path in the framework repository. For an installed skill, replace `.agents/skills/` with `framework/skills/`. Agent files are `framework/agents/<role>/AGENT.md`. The `AGENTS.md` template is `setup/templates/AGENTS-template.md`.
2. Copy the section heading exactly from the file. Do not add a topic in your own words. Two agents use different words for the same problem.

## Repeats

1. Search the index of `docs/project/lessons.md` for the same key. Read the matching entries and any related entries.
2. Compare the framework cause and the change that prevents the problem. When both agree, use one lesson. Different inputs, files, or tasks can expose the same problem.
3. When the cause or the fix differs, write a separate entry. Link related entries. When the match is uncertain, record the evidence and link the possible match. Count it as a repeat only after you confirm the match.
4. Add one **Occurrences** line for each independent failure. Failures can occur in different files during one run, or during different runs. Count multiple messages from one failure as one occurrence. Keep one occurrence when a later review finds the same failure.
5. When you confirm a second occurrence, set the status to **Repeated**. Keep **Sent** when the lesson is already upstream. Revise its patch or evaluation case when the new evidence changes the proposed fix or how to verify it.
6. A lesson with the cause **Wrong rule** or a Blocking security finding is **Repeated** on its first occurrence. Record the actual number of occurrences in all cases.

## Lesson fields

The framework maintainer has no access to the project. From the lesson alone, a reader must decide if the problem is real, if the patch is correct, and how to test it.

| Field | Content |
| --- | --- |
| Title | `Lesson: ` and the key. |
| What occurred | The expected behavior, the observed behavior, and the framework rule that caused the difference. For **Not loaded** and **Ignored rule**, give the evidence that shows if the skill loaded. |
| Occurrences | One line per independent failure. Give the date or run, the context, and the result. Keep the source reference in the local register. |
| Framework version | The `installed.commit` value in `.agents/setup.json`. Give a different version on an occurrence line only when it changed. |
| Patch | A unified diff with framework repository paths, such as `a/framework/skills/php/references/security.md`. |
| Reason | Why the patch prevents the problem. If the patch adds substantial text, explain why the text is necessary. |
| Evaluation case | The smallest setup and request that reproduced the failure, the observed result, and the expected result after the fix. |

1. Keep a link or reference to the finding, decision, or check on each local occurrence line. Keep a short excerpt when the source can disappear.
2. Use general words in the report you send. Keep project code, project names, client names, project paths, project URLs, personal data, and secrets out of it.
3. For a **Specification** lesson, keep the project item ID in the local **Project item** line.

## Draft the patch

1. Load the `asd-ste100` skill before you write the patch. Apply its rules to each instruction you add or revise, including instructions in templates and examples.
2. Check the new or revised text with the writing checker before you send the lesson. Use the profile that the skill specifies. Review the text for meaning as well.
3. Never change an installed framework file in the project. Prepare the patch separately. The fix goes to the framework.
4. When the evidence cannot support a patch, mark **Patch** as pending in the local register. Keep the evidence. Complete the patch when new evidence gives the missing information.

## Send a lesson

When the **Framework lessons** line in `AGENTS.md` permits sending, send each complete **Repeated** lesson. Report new occurrences of **Sent** lessons in their open issues. Follow the separate procedure for security lessons. Never send a lesson with the cause **No change needed**, a pending patch, or a missing field.

1. The framework repository is the `source` value in the `metadata` of an installed `SKILL.md`. Never use the project repository or the project's defect tracker.
2. Write the lesson fields to `.agents/lessons-outbox/<lesson ID>.md`. Put the title on the first line, as `# Lesson: <key>`.
3. Run the check on the file. Use the path of the installed skill:

    ```sh
    python3 -I .agents/skills/team-workflow/scripts/check_lesson.py .agents/lessons-outbox/<lesson ID>.md
    ```

    When the check fails, do not send the lesson. Keep the file, and tell the owner each problem.

4. For a security lesson, go to "Security lessons".
5. Search for an open lesson with the same key:

    ```sh
    gh issue list --repo <owner/repo> --state open --search "in:title \"Lesson: <key>\""
    ```

6. Compare the cause and the fix in matching issues. When an open issue has the same problem, read its comments. Post only evidence from the checked report that the issue does not have. Include the changed patch or evaluation case when the new evidence changes it. Use `gh issue comment <number> --repo <owner/repo> --body-file <file>`.
7. Otherwise, create the issue: `gh issue create --repo <owner/repo> --title "Lesson: <key>" --body-file <file>`.
8. When `gh` gives an error, keep the file in the outbox. Tell the owner why the lesson was not sent.
9. When the lesson is sent, delete the outbox file. Set the status to **Sent**, and write the link in the register.

## Security lessons

A security lesson comes from a finding in the Security area. A lesson for the `security-review` skill, the `security` agent, or a `references/security.md` file is also a security lesson.

1. Send a security lesson only after the fix is released in the project.
2. Never send it as an issue. A public issue shows the reporter's account and the date. An attacker can connect them to the reporter's websites.
3. Send it as a private vulnerability report:

    ```sh
    gh api repos/<owner>/<repo>/security-advisories/reports -f summary="Lesson: <key>" -F description=@<file>
    ```

4. When the lesson is already **Sent**, keep later occurrences in the local register. The public comment procedure does not apply. The framework owner merges duplicate private reports.
5. When the API gives an error, keep the file in the outbox, and tell the owner.

## Register statuses

| Status | Meaning |
| --- | --- |
| **Logged** | The lesson occurred one time. |
| **Repeated** | The same problem occurred again, or a first occurrence qualified under "Repeats". |
| **Sent** | The lesson is in the framework repository. Keep its link and continue to record occurrences. |
