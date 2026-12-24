# Working with the agents in this project

This guide is for the people who work on this project. The agents read `AGENTS.md` and the skills. You do not need to read those files.

## What setup added

| Path | Content |
| --- | --- |
| `AGENTS.md` | The rules for each agent: trust, who merges, and the order of work. Claude Code and Codex read this file at the start of each session |
| `CLAUDE.md` | For Claude Code: the one line `@AGENTS.md`. Claude Code skips `AGENTS.md` when the project has a `CLAUDE.md` without this line. Put project rules in `AGENTS.md`, not here |
| `.agents/skills/` | The skills: the detailed rules for each type of work. An agent reads a skill only when the work needs it |
| `.claude/skills` | For Claude Code: a link to `.agents/skills/`, or a copy on Windows. Edit the files in `.agents/skills/` |
| `.claude/agents/`, `.codex/agents/` | The role agents and tier copies. Apple projects also get `apple-ui-designer`. See "Models and cost" |
| `.agents/agents/models.json` | The model of each tier, and the tier of each role agent. See "Models and cost" |
| `.agents/setup.json` | Your setup answers. Setup reads this file when you update the framework |
| `.claude/hooks/` | For Claude Code, when you selected the hooks: the hook script and its rules. See "Claude Code hooks" |
| `.claude/settings.json` or `.claude/settings.local.json` | For Claude Code, when you selected the hooks: the permission rules, and the commands that start the hooks. Setup uses `settings.local.json` when the framework files are not in Git |

Do not edit the skill files to change a project rule. Put the project rule in `AGENTS.md`.

## Start a session

1. Open the project folder in Claude Code or Codex.
2. In Codex, trust the project folder when Codex asks. Codex does not use the role agents in a folder that is not trusted.
3. Tell the agent what you want, in your own words. The main session is the coordinator. The coordinator gives the work to the role agents.

## What to say

| You want to | Say, for example |
| --- | --- |
| Start the project documents | "Set up the project documents. Ask me what the project does." |
| Add a feature | "Write the requirements for a feature that lets users export their tasks." |
| Approve the requirements | "I approve JAMES-001-FEATURE. Plan the work." |
| Build the feature | "Build JAMES-001." |
| Fix a defect | "Users get an error when they save an empty title. Record the defect and fix it." |
| Get a review | "Review the change on this branch." |
| Check the tools | "Run preflight." |
| Prepare a release | "Is JAMES-001 done? Use the definition of done." |

When `docs/README.md` does not exist, start the documentation workflow before feature work. Say: `Set up the project documents. Ask me what the project does.`

`JAMES` is an example. Use your project code. The project code is in `AGENTS.md`.

## The order of work for a feature

1. The coordinator writes the requirements (feature spec). You read the feature spec and approve the feature spec. Agents do not build from a Draft feature spec.
    The project spec, `docs/project/PROJECT.md`, puts each feature in a milestone. Milestone 1 holds the smallest set of features that does the core job. You approve the **Milestone 1 size:** line: the number of features, requirements, and tasks. When the plan grows past it, the work stops, and you decide. The specs have no deadlines.
2. The `qa` and `security` agents write their test cases before the code.
3. The coordinator splits the work into tasks. Before the build starts, the coordinator runs the approval sweep with you. It lists the Draft documents to approve. It also lists dependencies and tools to review, approvals that need a date, and open questions. Answer them in one session. Then a long run, such as an overnight run, does not stop to ask. A new question goes in `agent-logs/notices.md`.
4. For each task, `developer` writes the code. The coordinator checks the hand-back and the test results. No review, QA, or security agent runs after a task.
    Each task has a run limit: 3 agent runs for `t0` to `t2`, and 5 for `t3` and `t4`. When a task passes it, the coordinator asks you: "Continue, simplify, or defer?"
    When a change fails its tests, the coordinator briefly investigates the cause. It splits the task into 2 or 3 smaller parts at the same tier only when smaller parts will help. It does not ask you first. The parts count as one run.
    The coordinator does not ask you to review each task. When you can use something new by hand, such as a screen or a command, you get a try-out. It gives the exact steps and the expected result of each step. Tell the coordinator the step number and what you saw. The work continues while you try it.
5. When you ask to merge, the coordinator asks which reviews to run: the code review, QA, and security review. Asking to merge does not start a review. The coordinator runs only the reviews that you request. The reviewers review at the same time, and the coordinator puts their findings in one list. The developer fixes them in one pass. The coordinator applies a mechanical fix itself, such as a rename that the review names exactly. Then `qa` and `security` test the code. `performance` runs when the developer wrote "Measure" for the performance impact, or when the owner asks.
6. The coordinator checks the definition of done, and reports to you.
7. Each milestone has its own branch, such as `milestone-1`. The coordinator merges each task and feature into it. Only a merge into `main` needs you.
    Before a milestone merges into `main`, the coordinator reminds you of what it needs. It needs the full tests, the code review, QA, and the security review of each feature. It also needs your try-outs. You approve the test run and the merge. The milestone tests must pass before work starts on the next milestone.
    A bug fix does not use milestone branches. You decide its branch, its reviews, and its merge.
    When setup installed the pre-push hook, each push runs the merge checks first. The last lines of the output say PASS or BLOCKED. BLOCKED names each failed check and each missing tool. Fix them, then push again.
    A check can pass with warnings. The checks add each new warning to `.agents/warnings.md`, and the last lines give the count. Review the warnings before a release. Fix the cause or accept it, then delete the line.

For each mechanical Python test file, the target is 5 minutes or less. The runner stops it after 15 minutes, or an earlier configured limit. These limits do not apply to other test types. The runner reports a timeout as a failure. It can prepare a temporary diagnostic test with extra logging, but runs that test only on request.

On Windows, cleanup can miss a child after its parent exits. A Job Object fix is documented but not implemented. The agent must report cleanup that it cannot verify.

## What you approve

You lead the project. When you ask the coordinator for something, the coordinator does it, or tells you why you should wait. It never tells you to do the work yourself. The list below is what the agents ask you about, when you did not already ask for it.

1. Each feature spec, before the agents build. Also the project spec and its milestone size.
2. Each package or tool install.
3. Each merge and each release.
4. Each change to a permission, and each deletion of data.
5. Each run of the generic UI detector before a merge, when `AGENTS.md` says "Ask before each merge". This applies to projects with interface code. To stop the questions, change the line to "Run before each merge" or "Not used".

When you approve a commit, a push, a merge, or a test run, put that word in your reply, such as "merge". Without the word, a hook can block the action. The coordinator reminds you of the word when it asks.

## Where the documents go

| Documents | Folder |
| --- | --- |
| Feature requirements, QA cases, and security cases | `docs/milestones/milestone-<number>/<feature>/` |
| Architecture and decisions | `docs/project/` |
| The design of the app: each design choice, such as a switch or a checkbox, and each behavior that repeats. Change a choice here, then ask the agent to change each place that uses it. Do not edit the skills. | `docs/project/patterns.md` |
| Defects found during development | The feature folder: `<feature ID>-DEFECTS.md` |
| Bug reports after release | GitHub issues with the label `defect`, or `docs/defects/` |
| Security defects, at any time | The place on the **Security defects:** line of `AGENTS.md`: a draft GitHub security advisory, or the Git-ignored `security-defects/` folder in the feature folder |
| Lessons for the framework: problems in a framework file, with a proposed fix. When `AGENTS.md` says "Sent", agents send each repeated lesson to the framework repository with your GitHub account. Lessons that did not send wait in `.agents/lessons-outbox/`. | `docs/project/lessons.md` |
| The rules of this project that differ from a skill or an agent file, such as "no animation" or "double the padding". Only the coordinator writes it, when you ask. The agents read it. Ask: "Add a charter rule: no animation." | `docs/project/charter.md` |
| The list of features and documents | `docs/README.md` |
| Each agent run: the start, the duration, the task, the tier, the model, the tokens, and the result, for a spreadsheet | `agent-logs/activity.csv` |
| Notices for you: a new model, the end of a probation, and questions that need you | `agent-logs/notices.md` |

## Claude Code hooks

When you select the hooks at setup, Claude Code runs them for each agent. The hooks change instructions into rules that the agent cannot skip.

| Hook | What it does |
| --- | --- |
| Permission rules | Ask you to confirm `git push`, merges, releases, `npm publish`, and some deploy commands. Also ask you to confirm edits to the hooks, the settings, and the agent and skill files. Block reading `.env` files, keys, and the `~/.ssh` and `~/.aws` folders. The coordinator can do each confirmed action when you ask |
| Guard, before each edit | For the role agents: blocks an edit outside the project folder, and an edit to a secrets file or a framework file. For the coordinator, it never blocks an edit. It asks you to confirm an edit to an agent file, a skill file, a hook, the settings, or `models.json`. It never lets an agent edit a secrets file, or a file outside the project and its Git worktrees. Blocks the `developer` agent from the QA and security tests. Lets the `qa` and `security` agents edit only their tests, test data, and records. Lets the `performance` agent edit only its run folder. Blocks each edit by the `reviewer` agent. Also blocks merges, releases, publishes, and deploys by a role agent, so that it never waits for a permission prompt that nobody answers. Also blocks `git push` with options, such as `git -C . push`, after a prefix such as `sudo` or `env`, and inside `bash -c` or `eval`. Below `~/.claude`, allows only edits to the memory folders and the plan files. When the guard fails, it blocks the tool call. When the project has `docs/project/patterns.md`, blocks an edit to an interface file until the agent reads that file |
| Read record, after each read | Records that the agent read `docs/project/patterns.md`, with the Read tool or a read program such as `cat`. An agent that writes the file also counts. Then the guard allows its interface edits. Each agent must read it one time in each session |
| Format, after each edit | Formats the changed file with the project's formatter: Prettier, Ruff, PHP Code Beautifier, StyLua, or shfmt. Only when the project has that tool |
| Approved documents, before each edit | A project spec, feature spec, task map, DESIGN, or UX document with the status Approved or Done. A role agent cannot edit it, and hands back a Question. The coordinator gets a confirm prompt. Confirm only a change that you approved |
| Integrity check, at the stop | Before the main session stops, finds each agent, skill, hook, settings, charter, or test file that changed without an edit that you confirmed. Examples are a change by a Bash command, a script, or a hand edit. It blocks the stop one time, and gives the list to you and to the agent. The agent must tell you what changed and why. A reported change is not reported again. Codex has no hooks, so the coordinator lists these files after each Codex run |
| Stop check | Before an agent stops, runs lint and the skill checkers on the files that it changed. Each check must finish in 60 seconds, and all the checks of one stop in 240 seconds. When a check fails, the agent must try again one time. When the check fails again, the agent stops and reports `needs-review`. The last result is in `.claude/hooks/state/last-check.json`. The document check does not read the run records in `.agents/runs/` and `agent-logs/` |
| Usage log, at each stop | Records the agent, its tier, the task, the tokens of each model, the start, and the duration in `.claude/hooks/state/usage.jsonl`. Never blocks. See "Audit the token use" |

A check whose tool is not installed shows as NOT RUN. NOT RUN does not block the agent, but you see a MISSING DEPENDENCY message. The agent asks you to approve the install. A check that did not run stops the merge.

### Change the rules

The role agents cannot edit the hook files. You can edit them, or ask the coordinator to edit them. The coordinator does the change, and warns you when it is a security risk.

1. To use different test folders, make `.agents/hooks.json`. Example: `{"qa_tests": ["e2e/**"], "security_tests": ["e2e/security/**"]}`. The keys are `qa_tests`, `security_tests`, and `developer_tests`.
   To change which files are interface files, add the `ui_files` key. The defaults include web interface files and Swift files named `*View.swift` or `*Screen.swift`. Add other interface files for the project. Test files and records are not included.
2. Ask the coordinator to add a rule to the local allow list, or to change a setting or a hook. Confirm the prompt when Claude Code asks.
3. To stop the hooks, set `claude_hooks` to `false` in `.agents/setup.json`. Then update the framework. Or remove the `hooks` part of the settings file.
4. Close the old Claude Code session after a hook or permission change. Start a new session in the project.
5. Verify the change with a small Ready task in the developer's worktree. Check that the developer can read, write, and run the task's test without a prompt.
    When a call is blocked, ask the coordinator for the exact rule that the call needs.

### What the hooks do not do

1. A Bash command can change a file in ways that the guard does not see. The integrity check reports such a change to a protected file when the session stops. It does not report other files. The review and the CI checks are still necessary.
2. A Bash command, such as `cat .env`, can read a secrets file. The Read rules do not stop it. Keep secrets out of the project folder when you can.
3. The guard stops the usual forms of `git push` only. It does not read the scripts that a command runs, and it does not expand shell variables. A script, `python3 -c`, or `$g push` can still push.
4. The stop check runs lint and the skill checkers only. It does not run the full test suite. The `qa` agent and CI run the tests.
5. Codex does not use these hooks. In Codex, the agents follow the same rules from `AGENTS.md` and the skills. After each Codex run, the coordinator lists each changed agent, skill, hook, or test file for you.

## Models and cost

The agents use lower-cost models for simple work, and the strongest model for high-risk work. This keeps your usage limits for the work that needs them.

1. Each task file has a **Tier:** from `t0` (simple) to `t4` (highest). The coordinator gives the task to the agent of that tier.
2. A task for a `[security]` requirement is `t3` or higher. The task checker fails a Ready task that is lower.
3. `t4` is the most expensive tier. It is only for the code that enforces security, such as a permission check. It is also for high-risk code, such as payments or data deletion. A `[security]` tag alone does not make a task `t4`.
4. `.agents/agents/models.json` names the model of each tier. When a model name changes, edit only that file or ask the coordinator to edit it. The coordinator makes the change and builds the agent files again.
5. Use a standard model, such as Sonnet, for the main session. Change to the strongest model when the agent writes a feature spec or a task map. In Claude Code, type `/model`.
6. `runner` in `models.json` chooses the runtime that codes each tier: Claude Code or Codex. Claude Code and Codex have separate usage limits. When one runtime is near its limit, change the runner of a tier to the other runtime.
7. `t0` runs on Codex, with the settings that `models.json` gives. Ask the coordinator to change the `t0` runner in `models.json` when you want a different runner. When `models.json` has no `t0` runner, the coordinator uses the `t1` runner, then the `t2` runner.

### Audit the token use

In Claude Code, the hooks record the token use of each session and each agent run in `.claude/hooks/state/usage.jsonl`. Each line gives the agent, its tier, the task, the tokens of each model, the start, and the duration. The log has no message text.

1. After each hand-back, the coordinator adds the runs to `agent-logs/activity.csv`. Open the file in a spreadsheet. Sort or filter by feature, task, runtime, tier, or model. The `start` column is the date and time when each run started, in UTC. The `duration_ms` column is the time of each run, in milliseconds. Divide by 60000 for minutes.
2. For a report at another time, ask the agent: "Report the token use for JAMES-004." Or run the report yourself:

    ```sh
    python3 -I .agents/skills/team-workflow/scripts/usage_report.py --by task --export agent-logs/activity.csv
    ```

3. The report flags 3 types of run:
    - a run on a higher tier than its task;
    - a main session on a `t3` or `t4` model;
    - a `t4` run with no task.
4. "Cache read" tokens come from the cache, and use less of the limits than other input. A large total of other input or of output is the problem to look for.
5. Codex keeps its own session files in `~/.codex/sessions/`. The report reads the files for this project, so Codex runs are in the report too.
6. A worktree can have no hooks, when Git does not track the framework files. The report also reads the Claude Code session files of each worktree. Thus a `t0` run is in the report too.

## Claude Code memory notes

Claude Code writes its own notes about each project, such as build commands and your corrections. Type `/memory` in a session to see and edit them.

1. The notes stay on your computer. They are not in Git, and Codex does not read them.
2. When a note holds a project rule, ask the agent to add it to **Lessons** in `AGENTS.md`. Then delete the note.
3. Read the notes from time to time. Delete a note that does not agree with `AGENTS.md` or a skill.

## Update the framework

Give an agent the `START_HERE.md` link of the developer-framework repository again, and ask for an update. Setup reads `.agents/setup.json`. Setup keeps each file that you changed, and tells you which files those are.
An update never changes your design choices in `docs/project/patterns.md`. When a fixed rule changed, the agent checks the project against the new rule, and tells you what does not agree.
