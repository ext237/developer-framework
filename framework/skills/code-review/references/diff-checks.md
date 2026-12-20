# Diff checks

**Goal:** a script finds the mechanical problems in a change. The reviewer reads the script output and does not look for these problems by hand.

The script is [../scripts/check_diff.py](../scripts/check_diff.py). It reads only the lines that the change adds.

## Run the script

| Task | Command |
| --- | --- |
| Review the commits on a branch | `python3 -I .agents/skills/code-review/scripts/check_diff.py --base main` |
| Include the changes that are not committed | Add `--worktree` |
| Read a saved diff | `python3 -I .agents/skills/code-review/scripts/check_diff.py --diff change.diff` |
| Check the full project for files in, and paths to, the framework folders | `python3 -I .agents/skills/code-review/scripts/check_framework_use.py` |

Exit codes: 0 = no FAIL results, 1 = one or more FAIL results, 2 = the script cannot read the diff.

CR14 and CR15 apply only in a project that setup installed: the project has `.agents/setup.json`.
`check_framework_use.py` reads the full project, not a diff. Run it on existing code and before a release. FU01 is a file in a framework folder that setup did not install. FU02 is a project file that names a framework path. Both are FAIL, with the same author rule as CR14.

## Results

| Level | Meaning | What the reviewer does |
| --- | --- | --- |
| **FAIL** | The change breaks a rule. | Report a finding. Use the file, the line, and the check ID as the rule. |
| **CHECK** | The change needs a decision that a script cannot make. | Find the approval or the reason. Report a finding only when it is missing. |

## Checks

| ID | Level | Finds | Author rule |
| --- | --- | --- | --- |
| CR01 | FAIL | A merge conflict marker | `code-design`, "Formatters and linters" |
| CR02 | FAIL | A linter suppression without a reason | `code-design`, "Formatters and linters" |
| CR03 | FAIL | A `TODO`, `FIXME`, or `HACK` without a task, defect, or issue ID | `code-design`, "Formatters and linters" |
| CR04 | FAIL | A debug statement, such as `debugger` or `var_dump()` | `code-design`, "Formatters and linters" |
| CR05 | FAIL | An error that is caught and ignored without a comment that says why | `code-design`, "Errors and failures" |
| CR06 | FAIL | A local path of one computer or one person. Test files can use the fixture prefix `/Users/test/` | `code-design`, "Files and folders" |
| CR07 | FAIL | A focused test, such as `test.only()`. The other tests do not run. | `code-design`, "Tests" |
| CR08 | CHECK | A skipped test | `code-design`, "Tests" |
| CR09 | FAIL | A fixed wait in a test, such as `sleep()` | `code-design`, "Tests" |
| CR10 | CHECK | A deleted test file, or fewer tests in a test file | `code-design`, "Tests" |
| CR11 | FAIL | A new generated file, build output, or log file | `code-design`, "Files and folders" |
| CR12 | FAIL | A new file with a catch-all name: `utils`, `helpers`, `common`, or `misc` | `code-design`, "Shared utility files" |
| CR13 | CHECK | A changed dependency file, such as `package.json` | The `dependencies` skill |
| CR14 | FAIL | A project file that names a path in a framework folder, such as `.agents/skills/` | `code-design`, "Files and folders" |
| CR15 | CHECK | A new file in a framework folder. Only setup adds files there. | `code-design`, "Files and folders" |
| CR16 | FAIL | A secret, such as an API key, a token, or a private key. The ignore patterns cannot turn off this check. Gitleaks is the full scan | `code-design`, "Secrets: hard rule" |

## Give a reason for a suppression

The script accepts each of these forms:

1. ` -- <reason>` after the suppression, on the same line: `// eslint-disable-next-line no-console -- the CLI prints its result`.
2. `Reason: <reason>` after the suppression, on the same line.
3. A comment that starts with `Reason:` on the line before the suppression. Use this form in Python: `# Reason: the plugin loader needs the import`.
4. A `Justification` value in a .NET or PowerShell `SuppressMessage` attribute.

## Ignore a path

A project can tell the script to ignore some paths, such as test data that must hold a local path.

1. Get the owner's approval. An ignored path is a weaker control.
2. Put the glob patterns in `.agents/check-diff.json`: `{"ignore": ["tests/fixtures/**"]}`.
3. A pattern without a `/` matches the file name in each folder.

## Limits

1. The script reads text patterns. It does not parse the code. A FAIL can be wrong in rare cases. When a FAIL is wrong, the reviewer writes the reason in the report and does not report a finding.
2. The script does not replace the formatter, the linter, or the tests. Run them as the technology skills say.
3. The script finds no defect in the logic. The reviewer looks for logic defects.
