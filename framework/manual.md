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

## What setup puts in your project

| File or folder | What it is |
| --- | --- |
| `AGENTS.md` | The rules that each agent reads at the start of a session |
| `.agents/skills/` | The skills that your answers selected. `.claude/skills/` is a link to this folder |
| `.agents/agents/`, `.claude/agents/`, `.codex/agents/` | The role agents |
| `.claude/hooks/` | The Claude Code hooks, when you selected them |
| `.git/hooks/pre-push` | The pre-push hook, when you selected it. This is the default |
| `framework-docs/` | The documents for people: this manual, `working-with-agents.md`, and `inventory.md`. The inventory lists each place where setup put framework files in your project |

## When the checks run

The checks find problems in your code and your documents. Each check is a script in a skill, or a tool such as a linter.

| When | What runs | What starts it | Does it stop the work? |
| --- | --- | --- | --- |
| At the start of a session | `preflight.py`: are the tools installed? | The agent, because `AGENTS.md` tells it | A missing required tool stops the work that needs it |
| After each edit by an agent | The formatter for the changed file | The Claude Code hook | No |
| Each time an agent stops | The lint checks and the skill checkers, on the changed files | The Claude Code hook | Yes. A failed check blocks the stop one time |
| When an agent hands back a task | The checker of each skill that the agent used | The agent, because `AGENTS.md` tells it | The agent reports each result |
| Before each push | `merge_checks.py`: the secret scan, the skill checkers, and each test that has a test header | The Git pre-push hook | Yes. A failed check or a missing tool stops the push |
| On each pull request | The checks that your CI runs | GitHub, when the project has CI | Yes, when the check is required |

The pre-push hook is the check that you see most. Its last lines give the result:

```text
PRE-PUSH PASS: each check passed, in 3.2 seconds.
```

```text
PRE-PUSH BLOCKED: 1 check(s) failed: Writing.
Fix each failure. Then push again.
```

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
| Text in double quotes | Not counted. Quoted text is exact text, such as a message or a label, and you cannot change it |
| Code, in backquotes or in a code block | Not read |
| Indented text under a list item | Read as prose |
| Vague words, such as "should" or "as needed" | A warning. A warning does not stop the push |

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
| What does a check ID such as CR14 mean? | The `code-review` skill: `references/diff-checks.md` |
| When is a change done? | The `definition-of-done` skill |
| How does the agent check a new tool before an install? | The `dependencies` skill |
| What do the Claude Code hooks block? | `framework-docs/working-with-agents.md` in your project |
| Where did setup put the framework files? | `framework-docs/inventory.md` in your project |
