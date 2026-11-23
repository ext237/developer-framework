# Selective standards setup

This document records the agreed setup workflow for the new framework layout.
The existing repository setup entry point requires a later migration to activate this workflow.
Framework sources live under `framework/standards/`. Install selected content under the target project's `standards/`.

## Begin and record progress

Confirm the target repository or local directory and available access.
Inspect existing instructions, technologies, conventions, and test tools.
For Git projects, create a `standards-startup` branch before adding setup files.
Use a distinct branch name if that name already belongs to another setup.
For local projects, use the accessible directory and a recoverable change history.

Create `standards/asdst-project.jsonc` before the interview.
Include every setup step, a plain-language question, available choices, and an unanswered value.
Place commented choices directly inside answer arrays.
Use a JSONC parser configured for comments and trailing commas.
An empty answer array means unanswered.
Define explicit none or not-applicable options where meaningful.

Cover target identity, technologies, conventions, roles, approvals, document paths, tools, and acceptance checks.
Record inspected facts, decisions, open questions, selected sources, expected files, and completion status.
Save progress after each decision and completed step.

## Complete the interview

Ask only for information inspection cannot reliably establish.
Accept manual edits, conversational answers, or both.
Reread the latest saved file when the developer reports a change.
Preserve valid answers and ask about gaps or conflicts.
For each role choice, explain its responsibility in plain language.
Supervisor means the agent that assigns tasks and checks the results.
Review agent means a separate agent reviewing work it did not author.
Multiple eligible approvers means any listed role may approve.
Ask separately when all listed approvals are required.
Require independent authorship for agent approval.

Answer side questions and resume at the saved next step.
Resolve routine choices within the developer's authorization.
Keep recommendations and material unresolved choices visible.

## Approve and assemble

Present the selected files, tools, existing-file edits, and unresolved decisions.
Obtain approval for the concrete installation plan.
Reuse reviewed source wording and tailor project paths, commands, roles, and approved exceptions.
Install only selected resources and their document or executable dependencies.
Give each role an AGENTS.md entry point and task-specific reading instructions.
Reconcile the target's root AGENTS.md with existing instructions.
Record approved document paths and apply them to the installed shared guide.
Keep role-specific tools with their role. Keep reused tools under standards/shared/.
Document each tool's purpose, prerequisites, command, working directory, execution location, outputs, and limitations.
A tool may run in an agent workspace, a developer checkout, or CI when that environment meets its requirements.

## Verify and resume

Compare installed files with the approved plan.
Check relative links, selected dependencies, commands, and applicable execution results.
Record missing access, failed checks, and unexecuted checks.
Mark setup complete only when each required item has verified evidence.
Record the source revision and installed revision.
Provide the developer with the result and remaining actions.
Use the approved integration process.

Test resumption by opening a fresh session with the saved files.
Confirm the next unfinished step and preserve earlier decisions.
A complete setup record must support this recovery without the original chat history.
