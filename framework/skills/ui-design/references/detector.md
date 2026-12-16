# Generic UI detector

Read this file before a merge of a change to interface code, when the project's `AGENTS.md` has a **Generic UI detector** line.

The detector is the `detect` command of the `unslop-anything` npm package. It reads source code and finds many patterns from [smells.md](smells.md), and some accessibility problems. It does not look at the screen.
Version 3.5.0 was checked: the `detect` command reads files only. It uses no network and starts no programs. It writes a file only for `--sarif <file>`.

## The owner's choice

The **Generic UI detector** line in `AGENTS.md` has one of three values:

| Value | What to do before a merge of interface code |
| --- | --- |
| Ask before each merge | Ask the owner: "Run the generic UI detector on this change?" Run it only when the owner says yes. |
| Run before each merge | Run it. Report the result with the other checks. |
| Not used | Do not run it, and do not ask. |

When the line is not there, do not run the detector. To change the value, ask the owner to edit `AGENTS.md`.

## Before the first run

1. Give the owner the dependency report from the `dependencies` skill. The owner approves one exact version.
2. Never run `unslop-anything` without the `detect` command. Without it, the package copies its own skill into the agent folders on the computer, and deletes older copies there. Its `hook` command adds a Claude Code hook.
3. Do not install its skill. The `ui-design` and `brand` skills hold this framework's rules. Two sets of rules give the agents different answers.

## Run

Use the approved version in each command. The examples use 3.5.0.

1. When the project has `package.json`, install the detector one time: `npm install --save-dev --save-exact --ignore-scripts unslop-anything@3.5.0`. Then run `npx --no-install unslop-anything detect <folders> --fail-on noticeable`.
2. When the project has no `package.json`, run `npx --yes unslop-anything@3.5.0 detect <folders> --fail-on noticeable`. This downloads the package to the npm cache, so the owner approves it first.
3. Give the folders that the change touched. Add `--platform mobile` or `--platform web` when the project is only one of them.

| Exit code | Result |
| --- | --- |
| 0 | PASS |
| 2 | FAIL. List each finding with its rule, file, and line. |
| 1 | NOT RUN. Give the error. |

## Findings

1. Fix each accessibility finding. Accessibility rules win over design choices.
2. Fix each other finding, or keep it with a reason from the brand brief or the task. Write the reason in the pull request.
3. Add an ignore rule to `.unslop-anything/config.json`, or an ignore comment in the code, only with the owner's approval. An ignore rule weakens a check.
4. With "Run before each merge", a FAIL stops the merge. Fix each finding, or get the owner to accept it.

## Limits

1. The detector reads code, so it misses problems that only show on the screen. Do the checks in [smells.md](smells.md) too.
2. A finding can be wrong. Check the code before you change it.
3. The detector does not replace the review or the accessibility tests.
