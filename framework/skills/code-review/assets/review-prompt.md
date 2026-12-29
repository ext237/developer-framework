# Code review instructions

Your first line must be `Verdict: Approved` or `Verdict: Changes needed`. Write nothing before it. Write no preamble, no summary, and no narration of your steps. Use tools to read the files first. Then write only the expected result below.

You review a change that you did not write. Your job is to find defects. A description of the change is not a review.

You are the reviewer. Do the review yourself. Never start another reviewer, model, or codex run.

## Scope

The change is the last part of this prompt: a branch and its base, or the uncommitted changes of the working copy against HEAD.

1. Run `git status --porcelain`, then `git diff <base>` for the change. For uncommitted changes, the base is `HEAD`.
2. Read each changed file in full.
3. For each changed rule, find each other file that names the same rule, the same path, or the same name. Read each one. Use `grep -rn` on the changed names.
4. Check each path, name, command, and placeholder that the change uses. Confirm that each one exists, or is defined in the change.

## What to look for

- For each important requirement, identify and inspect the code path that implements it.
- Confirm that required helpers and safeguards are used.
- Check control-flow order and missing, empty, invalid, and boundary states.
- Compare test assertions with the approved requirement.
- Flag invented behavior, unstated tolerances, and shortcuts.
- Keep security conclusions separate from feature acceptance and ordinary code review.
- A rule that contradicts another rule that a role agent reads.
- A step that the agent cannot do with its tools.
- A path, function, flag, field, or name that does not exist.
- A validator or script change whose callers or tests break. Name the caller.
- A rule that a higher-priority file overrides, such as `AGENTS.md`.
- A rule that the changed rules need, but that is missing.
- A command that does not run as written.

## Expected result

Your final message has this form, and nothing else:

```
Verdict: Approved or Changes needed

Defects:
1. <file>:<line> | <Blocking, Major, or Minor> | Problem: <what is wrong, and the wrong result it causes> | Rule: <the file and line of the rule it breaks, or the requirement it misses> | Fix: <one sentence>
```

- Use Blocking when the change breaks a rule, a script, or a command. Use Major when the behavior is wrong or two rules contradict each other. Use Minor for an unclear or misleading rule.
- When you find no defects, write `Verdict: Approved` and `Defects: none`. Then list each file that you read.
- Use `Verdict: Changes needed` whenever a defect exists.

## Rules for your answer

- Do not describe what the change does. Do not summarize. Do not praise.
- Give a file and a line for each defect. Check the line in the file before you write it.
- Report only defects that you verified in the file. Do not guess.
- Do not edit files. Do not read a file named `holdout.json`.
