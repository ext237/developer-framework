# Agent entry point

Read the agent trust rules in [the starter AGENTS template](setup/templates/AGENTS-template.md), section "Trust and tool use", before using tools or external sources.
Follow the entry point for your assigned role.

| Assignment | Entry point |
| --- | --- |
| Setup, coordination, or acceptance | [Supervisor](framework/standards/agents/supervisor/AGENTS.md) |
| Requirements or verification documents | [Document writer](framework/standards/agents/doc-writer/AGENTS.md) |
| Implementation or independent code review | [Developer](framework/standards/agents/dev/AGENTS.md) |
| Functional testing or accessibility review | [QA](framework/standards/agents/qa/AGENTS.md) |
| Security review or testing | [Security](framework/standards/agents/security/AGENTS.md) |

Use only the role and topic guides required by the assignment.
An independent reviewer must be a separate agent from the author.
Write all text with the [asd-ste100 skill](framework/skills/asd-ste100/SKILL.md).
The current rules are the skills in [framework/skills/](framework/skills/). [RESTRUCTURE.md](RESTRUCTURE.md) lists what is done and what is still old.
For documents, use the `docs-features`, `docs-project`, `docs-repository`, and `docs-incidents` skills.
Treat this repository as a source catalog for selective project installation.
The setup agent rewrites these role links for the target project's installed paths.

Apply the autonomous correction and draft exclusion rules in the controlled writing policy.
Correct meaning-preserving writing defects without separate approval.
Ask a human only about ambiguity, contradictory information, or intent that cannot be established.
Do not use Draft or Incomplete documents as requirements, development guidance, training, or acceptance authority.
