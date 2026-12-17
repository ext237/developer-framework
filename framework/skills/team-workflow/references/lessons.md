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

The key finds the same problem in a later lesson. It has 4 fixed parts:

```text
<stage> / <cause> / <framework file> / <section heading>
Build / Ignored rule / framework/skills/php/references/security.md / Input
```

1. Give the framework file by its path in the framework repository. For an installed skill, replace `.agents/skills/` with `framework/skills/`. Agent files are `framework/agents/<role>/AGENT.md`. The `AGENTS.md` template is `setup/templates/AGENTS-template.md`.
2. Copy the section heading exactly from the file. Do not add a topic in your own words. Two agents use different words for the same problem.

## Repeats

1. Search the index of `docs/project/lessons.md` for the same key.
2. When you find one, read that lesson. When it is the same problem, do not write a new entry. Add a line to its **Occurrences**, and set its status to **Repeated**. Compare the two patches, and keep the better one.
3. When it is a different problem with the same key, write a new entry.
4. Some new lessons are **Repeated** at once: the cause **Wrong rule**, and each Blocking security finding.

## Lesson fields

The framework maintainer has no access to the project. From the lesson alone, a reader must decide if the problem is real, if the patch is correct, and how to test it.

| Field | Content |
| --- | --- |
| Title | `Lesson: ` and the key. |
| What occurred | 2 to 4 sentences. For **Not loaded** and **Ignored rule**, say if the skill loaded, and how you know. |
| Occurrences | One line for each: the date, and what was different. |
| Framework version | The `installed.commit` value in `.agents/setup.json`. The installed files can be older than the framework. |
| Patch | A unified diff with framework repository paths, such as `a/framework/skills/php/references/security.md`. |
| Size | When the patch adds more text than it removes: why the file can carry the new text. Otherwise "Smaller" or "Same". |
| Reason | Why the patch prevents the problem. Use the stage and the cause. |
| Evaluation case | The request to the agent, the project state, and the expected result. |

1. Use general words in each field. No project code, project name, client name, project path, project URL, personal data, or secret.
2. For a **Specification** lesson, write the project item ID, such as `JAMES-001-R04`, in the **Project item** line of the register. It never goes in the lesson fields.
3. Never change a framework file in the project. The next setup replaces it. The fix goes to the framework.

## Send a lesson

Send each **Repeated** lesson, when the **Framework lessons** line in `AGENTS.md` says that agents send them. Never send a lesson with the cause **No change needed**, or a lesson with an empty field.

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

6. When an open issue has the same problem, add the occurrence as a comment. Say if the new occurrence agrees with the patch, or give a better patch: `gh issue comment <number> --repo <owner/repo> --body-file <file>`.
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

4. You cannot see other private reports, so do not search for a duplicate. The framework owner merges them.
5. When the API gives an error, keep the file in the outbox, and tell the owner.

## Register statuses

| Status | Meaning |
| --- | --- |
| **Logged** | The lesson occurred one time. |
| **Repeated** | The same problem occurred again, or a rule in "Repeats" step 4 applies. |
| **Sent** | The lesson is in the framework repository. Write the link. The framework issue records the decision. The project does not follow it. |
