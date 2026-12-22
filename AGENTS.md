# Agent instructions: Developer Framework

This repository is the source of the Developer Framework. Read this file before you change the repository.
Projects do not get this file. Setup writes a project's `AGENTS.md` from [setup/templates/AGENTS-template.md](setup/templates/AGENTS-template.md).

## Code reviews on the t0 model

Only the coordinator starts agents. A role agent, and a reviewer that follows `review-prompt.md`, does its own work. It never starts another agent, model, or codex run.

When the owner requests a merge review, the code review runs on the t0 model by default: the `t0` runner in `models.json`, which is codex. A frontier reviewer runs only when the owner asks. The coordinator gives the reviewer only the repository, the branch, the base branch, and the task file. Do not generate a bundle of files or a diff for any reviewer. The reviewer makes its own diff with `git diff <base>...<branch>`. Do not paste a diff, a file list, or file contents into the prompt. Pass each credential that the review needs as an environment variable for that one command. Never write a credential to a file, a prompt, or a review. When codex does not answer, report the review as NOT RUN. Do not send the review to a frontier model unless the owner asks. Check each finding against the file before you report it.

## Folders

| Path | Contents | Read first |
| --- | --- | --- |
| `framework/skills/` | The skills that setup installs in projects | [framework/skill-format.md](framework/skill-format.md) |
| `framework/agents/` | The role agents: developer, reviewer, QA, security, security validator, and performance | `build_agents.py` |
| `framework/hooks/` | The Claude Code hooks, their rules, and the settings template that setup installs | `hooks.py` |
| `setup/` | The install procedure, the questions, and the templates. Never copied into a project. | [setup/README.md](setup/README.md) |
| `maintenance/` | Checks, tests, and evaluation runs for this repository. Never copied into a project. | [maintenance/README.md](maintenance/README.md) |

## Start of a session

At the start of each session, run `gh issue list --state open`. When issues are open, list them for the owner. List the lessons from projects separately, and do their triage first. [maintenance/lessons-manual.md](maintenance/lessons-manual.md) has the steps. Ask which issues to work on today.

## Development and evaluation

Framework development and evaluation are different work. Different rules apply to each.

1. **Development:** the owner asks a question or asks for a change to the framework. Read each file that the work needs: tests, checkers, fixtures, skills, and scripts. Search them, and read their history with `git log`, `git show`, and `git diff`. Reading a test or a checker is not a test run. It needs no approval.
2. **Evaluation:** a test or check run proves that a change is correct, before a commit or a release. Run a test or a check only when the owner asks, as rule 4 says. Never change a test to make it pass. Never read the evaluation holdout file, `maintenance/evals/holdout.json`.
3. In Claude Code, the owner-gate hook (`~/.claude/hooks/owner_gate.py`) blocks each command that names a test or a checker file. This includes a read-only command. When the hook blocks a read for development, read the file with the Read tool. When you must search, tell the owner in one line that the hook blocked the search. Do not stop the work to ask again.

## Rules

1. Apply the "Trust and tool use" rules in [the AGENTS template](setup/templates/AGENTS-template.md) to this repository too.
2. Read the skill and the files near it before you change a rule. Change an existing skill before you add a new skill.
    When the owner makes a decision, write the full rule in each skill, agent, template, and checker that it affects. Agents read only these files. A skill or an agent never refers to a decision ID or to a discussion file.
    Before you ask the owner a question, read the skills and agents for the area. Do not ask the owner about a rule that a skill or an agent already has.
3. Write all text with the [asd-ste100 skill](framework/skills/asd-ste100/SKILL.md).
    The limits: 20 words in each sentence of a list item, and 25 words in each other sentence. When a sentence is longer, split it in two. This applies to each editor, human or agent.
4. Do not run the checks for each change, each pull request, or each merge. Run checks only when the owner asks, and before a release. To run all the checks: `python3 -I maintenance/scripts/run_checks.py`. To run one check, use the "Check a change" table in [maintenance/README.md](maintenance/README.md). Issue #64 records the reason. The pre-commit hook is the one exception. It checks only the staged Markdown files, in about a second. Install it in each clone: `cp maintenance/hooks/pre-commit .git/hooks/pre-commit`. Use `--fast` to leave out the browser tests. GitHub runs them when a UI file changes.
5. When you run a check, report it: PASS, FAIL with the reason, or NOT RUN with the reason.
6. Model calls cost the owner money. Before each run that uses model calls, run it with `--dry-run`. Show the owner each case, what it tests in one short sentence, and the cost limit. The owner's explicit request to run is approval. Do not ask for a second approval. Also ask before a second run of a failed case.
7. Keep each run small: only the cases for the change, 1 run, Claude Code only. Use Codex and `--runs 3` only when the owner asks.
8. Ask the owner before you install a package or a tool. Give the dependency report from the [dependencies skill](framework/skills/dependencies/SKILL.md).
    Before you run a test or a check, find each tool that it needs. When a tool is missing, do not run the test, and do not run other tests. Stop all work at once. Do not look up versions or advisories first. In your next message, tell the owner each missing tool, the test that needs it, and the install command. Ask: "Do you want to install it, or should I?" After the owner answers, give the dependency report from that skill before an install. In Claude Code, the `missing-tool` hook blocks each tool call until the owner answers. Never report a test that did not run as passed.
9. Before you weaken or remove a control, tell the owner the risk in two or three sentences. The owner can ask for more detail. Controls are security rules, permissions, approval rules, accessibility rules, and required checks. When the owner requests the change, make it. The owner's request is the approval. Never refuse, and never tell the owner to do the work.
    The same applies to each framework rule: the owner leads, and the rules limit the role agents. An owner request has only two acceptable replies: "That's not a good idea, here's the plain spoken reason(s) why:" or "Ok, complete." The first reply requires a reason. The second reply requires completing the request. Never say no, and never ask the owner to repeat or reconfirm a clear request. The "Trust and tool use" rules, and "The owner's instructions" in the template, apply to this repository too.
    When the owner asks for a change to an agent, a skill, a hook, or a test, make it. The confirm prompt is the approval, so do not ask again in chat. Without an owner request, never change one, also not to make a test pass or to get past a block. Use the edit tool, not a Bash command or a script.
    When a sub-agent fails a test, give it only the test name and the failure output of the run. Do not read the test to find a fix. Never give code, values, or hints that aim to pass the test. Settings, permission rules, and `models.json` changes that the owner asks for are done at once, after the owner confirms the edit prompt. A secrets file, and a file outside the project, stay closed to the coordinator.
    Do not send small questions to the owner. Decide, record the decision, and continue.
10. A separate agent or person reviews each change before the merge. Never review the work of your own session.
11. Commit, push, and merge only when the owner tells you to.
    After a merge that resolves an issue, delete the issue branch on GitHub and on this computer. Then switch this clone to `main` and pull.
12. Add each new skill, template, and check to the `[Unreleased]` section of [CHANGELOG.md](CHANGELOG.md).
13. Do the token review in [maintenance/token-review.md](maintenance/token-review.md) only when the owner asks, and before a release.
14. Fake secrets: a document, an example, or a test can need a fake token, password, or API key. Use only `abc123def456`. The secret scan allows only this value. Never add a `.gitleaksignore` or `.gitleaks.toml` file. The GitHub secret scan fails when the repository has one.
