# Model tiers

**Goal:** each task goes to the lowest-cost model that can do the task correctly. Only the code that enforces security, and high-risk code, gets the most expensive model.

A tier is a level of model strength. `t0` is the weakest. `t4` is the strongest.

## Where the model names are

`.agents/agents/models.json` is the only file that names a model.
It gives the model for each tier, and the tier of each role agent.
Each tier can also set the reasoning effort for each client. An empty effort uses the default of the client.
Do not set the highest efforts, such as `max` or `ultra`, in a tier. They use much more of the usage limits.
Write the tier in tasks, handoffs, and documents. Never write a model name there.

When a model name changes, the owner edits `models.json`. Then run the agent builder again:

```sh
python3 -I .agents/agents/build_agents.py --source .agents/agents --skills .agents/skills --root . --write
```

Add `--project-skills` with the language skills, such as `python,react`. Setup gives that list. Find it in `.agents/setup.json`.

## The tiers

| Tier | Strength | Agents | Work |
| --- | --- | --- | --- |
| `t0` | Simple. A local model. | The `t0` command in `models.json` | Stubs, scaffolding, renames, moves, and simple code that copies a pattern in the project |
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
    - runs in more than one thread or process at the same time, on shared data.
2. `t3` when the task covers a requirement with the `[security]` tag, and does not match row 1.
    Example: a screen that shows the "Access denied" message. The permission check itself is a separate `t4` task.
3. `t3` when the task needs design decisions in 2 or more modules.
    Also `t3` when the task changes a function that 3 or more features call.
4. `t0` when each of these is true:
    - the task changes 1 or 2 files;
    - **Changes** gives the full signature of each function;
    - the work is stubs, scaffolding, a rename, a move, a format change, or code that copies a named file in the project;
    - the task adds no package and changes no data.
5. `t1` when each of these is true:
    - the task changes 4 files or fewer;
    - **Changes** gives each function with its types;
    - **Data and examples** gives each input and its output;
    - the task adds no package, changes no database schema, and changes no function that other features call.
6. `t2` for each other task.

Size is not the test. A rename in 200 files can be `t0` with a script. A 10-line change to a login check is `t4`.

A `[security]` tag alone does not make a task `t4`. The tag sets the lowest tier to `t3`. Only the code that enforces the control is `t4`.
When a task has a small `t4` part, make the `t4` part its own task. Then the rest of the work stays at a lower tier.

## Write the tier

1. Write the tier in the **Tier** column of the task map.
2. Write the tier and one reason on the **Tier:** line of the task file. For example: `**Tier:** t1. Two files. Changes gives each function with its types.`
3. When the map and the task file do not agree, the task file wins. Correct the map.
4. Never set a task below `t3` when the task covers a `[security]` requirement. The checker fails a Ready task that does.
    The checker does not choose between `t3` and `t4`. The author uses the rules above, and the reviewer checks the choice.
    A lower tier for such a task weakens a control. It needs the owner's written approval.

## Tiers for other work

| Work | Tier |
| --- | --- |
| A REQ, and a task map | `t3`. Tell the owner when the main session uses a lower tier. |
| QA cases | `t2`, with the `qa` agent |
| SEC cases, and each security review | `t3`, with the `security` agent. For `t4` code, `security-t4`. |
| A task file | `t2` |
| The reader of the ready check | The tier of the task. See [ready.md](ready.md). |
| Code comments | `t2`. The reviewer compares each comment with the code. |
| The review of a change | `t2` with `reviewer`. For a `t3` or `t4` task, `reviewer-t3`. |

## Raise the tier

1. An agent stops when the work is above its tier. The agent hands back the reason.
2. When the agent stops, give the task to the next tier up.
    Do the same when its change fails the acceptance tests at hand-back.
3. Give a failed `t3` task to `t4` only when the task matches row 1 of the tier rules above.
    For each other failed `t3` task, stop and tell the owner. Split the task, or add facts to the task.
4. Change the **Tier:** line of the task. Add a row to the **Work log** with the reason.
5. Do not give the task again to the same tier without a new fact in the task.
6. Do not lower the tier of a task after work starts.
7. When 2 or more tasks of one tier fail in a feature, tell the owner. The tier rules or the task files can need a change.

## Choose the runtime of a task

**Goal:** the coding work goes to the runtime with the most usage left. Claude Code and Codex have separate usage limits.

The `runner` of each tier in `models.json` names the runtime that codes the tasks of that tier: `claude` or `codex`.
The runner applies to developer work only. Reviews, QA, and security work stay with the role agents of the coordinator's runtime.
Exception: the `security-validator` runs in the other runtime from the `security` agent. The `security-review` skill's `references/validation.md` has the rule.

1. When the runner is the coordinator's runtime, give the task to the developer agent of the tier, such as `developer-t1`.
2. When the runner is the other runtime, run the command for that runtime from `runners` in `models.json`.
    - Run the command in the task's own worktree.
    - Replace `{model}` with the model of the tier for that runtime. Replace `{agent}` with the developer agent of the tier.
    - For Codex, when the tier sets `codex_effort`, add `-c model_reasoning_effort="<effort>"`.
    - Give the handoff text to the command. Start the handoff with this line: "Follow the developer instructions in `.codex/agents/<agent>.toml`." Codex cannot start a named agent from the command line.
    - When the task changes interface code and the project has `docs/project/patterns.md`, add this line to the handoff: "Read `docs/project/patterns.md` before you change interface code."
3. The Claude Code hooks do not run for a Codex run. The hooks do not apply the developer limits. The guard does not make Codex read the pattern register first.
    After the run, run `git status --porcelain` in the worktree. Each changed file must be in the task's **Changes**.
    Discard each other change, and report it to the owner.
4. The other runtime can be missing, logged out, or out of usage. Then give the task to the developer agent of the tier. Tell the owner.
5. The checks and the review stage check the code the same for each runtime.

## Run a `t0` task

1. When the `t0` command in `models.json` is empty, give each `t0` task to the runner of `t1`.
2. When the command is set, run the command in the task's own worktree. Give the handoff text to the command.
    For interface code, add the pattern-register line from step 2 of "Choose the runtime of a task" to the handoff.
3. The `t0` session is not a role agent, so the role limits of the hooks do not apply to it. When Git does not track the framework files, the worktree has no hooks. The usage report reads the session file of the run.
    After the run, run `git status --porcelain` in the worktree. Each changed file must be in the task's **Changes**.
    Discard each other change, and report it to the owner.
4. The checks and the `reviewer` agent check `t0` code the same as other code.

### Example command: a local model through Ollama

Ollama 0.14 and later accepts Claude Code requests. The owner must approve the install of Ollama and of each model first. Give the dependency report from the `dependencies` skill.

```sh
ANTHROPIC_BASE_URL=http://localhost:11434 ANTHROPIC_AUTH_TOKEN=ollama ANTHROPIC_API_KEY="" claude -p --model qwen3-coder
```

1. A local model needs memory for a large context. Set `OLLAMA_CONTEXT_LENGTH` to 32768 or more. Claude Code sends long instructions with each request.
2. A local model does not fall back to a cloud model. When Ollama does not answer, the run fails. Report the run as NOT RUN, and give the task to `developer-t1`.
3. Use a local model only for `t0` tasks. Local models do multi-step tool work less reliably than cloud models.
