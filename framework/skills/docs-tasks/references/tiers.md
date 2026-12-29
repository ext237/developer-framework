# Model tiers

**Goal:** each task goes to the lowest-cost model that can do the task correctly. Only the code that enforces security, and high-risk code, gets the most expensive model.

A tier is a level of model strength. `t0` is the weakest. `t4` is the strongest.

## Where the model names are

`.agents/agents/models.json` is the only file that names a model.
It gives the model for each tier, and the tier of each role agent.
Each tier can also set the reasoning effort for each client. An empty effort uses the default of the client.
Do not set the highest efforts, such as `max` or `ultra`, in a tier. They use much more of the usage limits.
Write the tier in tasks, handoffs, and documents. Never write a model name there.

The owner can edit `models.json` or ask the coordinator to make a specific change, such as another model for `t0` or `t1`, or another runner. The coordinator makes the change at once, and runs the agent builder when it is needed. Role agents do not edit the file.
When only the `t0` command changes, the next dispatch reads it from `models.json`.
When a model name or role tier changes, run the agent builder again:

```sh
python3 -I .agents/agents/build_agents.py --source .agents/agents --skills .agents/skills --root . --write
```

Add `--project-skills` with the language skills, such as `python,react`. Setup gives that list. Find it in `.agents/setup.json`.

## The tiers

| Tier | Strength | Agents | Work |
| --- | --- | --- | --- |
| `t0` | Simple. Codex, with the settings that `models.json` gives. | The `t0` runner in `models.json` | Stubs, scaffolding, renames, moves, and simple code that copies a pattern in the project |
| `t1` | Light | `developer-t1` | Simple code to a design that the task gives, test data, and small document updates |
| `t2` | Standard | `developer`, `reviewer`, `qa`, `performance` | Most tasks, task files, code comments, tests, and reviews |
| `t3` | Strong | `developer-t3`, `reviewer-t3`, `security` | Requirements, task maps, SEC cases, security reviews, complex code, other `[security]` tasks, and the review of `t3` and `t4` code |
| `t4` | Highest. Only for risky code. | `developer-t4`, `security-t4` | The code that enforces a security control, and high-risk code. The security review of that code. |

## Choose the tier of a task

Use the first row that applies.

1. `t4` when the task writes or changes code that does one or more of these:
    - decides who can do an action: a permission check, login, a session, or a token;
    - encrypts data, signs data, or stores a secret or a password;
    - takes a payment, or changes money values;
    - deletes data, or moves data in a database schema change;
    - implements or changes synchronization that protects shared data across threads or processes.
    A cross-process run lock or a shared-state file update that coordinates writers is `t4`.
    An `async` OCR call follows the other tier rules when it changes no synchronization or shared-state control.
2. `t3` when the task covers a requirement with the `[security]` tag, and does not match row 1.
    Example: a screen that shows the "Access denied" message. The permission check itself is a separate `t4` task.
3. `t3` when the task needs design decisions in 2 or more modules.
    Also `t3` when the task changes a function that 3 or more features call.
4. `t0` when each of these is true:
    - the task changes 1 or 2 files;
    - **Changes** gives the full signature of each function;
    - the work is stubs, scaffolding, a rename, a move, a format change, or code that copies a named project file;
    - the task adds no package and changes no data.
5. `t1` when each of these is true:
    - the task changes 4 files or fewer;
    - **Changes** gives each function with its types;
    - **Data and examples** gives each input and its output;
    - the task adds no package, changes no database schema, and changes no function that other features call.
6. `t2` for each other task.

Write each task to the lowest tier that it can fit. Try row 4 first, then row 5. To fit a lower row, split the task, or add the signatures, the types, and the examples. `t0` is the default developer for each first-pass task.

Size is not the test. A rename in 200 files can be `t0` with a script. A 10-line change to a login check is `t4`.

A `[security]` tag alone does not make a task `t4`. The tag sets the lowest tier to `t3`. Only the code that enforces the control is `t4`.
When a task has a small `t4` part, make the `t4` part its own task. Then the rest of the work stays at a lower tier.

## Size an outside-agent run

The tier does not determine a file count. Before assigning code-changing work to an outside or parallel agent, size one coherent unit using:

- The relationships among the files and any shared interface or contract
- The agent's model and tool capability
- The expected context and run limit
- The build, focused-test, and setup cost
- The sandbox and environment
- How easily the work can be reviewed, recovered, or split

A broad read-only review or repository inventory may cover the whole codebase when it fits the run limits. Editing work should be narrower. Keep tightly coupled files together when separating them would create an unbuildable or unreviewable intermediate state. Split independent changes when that reduces risk or context. Do not require one file per run when several files form one complete unit.

Before a long code-changing run, use the sandbox-readiness check in [coordinator.md](../../team-workflow/references/coordinator.md). If the agent makes little progress, reaches a run limit, or reports an environment failure, preserve the worktree, record the failure, and change the scope or repair the cause before retrying. A stopped or partial run is not Done.
## Write the tier

1. Write the tier in the **Tier** column of the task map.
2. Write the tier and one reason on the **Tier:** line of the task file. For example: `**Tier:** t1. Two files. Changes gives each function with its types.`
3. When the map and the task file do not agree, the task file wins. Run the task checker with `--sync-map` to correct the map. See "Keep the map in step" in [plan.md](plan.md).
4. Never set a task below `t3` when the task covers a `[security]` requirement. The checker fails a Ready task that does.
    The checker does not choose between `t3` and `t4`. The author uses the rules above, and the reviewer checks the choice.
    A lower tier for such a task weakens a control. A role agent or the checker never allows it alone. When the owner asks for it, tell the owner the risk in two or three sentences. Then record the owner's request on the **Tier:** line.

## Tiers for other work

| Work | Tier |
| --- | --- |
| A feature spec, and a task map | `t3`. Tell the owner when the main session uses a lower tier. |
| QA cases | `t2`, with the `qa` agent |
| SEC cases, and each security review | `t3`, with the `security` agent. For `t4` code, `security-t4`. |
| A task file | `t3`, to the standard of the lowest tier that the task fits |
| The acceptance test code of a task | `t3`, the task author, in the same pass as the task file |
| The reader of the ready check | The tier of the task. See [ready.md](ready.md). |
| Code comments | `t2`. The reviewer compares each comment with the code. |
| The review of a change | `t2` with `reviewer`. For a `t3` or `t4` task, `reviewer-t3`. |

## Questions and escalation claims

**Goal:** give a weak model time and help, but do not accept a lazy hand-back.

A developer never guesses on a gap in the task. A developer hands back one of these results, from the handoff template in the `team-workflow` skill:

| Result | When | The developer gives |
| --- | --- | --- |
| **Question** | The task does not give a fact that the work needs. | **Gap:** a quote of 3 or more words from the task, in double quotes, where the fact is missing. **Question:** one question. |
| **Escalated** | The work breaks a tier rule. | **Claim:** `Tier rule, row <number>`. **Gap:** a quote of 3 or more words from the task, in double quotes, that breaks the row. |
| **Escalated** | An acceptance test still fails after the work. | **Claim:** `Test fails`. **Evidence:** the test command and its output. |

A free-text reason, such as "too complex", is not a claim.

## Current-state mismatch

### Find facts before asking

Before turning a factual gap into a question for the owner, inspect the approved project sources that could already contain the answer: documentation, configuration, package or build files, developer-tool settings, local metadata, environment variables, repository metadata, generated reports, and tool version or status commands. Record the value and source when they affect the task.

Ask the owner only when the fact is unavailable, contradictory, ambiguous, unauthorized, sensitive, or actually requires a product, business, authorization, or hard-to-change decision. Do not guess or expose protected information.

The normal task path trusts consistent task records, design documents, feature context, and completion records.
Do not search the entire codebase before every task.

When a coder reports a missing or mismatched current-state reference, the coordinator stops the handoff and routes one targeted reconciliation to a stronger model.
The reconciliation reads the failed task and searches only the affected files, symbols, modules, records, and direct dependencies.
It records the actual state and updates the task, specification, or completion record before one corrected handoff.

Do not retry an unchanged task.
Do not escalate because a task is a follow-up task.
Escalate to the owner or a broader investigation only when the targeted search cannot establish the state or reveals a wider contradiction.

### Check a question or a claim

1. Run the hand-back checker. It uses no model calls.

    ```sh
    python3 -I .agents/skills/team-workflow/scripts/check_handback.py HAND_BACK_FILE --task TASK_FILE --session SESSION_FILE
    ```

    The session file is the Claude Code or Codex session file of the run. The usage report finds it. For each **Done** result, give `--base` with the base commit of the handoff. The checker then fails a change to a protected test file, a new skip marker, and a missing **Acceptance:** line. It prints the changed lines for the **Done record:** line. `--help` lists each check.

2. Read the claim or the question. When the task already gives the fact, reject it. Send the task back to the same tier one time, with a pointer to the fact. After a second rejected hand-back, raise the tier, so that the build does not stop.
3. Record each rejected question or claim in the **Work log** of the task, with the tier of the agent: `Rejected <Question or Escalated> (t0): <reason>`. The usage report counts it for that tier only.

### Answer a question

1. The coordinator knows the full app and the feature spec. Write the question and the answer in **Questions** in the task file:

    ```markdown
    **Q1** (t0, 2026-12-15) Gap: "Save the task with its title." The task gives no result for an empty title.
    Answer (coordinator): Return 422 with `title_required`. Added to **Errors**.
    ```

2. Also write the fact in the body of the task, such as in **Data and examples** or **Errors**. The body gives the current facts. **Questions** gives the history.
3. The answer is a new fact. Send the task back to the same tier, in the same worktree, so that the work stays.
4. When an answer changes a requirement, use the [scope-gap procedure](plan.md#scope-gaps). Keep the approved spec intact during the build.
5. Decide the answer yourself when it is a detail, a name, an order, or a format. Ask the owner only when the answer is a product, money, or security decision. Do not give the question to a higher tier.
6. Each task has a maximum of 2 questions, for all tiers together. After 2 questions, raise the tier. Your answer is final. A question that argues with an answer is a rejected question.
7. Each answered question shows a fact that the task file did not give. Record a Specification lesson. The `team-workflow` skill's `references/lessons.md` has the steps.

## Split a failed task

**Goal:** a failed task stays at its tier when smaller parts of the work can pass.

A developer gets one try at a task. When acceptance tests fail, the coordinator first makes a brief review of the failure output and the relevant task and feature requirements. Look at the affected code, test, or dependency only as needed to identify the likely cause. Do not start a separate review agent or run more tests solely for this step. Tests run only on request or at milestone end.

Correct the actual cause or send it to the appropriate owner. Requirements control if code and tests disagree. When the cause is unclear, record what is known and give a focused follow-up to the appropriate agent. Split the task only when the evidence indicates that smaller parts will help; do not split merely because a test failed. An **Escalated** result with the claim `Test fails` gets the same review. The coordinator decides without asking the owner.

When one test fails and the others pass, check that test against the rule in the task first. A wrong expected value is a task defect, not a developer failure. Fix the test, and do not count the run against the tier.

A test with no result is NOT RUN, not failed. Example: a crash in other code stopped the run before the test reported. Do not split the task or start a new run for it. At the next test run, run the task's tests alone.

Each test can fail at the same time, or the test run can stop at its time limit. Then look for a shared crash or hang before a split. Give the relevant failure output to the appropriate agent. That run counts in the run limit.

1. Split the work into 2 or 3 parts. Each part is one function or one step of the result. Example: a long validation function becomes one helper for each group of rules.
2. In **Changes**, write each part as `Part 1:`, `Part 2:`, and so on. Give the function of each part, with its types, its inputs, and its outputs.
3. Add a test for each part to the acceptance test file. Do not change or remove the acceptance tests of the task.
4. Give each part to a new agent of the same tier, in order, in the same worktree. The handoff gives only the work of that part.
5. Do not tell a developer that a split is possible. A developer that knows can hand back early to get one.
6. The parts of one split count as one developer run in the run limit. See "Run limit" in the `team-workflow` skill's `references/coordinator.md`.
7. Split a task one time only. When a part fails, raise the tier of the task. Do not split the part again. The higher tier gets the full task, with the parts.
8. Keep the parts in the task file. Do not write a file for a part. The task checker and the usage report read each file in `tasks/` with the task ID at the start. They read it as that task.
9. Save the hand-back of each part as `.agents/runs/<task ID>/hand-back-developer-part<n>.md`, such as `hand-back-developer-part2.md`. Do not replace the hand-back of the first try.
10. Record the split and each part in the **Work log**. Keep each row, also for a failed part:
    - `Split into 2 parts (t0): <the test that failed>`
    - `Part 1 of 2 (t0): Done`
    - `Part 2 of 2 (t0): Failed: <the test that failed>. Raised to t1.`
11. A split shows that the first try of the tier failed. The probation of the tier counts the task as not clean. See `usage_report.py --probation` in the `team-workflow` skill.

## Minor repair after a model attempt

The supervisor may directly repair a minor omission only after the assigned local or smaller model attempted the reasonably scoped task.
The repair must be bounded, understood, and more economical than documenting and reassigning it.
A small task alone does not route work to the supervisor.

The supervisor must identify the omission against the task and requirements.
The supervisor must preserve normal product, security, privacy, approval, validation, and review rules.
The supervisor must record the original attempt and the repair.
Use normal escalation when the repair needs investigation, a design decision, or broader work.

## Raise the tier

1. An agent stops when the work is above its tier. The agent hands back an **Escalated** result with a claim. See "Questions and escalation claims".
2. When the claim passes the check, give the task to the next tier up.
    Do the same when a part of a split task fails. See "Split a failed task".
3. Give a failed `t3` task to `t4` only when the task matches row 1 of the tier rules above.
    For each other failed `t3` task, add facts to the task. Tell the owner what you did, after.
4. Change the **Tier:** line of the task. Add a row to the **Work log** with the reason.
5. Do not give the task again to the same tier without a new fact in the task.
6. Do not lower the tier of a task after work starts.
7. When 2 or more tasks of one tier fail in a feature, tell the owner. The tier rules or the task files can need a change.

## Choose the runtime of a task

**Goal:** the coding work goes to the runtime with the most usage left. Claude Code and Codex have separate usage limits.

The `runner` of each tier in `models.json` names the runtime that codes the tasks of that tier: `claude` or `codex`.
The runner applies to developer work only. Reviews, QA, and security work stay with the role agents of the coordinator's runtime.
Exception: the `security-validator` runs in the other runtime from the `security` agent. The `security-review` skill's `references/validation.md` has the rule.

Each coding-agent run has a 15-minute limit, at every tier and in either runtime. The coordinator monitors the elapsed time and stops the run at the limit. When the runtime does not support cancellation, stop dispatching dependent work and report the block. This limit is separate from the limit for each mechanical Python test file.

Stop a coding run early when it is stuck repeating the same answer or file content without progress. Repeated output alone is not proof of a stall. Preserve the session and work, record the reason, and revise or split the task before another run. A timeout or stalled run is unsuccessful; do not claim the task is Done. Follow the run and tier limits when you retry. Do not run tests unless the owner requests them or a milestone test is due.

1. When the runner is the coordinator's runtime, give the task to the developer agent of the tier, such as `developer-t1`.
2. When the runner is the other runtime, run the command for that runtime from `runners` in `models.json`.
    - Run the command in the task's own worktree.
    - Replace `{model}` with the model of the tier for that runtime. Replace `{agent}` with the developer agent of the tier.
    - For Codex, when the tier sets `codex_effort`, add `-c model_reasoning_effort="<effort>"`.
    - Start the command with a 15-minute time limit. Example: `perl -e 'alarm shift; exec @ARGV' 900 codex exec ...`. For Claude Code, also add `--max-turns 100`.
    - Give the handoff text to the command. Start the handoff with this line: "Follow the developer instructions in `.codex/agents/<agent>.toml`." Codex cannot start a named agent from the command line.
    - When the task changes interface code and the project has `docs/project/patterns.md`, add this line to the handoff: "Read `docs/project/patterns.md` before you change interface code."
3. The Claude Code hooks do not run for a Codex run. The hooks do not apply the developer limits. The guard does not make Codex read the pattern register first.
    After the run, run `git status --porcelain` in the worktree. Each changed file must be in the task's **Changes**.
    Discard each other change, and report it to the owner.
4. The other runtime can be missing, logged out, or out of usage. Then give the task to the developer agent of the tier. Tell the owner.
5. The checks, and the merge review stage, check the code the same for each runtime.

## Run a `t0` task

1. Use the `t0` runner. If `models.json` has no `t0` runner, use the `t1` runner. If it has no `t1` runner, use the `t2` runner.
2. When the command is set, run it on the task's branch. Give the handoff text to the command.
    When only one agent edits files, use the configured project checkout if `git status --porcelain` is empty.
    If that checkout has changes, use a separate configured worktree. Keep the existing changes.
    When agents edit files at the same time, give each its own worktree.
    Before dispatch, check that the selected checkout has the framework files and Claude Code settings.
    Add the text of `.agents/agents/developer/guided.md` to the handoff. The `t0` model gets the guided steps from the handoff.
    For interface code, add the pattern-register line from step 2 of "Choose the runtime of a task" to the handoff.
3. The `t0` session is not a role agent, so the role limits of the hooks do not apply to it. The usage report reads the session file of the run.
    After the run, run `git status --porcelain` in the developer's checkout. Each changed file must be in the task's **Changes**.
    Discard each other change, and report it to the owner.
4. The checks and the `reviewer` agent check `t0` code the same as other code.

### Example command: a local model through Ollama

Ollama 0.14 and later accepts Claude Code requests. The owner must approve the install of Ollama and of each model first. Give the dependency report from the `dependencies` skill.

```sh
ANTHROPIC_BASE_URL=http://localhost:11434 ANTHROPIC_AUTH_TOKEN=ollama ANTHROPIC_API_KEY="" claude -p --model qwen3-coder
```

1. A local model needs memory for a large context. Set `OLLAMA_CONTEXT_LENGTH` to 32768 or more. Claude Code sends long instructions with each request.
2. A local model does not fall back to a cloud model. When Ollama does not answer, the run fails. Report the run as NOT RUN, and give the task to `developer-t1`.
3. The `t0` runner is codex. This local-model example is an option only. No tier uses it by default. Code reviews run on `t0` by default, and a frontier reviewer runs only when the owner asks. Local models do multi-step tool work less reliably than cloud models. Check each review finding against the file.
