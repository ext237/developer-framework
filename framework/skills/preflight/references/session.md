# Session preflight

**Goal:** the agent works in the right place, with the right tools, and does not lose or mix up changes.

## Checks

| Check | Status | What to do |
| --- | --- | --- |
| A required tool is MISSING | Fail | Stop the work that needs it. Ask the owner, as in [setup.md](setup.md). |
| A recommended tool is MISSING | Report | Continue. Say which checks cannot run without it. |
| NOT CHECKED | Report | The check did not answer. Say so. Do not treat the tool as ready. |
| Branch is not the expected branch | Fail | Do not change branches yourself when there are uncommitted changes. Ask the owner. |
| Uncommitted changes | Warn | Find out whose changes they are before you start. Do not commit or discard changes that are not yours. |
| Names that differ only in case | Fail | Two files, such as `Readme.md` and `README.md`, become one file on macOS and Windows. Ask the owner which name to keep. |
| Names that Windows rejects | Warn | Names with `< > : " \| ? * \`, a final space or dot, or names such as `CON` and `NUL`. Rename them when the project runs on Windows. |
| A required path is missing | Fail | The project setup is not complete, or the path changed. Ask the owner. |

## Rules

1. Run the session check before the first change of the session, and before a test run or a review.
2. Pass the task's branch with `--branch`, and its required files with `--require-path`.
3. The script does not run the project's build, lint, or tests. The technology skills name those commands. Run them as part of the work.
4. Report the checks that failed or did not run in the first message to the owner.
