# Technology Guide Index

Read each guide that applies to the assigned code, tests, or interfaces.
Technology guides add specific rules to the selected role and shared guides.

## Select retained guides

Use only the technology guides present in this directory and needed by the active project.
Read each selected guide's dependencies before applying its coding rules.
If a project manager removes a technology guide, remove any dependent guide that is no longer needed.
Do not apply a missing technology guide's conventions to unrelated code.
Approved project requirements control business behavior and runtime compatibility.

## Source size and complexity checks

Run `python3 standards/shared/tools/check_code_structure.py <changed-source-paths>` on changed code.
The command checks PHP, Python, JavaScript, and TypeScript function bodies.
Source types without a supported parser require approved native checks.
A language-specific parser may require a separately approved dependency.
Do not install a new parser without the human project manager's approval.
The command marks unhandled source types for separate review.
A missing checker is NOT VERIFIED, not PASS.
The independent reviewer must assess cohesion, nesting, duplicate logic, and code ownership.

## File layout requirements

Read the file ownership rules in `../coding.md` before placing files.
Every technology guide has two file-placement sections:

- **Platform and toolchain rules:** Follow required names, paths, and file formats.
- **Project conventions:** Use these names when the toolchain permits a choice.

For every new file, identify its owner, full path, and applicable naming rule.
Preserve approved paths in an existing project when they meet native requirements.
Check imports, routes, build metadata, and public contracts before a file move.
Do not add competing asset directories or generic utility folders.
Run `python3 standards/shared/tools/check_project_layout.py` after changing the file tree.
Review the native filenames manually. The generic checker cannot verify them.

## Source naming and formatting

Every technology guide identifies native identifier rules and project conventions.
Read `../coding.md` for the shared style acceptance rules.
Use `.editorconfig` for shared text encoding and line endings.
Use the selected technology guides for indentation and approved native formatter configuration.
Use approved native formatter settings for braces, quotes, and line wrapping.
Run the language formatter and naming linter in check mode before review.
Keep framework and generated symbol names unchanged without approved migration.
Do not use style preferences from a previous agent session.
A formatter pass does not prove that a name describes the correct behavior.

## Installation and task reading

Install only guides for the detected languages, frameworks, interfaces, and deployment platforms.
Confirm supported versions, existing configuration, and approved conventions before tailoring rules.
Resolve conditional dependencies only when their stated feature applies.
Keep one authoritative guide. QA and security agents read its applicable test and boundary sections by link.
The document writer reads relevant contracts when drafting affected requirements and checks.
Examples show conventions. They do not authorize features, dependencies, or a project-wide refactor.
Preserve native requirements and existing approved conventions. Apply selected defaults to new work.
Record approved deviations and unresolved conflicts in the setup record.

Commands in these source guides assume the selected tools are installed under `standards/shared/tools/`.
Run them from the target project root, or use the approved custom installation path.
During installation, reconcile commands with the recorded execution environment and actual installed dependencies.
Run tools on the approved computer, agent workspace, or CI runner. An LLM cannot execute a script in memory.
Record actual results and bind them to a Git revision or directory manifest with content hashes.
