# Developer Framework manual

This manual tells people how the framework works. Agents read the skills. People read this manual.

In a project, the skills are in `.agents/skills/`. The skills are the source of each rule. When this manual and a skill do not agree, the skill is correct. Tell the maintainer.

## What the framework is

The framework is a set of rules and tools for AI coding agents. Setup installs it into a project. It has these parts:

| Part | What it does | Where it is in this repository |
| --- | --- | --- |
| Skills | Rules and checker scripts for one type of work, such as Python, code review, or WCAG | `framework/skills/` |
| Role agents | The developer, reviewer, QA, security, security validator, and performance agents | `framework/agents/` |
| Claude Code hooks | Small programs that Claude Code runs before and after each agent action | `framework/hooks/` |
| Setup | The questions and the install script | `setup/` |
| Maintenance | The tests and tools for the framework itself. A project does not get them | `maintenance/` |

## What setup puts in your project

| File or folder | What it is |
| --- | --- |
| `AGENTS.md` | The rules that each agent reads at the start of a session |
| `.agents/skills/` | The skills that your answers selected. `.claude/skills/` is a link to this folder |
| `.agents/agents/`, `.claude/agents/`, `.codex/agents/` | The role agents |
| `.claude/hooks/` | The Claude Code hooks, when you selected them |
| `.git/hooks/pre-push` | The pre-push hook, when you selected it. Setup does not select it by default |
| `framework-docs/` | The documents for people: this manual, `working-with-agents.md`, and `inventory.md`. The inventory lists each place where setup put framework files in your project |

## When the checks run

The checks find problems in your code and your documents. Each check is a script in a skill, or a tool such as a linter.

| When | What runs | What starts it | Does it stop the work? |
| --- | --- | --- | --- |
| At the start of a session | `preflight.py`: are the tools installed? | The agent, because `AGENTS.md` tells it | A missing required tool stops the work that needs it |
| After each edit by an agent | The formatter for the changed file | The Claude Code hook | No |
| Each time the main session stops | The integrity check: each agent, skill, hook, settings, charter, or test file that changed without a confirmed edit | The Claude Code hook | Yes. It blocks the stop one time, and gives you the list |
| Each time an agent stops | The lint checks and the skill checkers, on the changed files | The Claude Code hook | Yes. A failed check blocks the stop one time |
| When an agent hands back a task | The checker of each skill that the agent used | The agent, because `AGENTS.md` tells it | The agent reports each result |
| Before each push, when selected | `merge_checks.py`: the secret scan, the skill checkers, and each test that has a test header | The Git pre-push hook | Yes. A failed check or a missing tool stops the push |
| On each pull request | The checks that your CI runs | GitHub, when the project has CI | Yes, when the check is required |

When installed, the pre-push hook gives its result in the last lines:

```text
PRE-PUSH PASS: each check passed, in 3.2 seconds.
```

```text
PRE-PUSH BLOCKED: 1 check(s) failed: Documents.
Fix each failure. Then push again.
```

A check can pass and still give lines that need your review:

- a warning, such as a vague word in a document
- a CHECK result for the reviewer, such as CR10, a deleted test
- a checker that did not run

The pre-push hook adds each new line to `.agents/warnings.md`, with the date. Git does not track the file. The last lines give the count:

```text
PRE-PUSH PASS: each check passed, in 3.2 seconds.
4 warning(s) wait for the owner's review in .agents/warnings.md.
```

Review the warnings before a release. Fix the cause or accept it, then delete the line. A warning comes back only when a later check finds it again.

## Coding-agent time limits

Each coding-agent run has a 15-minute limit, regardless of tier or runtime. The coordinator monitors the run and stops it at the limit, or sooner if it is stuck repeating without progress. The coordinator preserves the work and revises or splits the task before retrying. If the runtime cannot stop the agent, the coordinator reports the block. This is an instruction for the coordinator; it is not an automatic limit for every runtime.

## Python test time limits

Each mechanical Python test file has a 5-minute target and a 15-minute maximum. The limit applies to each file, not to the full test suite or other test types. The runner reports a timeout as a failure. The owner can set a shorter limit with `--python-test-timeout`, in seconds.

The runner stops the timed-out test's own process group. A test must also stop its background work when it finishes or fails. The agent can prepare a focused diagnostic test with temporary logging for a hang. Run that diagnostic test only on request. Keep sensitive data out of the logs.

On Windows, the current cleanup uses `taskkill`. A child can remain after its parent has already exited. The planned fix uses one Windows Job Object per test. It is not implemented yet. An independently detached process can escape process-group cleanup on other platforms too. Report any cleanup that cannot be verified.

## The scripts

A script does a check that does not need an AI model, so it costs no tokens. A project has only the scripts of the skills that it selected.

Each script is in `.agents/skills/<skill>/scripts/`. The rules of a script are in the same skill.

### Scripts that run before each push

When installed, the Git pre-push hook starts `merge_checks.py`. The owner can also request the checks. "Also at each stop" means that the Claude Code hooks run the script too, when an agent stops.

| Script | Skill | What it finds, and why |
| --- | --- | --- |
| `merge_checks.py` | `definition-of-done` | Nothing itself. It runs each check that applies to the change, and gives one result |
| `bounded_run.py` | `definition-of-done` | Gives each Python test file its time limit and stops its process group on timeout |
| `check_diff.py` | `code-review` | Mechanical problems in the new lines, such as a debug statement or a secret. The table in "The check IDs" lists them |
| `check_framework_use.py` | `code-review` | Project files that use the framework folders. The product that you ship does not have those folders, so the product would break |
| `check_docs.py` | `docs-repository` | Nothing itself. It runs each document checker below that applies, with the writing profile for each file, and gives one result. Also at each stop, and before each commit. The stop gate does not check the run records in `.agents/runs/` and `agent-logs/` |
| `check_repo_docs.py` | `docs-repository` | A missing document, a broken link, or code that changed with no changelog line |
| `check_writing.py` | `asd-ste100` | Long sentences and vague words in documents |
| `check_feature_docs.py` | `docs-features` | Feature specs with missing sections, and requirements with no test |
| `check_project_spec.py` | `docs-features` | Gaps in `PROJECT.md`, such as a goal with no feature. For an Approved spec, also a feature with no milestone, an unread intake file, and no accessibility quality target. It also fails a milestone 1 that is more than 125 percent of the **Milestone 1 size:** line. It counts the tasks in the task maps and the task files |
| `check_tasks.py` | `docs-tasks` | Tasks that do not have the facts that a developer needs, such as exact values. With `--sync-map`, it copies **Status**, **Covers**, and **Tier** from each task file into the task map. In an Approved map, it copies an added `S` ID whose SEC case covers an `R` ID of the same row. `--new-choices` does not list a choice tagged `[src: local]` |
| `check_py_structure.py` | `python` | Python functions that are too large or too complex. Also at each stop |
| `check_php_structure.php` | `php` | PHP functions that are too large or too complex. Also at each stop |

When you selected the pre-commit hook, `check_docs.py` and `check_framework_use.py` also run before each commit. There they only warn.
`merge_checks.py` runs `check_docs.py` when the `docs-repository` skill is installed. Without that skill, it runs the other document checkers one at a time.

### Scripts that an agent starts

| Script | Skill | When it runs | What it does, and why |
| --- | --- | --- | --- |
| `preflight.py` | `preflight` | At setup, and at the start of a session | Finds missing tools, so that the work does not stop in the middle |
| `check_handback.py` | `team-workflow` | When a developer agent hands back a task | Finds work that is not done, such as a changed test, a skipped test, or a stub |
| `check_findings.py` | `security-review` | Before a security agent hands back its findings | Finds a security finding with no proof |
| `check_lesson.py` | `team-workflow` | Before an agent sends a lesson to the framework repository | Finds project details in the lesson, so that they do not leave your project |
| `parallel_tasks.py` | `docs-tasks` | Before two tasks start at the same time | Lists the tasks that do not depend on each other or change the same files |
| `usage_report.py` | `team-workflow` | During feature work, and when you ask | Reports the tokens, the time, and the model of each agent run |
| `check_email.py` | `email` | Before each test email | Finds code that breaks in Gmail, Outlook, or Apple Mail |
| `check_images.mjs` | `web-testing` | Before a release, and before a merge that changes an image, a page, or its CSS | Finds images that are too large, broken, or slow |

### Scripts that are not in a skill

| Script | Where | When it runs | What it does, and why |
| --- | --- | --- | --- |
| `hooks.py` | `.claude/hooks/` | Before and after each action of an agent in Claude Code | Blocks unsafe actions, formats changed files, and runs the checks when an agent stops. `checks.json` in the same folder has its rules |
| `build_agents.py` | `.agents/agents/` | At setup, and after you change `models.json` | Writes the role agent files for Claude Code and Codex |

## The check IDs

`check_diff.py` and `check_framework_use.py` give an ID with each result. FAIL means that the change breaks a rule. CHECK means that a person or a reviewer must decide.

| ID | Level | What it found |
| --- | --- | --- |
| CR01 | FAIL | A merge conflict marker |
| CR02 | FAIL | A linter rule turned off with no reason |
| CR03 | FAIL | A `TODO` with no task or issue ID |
| CR04 | FAIL | A debug statement |
| CR05 | FAIL | An error that the code ignores with no reason |
| CR06 | FAIL | A path that exists only on one computer |
| CR07 | FAIL | A test setting that stops the other tests from running, such as `test.only()` |
| CR08 | CHECK | A skipped test |
| CR09 | FAIL | A fixed wait in a test, such as `sleep()` |
| CR10 | CHECK | A deleted test |
| CR11 | FAIL | A generated file, build output, or a log file |
| CR12 | FAIL | A new file with a name that says nothing, such as `utils` or `helpers` |
| CR13 | CHECK | A changed dependency file, such as `package.json` |
| CR14 | FAIL | A project file that names a path in a framework folder |
| CR15 | CHECK | A new file in a framework folder |
| CR16 | FAIL | A secret, such as an API key |
| FU01 | FAIL | A file in a framework folder that setup did not install |
| FU02 | FAIL | A project file that names a path in a framework folder. This check reads the full project, not only the change |

The rule for each ID is in the `code-review` skill: `references/diff-checks.md`.

## The tests of the framework

These tests are only in the framework repository. Your project does not get them.

| Folder | What it tests |
| --- | --- |
| `maintenance/tests/framework/` | The scripts that setup copies into projects |
| `maintenance/tests/repo/` | The tools that maintain the framework repository |

## When a tool is missing

A check that cannot run is not a pass. The framework never guesses a result.

1. Before a check runs, the script finds each tool that the check needs.
2. When a tool is missing, no check runs. The script stops and names the tool.
3. The agent stops all work at once. In its next message, it tells you each missing tool, the check that needs it, and the install command.
4. The agent asks: "Do you want to install it, or should I?" In Claude Code, the `missing-tool` hook blocks each tool call until you answer.
5. Before an install, the agent gives you a dependency report. The report gives the source of the tool, its security status, and its upkeep.
6. The agent recommends a release that is 7 days old or older. A new release can have a defect or malicious code that nobody found yet. A release that fixes a vulnerability in your project is an exception, and you decide.
7. Some package managers install only the newest release. Then the agent uses a different install method that gives the recommended release, or tells you.

Example:

```text
PRE-PUSH STOPPED: no check ran. 1 tool(s) are missing:
  MISSING DEPENDENCY gitleaks (needed by: Secret scan (Gitleaks)): brew install gitleaks
```

## The writing check

The writing check reads your Markdown files before each push. It uses the `asd-ste100` skill, a simple form of English that people and agents can read easily.

| Text | What the check does |
| --- | --- |
| A sentence in a list item | Fails at more than 20 words |
| Other sentences | Fail at more than 25 words |
| A sentence in a task file or an agent hand-back | Fails at more than 30 words. Inline code and tags such as `[src: JAMES-004-R01]` are not counted |
| Text in double quotes | Not counted. Quoted text is exact text, such as a message or a label, and you cannot change it |
| Code, in backquotes or in a code block | Not read |
| Indented text under a list item | Read as prose |
| Vague words, such as "should" or "as needed" | A warning. A warning does not stop the push. The pre-push hook adds it to `.agents/warnings.md` |

To fix a long sentence, split it into two sentences. The check cannot judge meaning or grammar. A reviewer checks those.

## Add your own test

Write the test. Then add a test header: two comment lines in the first 10 lines of the file.

```js
// needs: node, @axe-core/playwright
// run: npx playwright test tests/wcag/contrast.spec.js
```

- `needs:` names each tool that the test uses. A tool is a program, or a package in `node_modules/`, `.venv/`, or `vendor/`.
- `run:` is the command that runs the test.
- Use the comment marker of the language: `#`, `//`, `--`, `;`, `/* */`, or `<!-- -->`.

Nothing else needs a change. Before each push, the pre-push hook finds the test, checks each tool, and runs the test. When you delete the test, its tools are no longer checked.

When you forget a tool, the run finds errors such as "command not found" or "No module named". It reports a missing tool, not a failed test, and it tells you to add the tool to the `needs:` line.

## Where to find the rules

| Question | Where |
| --- | --- |
| What is the full rule for a check ID such as CR14? | The `code-review` skill: `references/diff-checks.md` |
| When is a change done? | The `definition-of-done` skill |
| How does the agent check a new tool before an install? | The `dependencies` skill |
| What do the Claude Code hooks block? | `framework-docs/working-with-agents.md` in your project |
| Where did setup put the framework files? | `framework-docs/inventory.md` in your project |
