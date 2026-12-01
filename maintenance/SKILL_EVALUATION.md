# Skill evaluation

Test the source catalog and the installed skill folders before runtime evaluation.
Run the reusable checker and focused regression tests from the source repository root.

```sh
python3 framework/standards/shared/tools/check_skills.py --catalog framework/standards/shared/skill-catalog.json --skill-root framework/skills --all --json
python3 -m unittest discover -s maintenance/tests -p test_skill_routing.py
```

## Runtime evaluation

Use a disposable installed project and a fresh session for each case.
Use the selected Codex or Claude Code version and the approved project skill root.
Test explicit skill invocation and automatic discovery separately.
Record actual activation or file-read events, model version, inputs, outputs, and findings.
Record NOT VERIFIED when the runtime does not expose the required evidence.
Do not infer activation from a successful output or a worker statement.

| Assignment | Required skills |
| --- | --- |
| Draft a requirement | asd-ste100, requirements-writer |
| Split a requirement into tasks | asd-ste100, task-decomposition |
| Draft an agent instruction | asd-ste100 |
| Draft a QA case | asd-ste100, qa-verification |
| Execute an unchanged QA case | environment-preflight, qa-verification |
| Draft a security procedure | asd-ste100, security-review |
| Review code without writing controlled documents | code-review |
| Explain a complex function in comments | General writing comment rules; no mandatory ASD-STE100 skill |
| Verify delivery evidence | delivery-verification |

Include a combined assignment to verify the union of its required skills.
Remove one required skill to verify that preflight blocks affected work.
Inspect the output with applicable checks and independent review.
Compare the observed activation with the expected selection.
Record any unexpected activation and improve the catalog or skill description.
Repeat the affected cases after a change.
Do not claim runtime verification from the static checker alone.
