# Security findings: proof and validation

**Goal:** each security finding is proved or disproved with evidence. A false finding does not waste the developer's time. A real weakness is never argued away.

Two agents work on each finding. The `security` agent finds the weakness and proves it. The `security-validator` agent tries to disprove it.
Write the findings in `.agents/runs/<task ID>/security-findings.md`. Copy [../assets/security-findings-template.md](../assets/security-findings-template.md), and replace each part in [square brackets].
Check the file with `python3 -I .agents/skills/security-review/scripts/check_findings.py <file>` before each hand-back.

## Finder rules

1. Name the attacker and the trust boundary that breaks. Example: "A logged-in user without the editor role. The boundary is the permission check of the update endpoint."
2. Write a proof-of-concept test in the security test folder. Run it on the unchanged code. It must fail, because the weakness exists. Record the commit in **Fails on**.
3. Give a proposed fix in words. The developer writes the fix. You do not edit source code.
4. Give each finding a key with 3 parts: the file, the function, and the weakness type. Example: `src/api.php / update_task / Authorization`.
5. An idea that has no proof test is not a finding. List it under **Ideas not proved**, with the reason. The validator does not check ideas.
    List 3 ideas or fewer in each review. Put them only in the findings file. An idea is not a notice, a task, or a requirement.
6. Never change source code to make an exploit work. A proof that needs changed source code is not a proof.

## Validator rules

1. Run each proof test on the commit in **Fails on**. Then try to disprove the finding. Read the code path from the attacker's input to the protected action.
2. Never file a finding of your own. Write a weakness that you notice under **For the security agent**, in one line.
3. Never edit source code, tests, or SEC documents. Write only in the run folder.
4. Set one status for each finding, with the table below.
5. To reject a finding, give evidence. Evidence is a test that shows the attack is refused. The exact line that stops the attack is also evidence. "I could not reproduce it" is not evidence.
6. When you can prove nothing in either direction, set **Unconfirmed**. Never set **Rejected** without evidence.
7. For a Blocking finding, or a finding with Critical or High impact, set **Rejection recommended**, not **Rejected**. Only the owner rejects these findings.

## Statuses

| Status | Meaning | Who sets it |
| --- | --- | --- |
| Reported | The finder filed the finding, with the proof test. | `security` |
| Confirmed | The proof test fails on the unchanged code, and the validator found no evidence against the finding. | `security-validator` |
| Unconfirmed | The validator did not prove or disprove the finding. It stays open. | `security-validator` |
| Rejection recommended | The validator has evidence against a Blocking, Critical, or High finding. The owner decides. | `security-validator` |
| Rejected | The finding is false, with evidence. For a Blocking, Critical, or High finding, only the owner sets this status. | `security-validator`, or the owner |
| Disputed | The finder and the validator do not agree. | Either agent |
| Fixed | The proof test failed before the fix and passes after the fix. | `security`, on the fix commit |

## Coordinator rules

1. Start `security-validator` in the other runtime from the finder. Two different models have fewer of the same blind spots.
    - From Claude Code: run the `codex` command from `runners` in `.agents/agents/models.json`, in the validator's own working folder. Replace `{model}` with the Codex model of the validator's tier. When the tier sets `codex_effort`, add `-c model_reasoning_effort="<effort>"`.
    - Start the handoff with this line: "Follow the instructions in `.codex/agents/security-validator.toml`." For the `t4` copy, use `security-validator-t4.toml`. Then give the path of the findings file.
    - From Codex: run the `claude` command from `runners`. Set `{agent}` to `security-validator`, and `{model}` to the Claude model of the tier.
    - When the other runtime is missing, logged out, or out of usage, use the other tier copy. Do the same when the project has only one runtime. An example is `security-validator-t4` after `security` at `t3`. Write "Same runtime" in **Validator note**. Tell the owner.
2. After the validator hands back, run `git status --porcelain` in its working folder. Only files in `.agents/runs/` can change. Discard each other change, and report it to the owner. The Claude Code hooks do not run for a Codex run, so this check is the only limit there.
3. Give each Disputed finding, and each Rejection recommended, to the owner. Or give a Disputed finding to the validator at a higher tier. Never decide by a vote of the two agents.
4. Keep each Rejected finding in the file, with its evidence. Never delete it.
5. When a new finding has the key of a Rejected finding, from a different run, give it to the owner. Two independent finds show that the rejection can be wrong.
6. A finding is Fixed only when the proof test failed on **Fails on** and passes on **Passes on**. The `security` agent checks the two runs, as the `team-workflow` skill's Review stage step 7 says.
7. Record each finding that stays open with the `defects` skill, in a private place. A Rejected finding with evidence is not a defect. An Unconfirmed finding stays open.

## Full audits

For the results of a full audit, see [full-audit.md](full-audit.md).
