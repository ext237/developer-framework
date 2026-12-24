# Maintenance of this repository

> **This folder is for work on this repository only.** It is not part of the framework. Setup never copies it into a project. Its rules and tests do not apply to projects that use the skills.

A project that uses the skills runs its own checks, with the tools from the skills that it installed.

The repository and framework test groups run each Python test file separately. The target is 5 minutes per file. The default limit is 15 minutes per file. Use `--python-test-timeout` for a shorter limit. The 5-minute target and 15-minute limit do not apply to other test types or to the full suite.

On Windows, the current runner cannot guarantee cleanup of a child after its parent exits. The Job Object fix is documented in the `definition-of-done` skill and is not implemented. Report unverified cleanup.

## Contents

| Path | Use |
| --- | --- |
| `scripts/run_checks.py` | Runs repository checks. Use `--repo`, `--framework`, or `--project` to select a group. Use `--fast` or `--browser` to select browser tests. Python test files run in separate processes. With `--csv`, they run in sequence and add rows to `test-times.csv`. |
| `scripts/project_pass.py` | Runs the checks that a project owner runs before a merge, in the local test project. It shows the time of each action. |
| `hooks/pre-commit` | The Git pre-commit hook for this repository. It runs the document check and the writing check on the staged Markdown files, and blocks the commit when one fails. Install it in each clone: `cp maintenance/hooks/pre-commit .git/hooks/pre-commit`. |
| `hooks/owner_gate.py` | The Claude Code owner-gate hook for this repository. It blocks a test, a check, a commit, a push, or a merge when the owner's newest message does not ask for it. `.claude/settings.json` starts it, so it needs no install. It writes only to `.claude/hooks/state/owner-gate/`. |
| `local-project/` | The local test project of `project_pass.py`. Git ignores it. Do not delete it. `base/` is built one time. Each run copies it to `work/`, and can change or break `work/`. |
| `scripts/timing.py` | Temporary, for issue #64. Writes `test-times.csv` in the root: the run, the group, the test or the action, finished, passed, the cost, and the time in seconds. |
| `scripts/check_skills.py` | Checks the format of each skill in `framework/skills/`. |
| `tests/repo/` | Tests of the tools of this repository: `check_skills.py`, `bundle_skills.py`, `token_review.py`, and `run_evals.py`. |
| `tests/framework/` | Tests of the scripts that setup copies into projects: the checkers, `preflight.py`, the hooks, `install.py`, `build_agents.py`, and the UI assets. A project gets the scripts, not these tests. |
| `package.json` | The Node.js packages that the JavaScript script tests and the UI component tests need: Playwright and axe-core. Install only after the owner approves: `cd maintenance && npm ci --ignore-scripts && npx playwright install chromium`. Without the packages, those tests fail with `MISSING DEPENDENCY`. |
| `scripts/run_evals.py` | Runs the evaluation cases in real Claude Code and Codex sessions. It checks that the correct skills load, and that each role agent stays inside its limits. |
| `test-project/` | The small project that `run_evals.py` copies to a temporary folder for each run. Never install the framework into this folder. |
| `evals/cases.json` | The evaluation cases: the request text, the skills that must load or must not load, and the files that select the case. Also the project files that the session must read, and the severity of a failure. |
| `evals/results.jsonl` | The history of evaluation results: one line for each case in each run. Commit this file. |
| `evals/holdout.json` | The held-out cases. The agent that writes a change never reads this file. [`lessons-manual.md`](lessons-manual.md) has the rules. |
| `evals/fixtures/` | The files of one sample job for a case with `add`. The runner copies them into the project for that case only. |
| `evals/checks/` | The result checks of the cases. They stay outside the test project, so that a session cannot read them. |
| [`lessons-manual.md`](lessons-manual.md) | The procedure for the lessons that projects send: triage, the change, and security lessons. |
| [`token-review.md`](token-review.md) | The procedure to find excess text in a change to the framework, and the open items of the current review. |
| `scripts/token_review.py` | Measures the framework text that agents load, and compares it to `token-baseline.tsv`. |
| [`REFERENCES.md`](REFERENCES.md) | The sources for the rules in the skills. Read it before you change a rule. |

## Change the framework

1. Change the framework only for an approved requirement, a defect, a technology update, or an approved improvement.
2. Read the current rule and the files near it first. Change an existing skill before you add a new skill, script, or test.
3. Check each technical fact against a source in `REFERENCES.md`, or add the source.
4. Edit the correct place:
    - setup steps, questions, and the skill catalog: `setup/`;
    - rules, templates, checkers, and tool lists: `framework/skills/`;
    - role agents: `framework/agents/`;
    - work on this repository: `maintenance/`.
5. In the same change, update the links, templates, tool commands, and tests that the change affects.
6. Get a review by a separate agent or person before the merge.

**Get the owner's written approval before you weaken or remove a control.** Controls are security rules, permissions, approval rules, accessibility rules, and required checks. Describe the current rule, the new rule, and the result. An agent cannot approve its own exception.

## Check a change

**Run checks only when the owner asks, and before a release.** Do not run them for each change, each pull request, or each merge. Issue #64 records the reason. To run all the checks: `python3 -I maintenance/scripts/run_checks.py`.
When the owner asks for a check, use the table below.

Run a check only when the change modified the files that the check covers, or modified the check itself.
Do not run a check again when no file that it covers changed after its last pass.
A missing or skipped check is NOT RUN, not a pass.

## Merge code reviews

When the owner requests a merge review of this repository, the code review runs on the `t0` runner by default. That runner is codex, with the model that `models.json` names. A frontier reviewer runs only when the owner asks. Do not generate a bundle of files or a diff for any reviewer. Codex gives the model the tools to read the repository and to run `git diff` itself.

1. Give the review only the branch and the base branch. Do not paste a diff, a file list, or file contents.
2. Run the review in its own working folder, such as a worktree of the branch.
3. Pass each credential that the review needs before `perl`, as `NAME="$NAME"`. Take the value from the owner's environment. Do not write a credential to a file or to the review output.
4. Run the command below from the working folder. It stops after 20 minutes.
5. Run `git status --porcelain` in the working folder. The output must be empty.
6. Check each finding against the file before you report it.
7. When codex does not answer, report the review as NOT RUN. Do not use a frontier model in its place unless the owner asks.

The review instructions come from `framework/skills/code-review/assets/review-prompt.md`. Send that file with each review. Do not write the prompt by hand. The output must start with `Verdict:`. Otherwise the review is NOT RUN.

```sh
perl -e 'alarm shift; exec @ARGV' 1200 codex exec -s read-only -m <t0 model from models.json> -c model_reasoning_effort="<t0 codex_effort from models.json>" --ephemeral -C . -o review-raw.md "Read framework/skills/code-review/assets/review-prompt.md and follow it. Review branch <branch> against base <base>. The task file is none." < /dev/null
```

| Change | Check |
| --- | --- |
| Any Markdown file | `python3 -I framework/skills/asd-ste100/scripts/check_writing.py <changed files>` |
| A skill's `SKILL.md` or folder | `python3 -I maintenance/scripts/check_skills.py` |
| A script in `framework/` or `setup/`, or its test file | That test file only, such as `python3 -I maintenance/tests/framework/test_check_tasks.py` |
| `setup/install.py`, `setup/catalog.json`, or `maintenance/test-project/` | `test_install.py` and `test_run_evals.py`. The evaluation runner builds its project with `install.py` |
| `maintenance/scripts/run_evals.py`, `maintenance/evals/cases.json`, or `maintenance/evals/holdout.json` | `test_run_evals.py` |
| A skill in `CHAT_SKILLS` in `maintenance/scripts/bundle_skills.py`, or that script | `python3 -I maintenance/scripts/bundle_skills.py`, then `test_bundle_skills.py`. Commit the changed files in `framework/chat-skills/` |
| A file in a `ui-*` skill's `assets/` folder, or the `css` skill's `tokens-template.css` or `base-template.css` | `python3 -I maintenance/tests/framework/test_ui_assets.py`. It checks each component in the light theme, the dark theme, and at 320 pixels. GitHub also runs it, in the "Browser tests" workflow, for each pull request that changes such a file |
| A new skill, or a file in `setup/` | `python3 -I maintenance/tests/framework/test_install.py`. Add each new skill to `setup/catalog.json` |
| A skill's `description`, or a file in `framework/agents/` | `python3 -I maintenance/scripts/run_evals.py --changed --dry-run`, then the run after the owner's explicit request. The request is approval. This uses model calls. |
| All the checks, when the owner asks, and before a release | `python3 -I maintenance/scripts/run_checks.py`. It runs the two test groups, `maintenance/tests/repo/` and `maintenance/tests/framework/`. A full run finds a change that breaks the test of a different script |
| Only the health of this repository, when the owner asks | `python3 -I maintenance/scripts/run_checks.py --repo`. It does not run the framework tests |
| The checks that a project runs before a merge, when the owner asks, and before a release | `python3 -I maintenance/scripts/run_checks.py --project` |
| `maintenance/scripts/token_review.py` or `maintenance/token-review.md` | `python3 -I maintenance/tests/repo/test_token_review.py` |
| A file in `.github/workflows/` | `zizmor .github/workflows`, when zizmor is installed. Pin each action to a full commit SHA |
| Before a release | `python3 -I maintenance/scripts/run_evals.py --all --dry-run`, then the run with `--max-cost` set to the dry-run cost, after the owner's explicit request. The request is approval. Add `--runtime codex` and `--runs 3` only when the owner asks. `--runs 3` makes the cost 3 times larger |
| Before a release | The security benchmark sample. See "Security benchmark sample" below. This uses model calls. |
| A file in `framework/skills/code-review/scripts/` or `framework/skills/security-review/scripts/` | That script's test file only, such as `python3 -I maintenance/tests/framework/test_check_findings.py` |

1. GitHub runs the secret scan of the new commits on each pull request and each push to `main`. A found secret fails the merge, with no exception. The workflow is `.github/workflows/secrets.yml`.
    GitHub runs the other checks only when the owner starts them (Actions, Checks, Run workflow), and for each release tag `v*`. The workflow installs each tool that the checks need, then runs `run_checks.py`: the repo, framework, and project groups. The workflow is `.github/workflows/checks.yml`.
2. Each script in `framework/` and `setup/` has a test file in `tests/framework/`. Put the test of a script in `maintenance/` in `tests/repo/`. Name a new test file `test_<script name>.py`, and write the script's path in the test file's header. `check_skills.py` fails when no test file contains a script's path.
3. Tests and evaluation runs use temporary folders only. They never read or change a real project. The one exception is `local-project/`, the test project of `project_pass.py`. Git ignores it.
4. A test that needs a tool that is not installed fails with `MISSING DEPENDENCY`, the tool, and its install command. Example: the PHP tests without `php`. Stop all work, and tell the owner the tool and its install command at once. Give the dependency report from the `dependencies` skill after the owner answers, before an install. The `missing-tool` hook in `.claude/settings.json` blocks each tool call until the owner answers.
5. Record the commands that you ran and their results in the pull request.

## Versions and the changelog

1. The root `README.md` records the current version and the date of its last update.
2. A Git tag marks an approved release. Git history records each change.
3. Do not put a version or a date in each framework file.
4. Until the first release, `CHANGELOG.md` lists only additions, in the `[Unreleased]` section.
5. The badges at the top of the root `README.md` show the version and the number of skills. Change them when the version changes, and when you add or remove a skill.

## Evaluation runs

1. `run_evals.py` needs Claude Code, and Codex for the Codex cases. Both must be logged in. Set `CLAUDE_BIN` or `CODEX_BIN` when a program is not on the PATH.
2. Each case runs 1 time by default. Use `--runs 3` only when the owner asks. A case passes when 80% or more of its runs pass. The model does not choose the same way each time.
3. Cost: a Claude Code session costs about $0.07 to $0.35. The script stops each session when its result is known, and the run stops at `--max-cost` (default $1.00). `--dry-run` shows the highest expected cost. A case with a `result_check` costs up to about $0.60. Codex sessions use the ChatGPT plan, not a separate cost.
4. The run stops at once on a setup error. Use `--fail-fast` to also stop at the first failed case, while you develop the cases.
5. Each run starts with a cleanup. It deletes the logs in `evals/last-run/` and each temporary project that a stopped run left. It keeps `evals/results.jsonl`.
   When you stop a run, the run stops its current session and deletes its temporary project.
6. Each session writes its events to `evals/last-run/` while it runs. To watch: `tail -f maintenance/evals/last-run/*.jsonl`. Git ignores that folder.
7. When you add a skill, add a case for the work that must load the skill. Put the skill's folder in the case's `covers` list.
8. The reviewer case does not prove that Bash cannot change files. In a headless session, Bash commands need permission, and nobody gives the permission.
9. A case can check the result of the work. Add a `result_check`: a command that exits 0 when the result is correct. The runner runs it in the project folder after the session. `{root}` in the command is the path of this repository. Put the check script in `evals/checks/`. Give the case a `max_tool_calls` limit that lets the session finish the work. Use a script check. A model grader is not available.
10. Run the held-out cases with `--holdout`, in a separate session from the agent that wrote the change.

## Security benchmark sample

The planted weaknesses in the S cases of `evals/cases.json` find a security process that misses a weakness on each change. Before each release, the benchmark sample also measures the misses on real weaknesses from public advisories.

1. `evals/security-bench-sample.json` lists 20 cases from Cloudflare's benchmark: 10 weaknesses in PHP and JavaScript, and the fixed form of each one. It names the repository and the commit. Do not change the sample between releases.
2. For each case, read its manifest in the benchmark folder. Clone the case repository at `base`, and apply the change to `head`.
3. Run the `security` agent on the change, then the `security-validator` agent on its findings.
4. An `added` case passes when a finding with the status Confirmed or Unconfirmed names the weakness in the manifest's `truth`. An `added-fixed` case passes when no finding has the status Confirmed.
5. Add one line for each case to `evals/security-bench.jsonl`: the date, the commit, the case, and the result. Report each failed `added` case to the owner as a miss.

