# Working with the agents in this project

This guide is for the people who work on this project. The agents read `AGENTS.md` and the skills. You do not need to read those files.

## What setup added

| Path | Content |
| --- | --- |
| `AGENTS.md` | The rules for each agent: trust, who merges, and the order of work. Claude Code and Codex read this file at the start of each session |
| `CLAUDE.md` | For Claude Code: the one line `@AGENTS.md`. Claude Code skips `AGENTS.md` when the project has a `CLAUDE.md` without this line. Put project rules in `AGENTS.md`, not here |
| `.agents/skills/` | The skills: the detailed rules for each type of work. An agent reads a skill only when the work needs it |
| `.claude/skills` | For Claude Code: a link to `.agents/skills/`, or a copy on Windows. Edit the files in `.agents/skills/` |
| `.claude/agents/`, `.codex/agents/` | The role agents: `developer`, `reviewer`, `qa`, and `security` |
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
| Approve the requirements | "I approve JAMES-001-REQ. Plan the work." |
| Build the feature | "Build JAMES-001." |
| Fix a defect | "Users get an error when they save an empty title. Record the defect and fix it." |
| Get a review | "Review the change on this branch." |
| Check the tools | "Run preflight." |
| Prepare a release | "Is JAMES-001 done? Use the definition of done." |

`JAMES` is an example. Use your project code. The project code is in `AGENTS.md`.

## The order of work for a feature

1. The coordinator writes the requirements (REQ). You read the REQ and approve the REQ. Agents do not build from a Draft REQ.
2. The `qa` and `security` agents write their test cases before the code.
3. The coordinator splits the work into tasks.
4. For each task, `developer` writes the code, `reviewer` reviews the code, and `qa` and `security` test the code.
5. The coordinator checks the definition of done, and reports to you.
6. You merge. An agent never merges its own change.

## What you approve

1. Each REQ, before the agents build.
2. Each package or tool install.
3. Each merge and each release.
4. Each change to a permission, and each deletion of data.
5. Each run of the generic UI detector before a merge, when `AGENTS.md` says "Ask before each merge". This applies to projects with interface code. To stop the questions, change the line to "Run before each merge" or "Not used".

## Where the documents go

| Documents | Folder |
| --- | --- |
| Feature requirements, QA cases, and security cases | `docs/features/` |
| Architecture and decisions | `docs/project/` |
| Defect records | `docs/defects/` |
| The list of features and documents | `docs/README.md` |

## Claude Code hooks

When you select the hooks at setup, Claude Code runs them for each agent. The hooks change instructions into rules that the agent cannot skip.

| Hook | What it does |
| --- | --- |
| Permission rules | Block `git push`, merges and releases with `gh`, `npm publish`, and some deploy commands. Block reading `.env` files, keys, and the `~/.ssh` and `~/.aws` folders. Block edits to the framework files |
| Guard, before each edit | Blocks an edit outside the project folder, and an edit to a secrets file or a framework file. Blocks the `developer` agent from the QA and security tests. Lets the `qa` and `security` agents edit only their tests, test data, and records. Blocks each edit by the `reviewer` agent. Also blocks `git push` with options, such as `git -C . push`. When the project has `docs/project/patterns.md`, blocks an edit to an interface file until the agent reads that file |
| Read record, after each read | Records that the agent read `docs/project/patterns.md`, with the Read tool or a read program such as `cat`. An agent that writes the file also counts. Then the guard allows its interface edits. Each agent must read it one time in each session |
| Format, after each edit | Formats the changed file with the project's formatter: Prettier, Ruff, PHP Code Beautifier, StyLua, or shfmt. Only when the project has that tool |
| Stop check | Before an agent stops, runs lint and the skill checkers on the files that it changed. Each check must finish in 60 seconds. When a check fails, the agent must try again one time. When the check fails again, the agent stops and reports `needs-review`. The last result is in `.claude/hooks/state/last-check.json` |

A check whose tool is not installed shows as NOT RUN. NOT RUN does not block the agent, but you see a message.

### Change the rules

The agents cannot edit the hook files. You edit them.

1. To use different test folders, make `.agents/hooks.json`. Example: `{"qa_tests": ["e2e/**"], "security_tests": ["e2e/security/**"]}`. The keys are `qa_tests`, `security_tests`, and `developer_tests`.
   To change which files are interface files, add the `ui_files` key. Example: `{"ui_files": ["templates/**", "*.css"]}`. The default is HTML, CSS, SCSS, JSX, TSX, Vue, and Svelte files. Test files and records are not included. For interface code in JavaScript or PHP files, add their folders.
2. To change a permission rule, edit the settings file.
3. To stop the hooks, set `claude_hooks` to `false` in `.agents/setup.json`. Then update the framework. Or remove the `hooks` part of the settings file.
4. Claude Code reads the hooks when a session starts. Start a new session after a change.

### What the hooks do not do

1. A Bash command can change a file in ways that the guard does not see. The review and the CI checks are still necessary.
2. The stop check runs lint and the skill checkers only. It does not run the full test suite. The `qa` agent and CI run the tests.
3. Codex does not use these hooks. In Codex, the agents follow the same rules from `AGENTS.md` and the skills.

## Claude Code memory notes

Claude Code writes its own notes about each project, such as build commands and your corrections. Type `/memory` in a session to see and edit them.

1. The notes stay on your computer. They are not in Git, and Codex does not read them.
2. When a note holds a project rule, ask the agent to add it to **Lessons** in `AGENTS.md`. Then delete the note.
3. Read the notes from time to time. Delete a note that does not agree with `AGENTS.md` or a skill.

## Update the framework

Give an agent the `START_HERE.md` link of the developer-framework repository again, and ask for an update. Setup reads `.agents/setup.json`. Setup keeps each file that you changed, and tells you which files those are.
