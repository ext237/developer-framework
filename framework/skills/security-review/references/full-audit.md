# Full security audit

**Goal:** find the weaknesses in a full codebase that exists, such as a client site or a plug-in that had no security review. A per-change review cannot find them.

A full audit uses Cloudflare's `security-audit` skill as its engine (MIT license). Our rules wrap it: the proof rules and the validator in [validation.md](validation.md), private records, and a local copy only.

## Rules

1. The owner starts each audit, and names the codebase and the commit. An agent never starts an audit on a schedule.
2. Schedule: one full audit for each codebase. After that, an incremental audit of the changed code before each release to a client. An incremental audit costs about one fifth of a full audit.
3. The owner sets a time or cost limit at the start. Stop at the limit. A full audit of a medium codebase can take 1 to 2.5 hours. It can use the full 5-hour limit of a Claude plan.
4. Audit only a local or disposable copy. Never a live site. When you can, run the audit session in a disposable container or VM. The skill's `containers/` folder has a Docker kit.
5. Keep the reports private. Never put them in a public issue or in the project's Git history. They list weaknesses that are not fixed.
6. Do not use the skill's mode that runs the target code. It needs a sandbox that the operating system enforces. Use it only when the owner approves a sandbox.
7. The skill's dependency check sends the names and versions of public packages to OSV and the package registries. Ask the owner before that step.
8. An incremental audit reads only the code that changed. It can miss a weakness in code that the change did not touch: Cloudflare measured 2 misses in 69 findings. Tell the owner the date of the last full audit. The owner decides when to run a new one.

## Install the skill

1. The skill needs Node.js 18 or later and Git.
2. Use the commit that `tools.json` names. The owner approved that commit after a dependency review. Use the `dependencies` skill before you change it.
3. Clone the repository, and check out that commit: `git clone https://github.com/cloudflare/security-audit-skill` then `git -C security-audit-skill checkout <commit>`.
4. Make an audit folder outside each project: `~/security-audit/`. Copy `skills/security-audit` into `~/security-audit/.claude/skills/`, and into `~/security-audit/.agents/skills/` for Codex. Use a copy, not a link. A link can mix two versions during an audit.
5. Do not install the skill in `~/.claude/skills/` or in a project. Then its description loads in each session, and it competes with this skill.
6. Put the local copy of the codebase in a subfolder of the audit folder. Start each audit session in the audit folder.

## Steps

1. Confirm the codebase, the commit, the local copy, and the limit with the owner.
2. Read the last audit report of the codebase, if one exists. The skill also reads the findings of its earlier runs.
3. Run the skill: full audit mode for the first audit, and incremental mode after that. Give it an output folder outside the project.
4. Copy the results of the skill into the findings file of [validation.md](validation.md):
    - `confirmed`: the `security` agent writes the proof test in the local copy. Then the finding is Reported, and the `security-validator` checks it.
    - `needs_validation`: put it under **Ideas not proved**. When the `security` agent writes a proof test for it, it becomes Reported.
    - `rejected`: put it in the report under **Rejected by the audit**, with the reason of the skill. It is not a finding. Give each one with Critical or High impact to the owner, who reads the reason.
5. The validator rules apply to each Reported finding. Only the owner rejects a Blocking, Critical, or High finding.
6. Record each open finding with the `defects` skill, in a private place.
7. Write the report with the `security-review` report format. Include:
    - the threat summary of the skill's recon;
    - the findings, with their statuses;
    - the **Rejected by the audit** list;
    - the coverage record;
    - the **Not tested** list. Put the third-party library code in it: the skill does not read it.
8. Resume an audit that stopped at its limit from its output folder. Do not start it again.
