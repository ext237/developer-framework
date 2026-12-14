# Full security audit

**Goal:** find the weaknesses in a full codebase that exists, such as a client site or a plug-in that had no security review. A per-change review cannot find them.

A full audit uses Cloudflare's `security-audit` skill as its engine (MIT license). Our rules wrap it: the proof rules and the validator in [validation.md](validation.md), private records, and a local copy only.

## Rules

1. The owner starts each audit, and names the codebase and the commit. An agent never starts an audit on a schedule.
2. Schedule: one full audit for each codebase. After that, an incremental audit of the changed code before each release to a client. An incremental audit costs about one fifth of a full audit.
3. The owner sets a time or cost limit at the start. Stop at the limit. A full audit of a medium codebase can take 1 to 2.5 hours. It can use the full 5-hour limit of a Claude plan.
4. Audit only a local or disposable copy. Never a live site.
5. Keep the reports private. Never put them in a public issue or in the project's Git history. They list weaknesses that are not fixed.
6. Do not use the skill's mode that runs the target code. It needs a sandbox that the operating system enforces. Use it only when the owner approves a sandbox.
7. The skill's dependency check sends the names and versions of public packages to OSV and the package registries. Ask the owner before that step.

## Install the skill

1. Use the commit that `tools.json` names. The owner approved that commit after a dependency review. Use the `dependencies` skill before you change it.
2. Clone the repository, and check out that commit: `git clone https://github.com/cloudflare/security-audit-skill` then `git -C security-audit-skill checkout <commit>`.
3. Copy `skills/security-audit` into the skills folder of the runtime, such as `~/.claude/skills/`. Use a copy, not a link. A link can mix two versions during an audit.
4. Keep the skill outside the project folders. The framework folders ship with no project, and the audit skill is not a project file.

## Steps

1. Confirm the codebase, the commit, the local copy, and the limit with the owner.
2. Read the last audit report of the codebase, if one exists. The skill also reads the findings of its earlier runs.
3. Run the skill: full audit mode for the first audit, and incremental mode after that. Give it an output folder outside the project.
4. Map the verdicts of the skill to the statuses in [validation.md](validation.md):
    - `confirmed` to Reported;
    - `needs_validation` to Unconfirmed;
    - `rejected` to Rejected, with its reason as the evidence.
5. For each Reported finding, the `security` agent writes the proof test in the local copy. Then the `security-validator` checks it.
6. Record each open finding with the `defects` skill, in a private place.
7. Write the report with the `security-review` report format. Include:
    - the threat summary of the skill's recon;
    - the findings, with their statuses;
    - the coverage record;
    - the **Not tested** list. Put the third-party library code in it: the skill does not read it.
8. Resume an audit that stopped at its limit from its output folder. Do not start it again.
