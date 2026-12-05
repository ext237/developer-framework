# Working with the agents in this project

This guide is for the people who work on this project. The agents read `AGENTS.md` and the skills. You do not need to read those files.

## What setup added

| Path | Content |
| --- | --- |
| `AGENTS.md` | The rules for each agent: trust, who merges, and the order of work. Claude Code and Codex read this file at the start of each session |
| `.agents/skills/` | The skills: the detailed rules for each type of work. An agent reads a skill only when the work needs it |
| `.claude/skills` | For Claude Code: a link to `.agents/skills/`, or a copy on Windows. Edit the files in `.agents/skills/` |
| `.claude/agents/`, `.codex/agents/` | The role agents: `developer`, `reviewer`, `qa`, and `security` |
| `.agents/setup.json` | Your setup answers. Setup reads this file when you update the framework |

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

## Where the documents go

| Documents | Folder |
| --- | --- |
| Feature requirements, QA cases, and security cases | `docs/features/` |
| Architecture and decisions | `docs/project/` |
| Defect records | `docs/defects/` |
| The list of features and documents | `docs/README.md` |

## Update the framework

Give an agent the `START_HERE.md` link of the developer-framework repository again, and ask for an update. Setup reads `.agents/setup.json`. Setup keeps each file that you changed, and tells you which files those are.
