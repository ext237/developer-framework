# Restructure handoff

**Status:** In progress. Branch `restructure`, pushed to GitHub, and merged to `main` on 2026-12-02 as an interim merge. Work continues on `restructure`. Last updated 2026-12-03.

Read this file first when you resume the restructure. It holds the goal, the decisions, the layout, and the next steps.
Delete this file when the restructure merges.

## Goal

Make this repository a development framework that:

1. Gives an AI agent only the information it needs for the current task (progressive disclosure).
2. Lets a person find and organize each rule, by technology and by task.
3. Installs into a project only the skills that the project uses. The installed copies are not committed to the project.

The old layout (`framework-old/`) was organized by agent role (dev, qa, security, supervisor). Rules were copied across roles, agents loaded large files, and each project got everything.

## Repository facts

- GitHub: `ext237/developer-framework`. It was renamed from `developer-agents-standards`. It is private and is not a template.
- Local folder name is still `developer-agents-standards`.
- Work branch: `restructure`. It was merged to `main` on 2026-12-02 at the owner's request. Merge it again at the end, after the final step.

## Methodology

1. **Skills for topics, agent files for roles.** Each topic is one skill in the Agent Skills format: `SKILL.md`, then `references/`, `assets/`, `scripts/`, and `tools.json`. Each role (developer, reviewer, QA, security) is one source file in `framework/agents/`. It lists its skills and its access. The main session is the coordinator.
2. **Progressive disclosure.** The skill description is always loaded. The `SKILL.md` body loads when the skill applies. A reference file loads only for its task.
3. **Language skill plus framework skill.** A language skill (`php`) holds the language rules. A framework skill (`wordpress`) lists each rule it replaces in one table. All other rules come from the language skill.
4. **Standard reference names.** Each technology skill uses `review.md`, `security.md`, `testing.md`, and `coding-style.md`. The `code-review` and `security-review` skills read these files, so the review skills have no technology rules of their own.
5. **One home for each rule.** Do not copy a rule into a second file. Link to it.
6. **Controlled writing.** All skill text follows the `asd-ste100` skill: goal first, one instruction per sentence, no vague words. Run its checker on each changed file.
7. **Tools surface automatically.** Each skill lists its tools in `tools.json`. The `preflight` skill's script runs the `check` commands at setup and before work. Agents ask the owner to install missing tools; they do not install them.
8. **Migrate, then delete.** Build a new skill from the old content. Compare the two. Delete the old files only after the user approves.

The full skill format is in [framework/skill-format.md](framework/skill-format.md).

## Target layout

```text
/                          Critical files only: README, START_HERE, AGENTS.md, LICENSE, this file.
framework/
  skill-format.md          The rules for a skill folder and tools.json.
  skills/<name>/           One folder per skill. Flat: no nesting by category.
    SKILL.md               Frontmatter (name, description) and the always-needed rules.
    references/            Task-specific details. Loaded on demand.
    assets/                Files a project copies: templates, config files.
    scripts/               Checkers that agents run.
    tools.json             Tools the project needs, with check and install commands.
  profiles/<type>.json     Planned. Skill lists for a project type, such as wordpress-plugin.json.
  starter/                 Planned. Files that a new project receives.
framework-old/             Old content, not tracked by Git. Delete before the merge.
```

### Where a file goes

| The file is... | Put it in |
| --- | --- |
| A rule that an agent needs each time the skill applies | `SKILL.md` |
| A rule for one task, such as review, testing, or security | `references/<task>.md` |
| A template or a config file that a project copies | `assets/`, with `-template` in a template's name |
| A checker or a script | `scripts/` |
| A tool that the project must install | `tools.json` |
| Setup steps for one tool | `references/tools/<tool>.md` |
| Something every project gets at creation | `setup/templates/` |
| A skill list for a project type | `framework/profiles/` (planned) |

### How a project uses the framework (planned)

1. The project has `.agents/framework.json`: the selected skills or a profile.
2. A sync script copies only those skills into the project. The copies are in `.gitignore`.
3. Setup runs the `preflight` skill's script with `--setup` on the installed skills. The agent asks the owner about the missing tools.

## Status

### Done

| Skill | Commit | Contents |
| --- | --- | --- |
| `code-design` | `7794c37` | Function design by content signals, utility file rules, structure review |
| `php` | `7794c37` | PHP rules, security, testing, PSR-12, structure checker |
| `wordpress` | `7794c37` | Plugin and theme rules, WordPress.org readiness, Plugin Check |
| `asd-ste100` | `607f09c` | Controlled writing, document review with A/B/C options, writing checker |
| `docs-features` | `fde9292`, `f101668` | REQ, QA, SEC, UX folders, item IDs, traceability, templates, checker |
| `code-review` | `5db9a3f` | Procedure, general checks, findings format (Fix or Decision; Blocking, Major, Minor) |
| `security-review` | `5db9a3f` | Checklist, dependency review, security testing, ZAP guide |
| `web-testing` | `5db9a3f` | Playwright, axe, Lighthouse |
| `html`, `css`, `javascript` | `e91837c` | Full front-end skills; accessibility in `html`; JS structure checker |
| `css` typography and starters, `ui-components` (notice box) | `0c5226e` | From the user's CSS design standards file |
| `css` Flexbox and Grid layouts, naming-convention rule | `38125d4` | `flex-grid.md`, `layout-template.css`; no tables or iframes for layout |
| `web-testing` image checker | `2757030` | `scripts/check_images.mjs`, `references/images.md`; read-only |
| `ui-motion`, `ui-navigation`, `ui-charts`, `ui-hierarchy`; `ui-components` (7 more components); `web-testing` component test template | `131f1fa` | From the 38 old `ui-*` skills. Questions in `ui-questions.md`. |
| `ui-design` skill and platform map; theme, shadow, and layer tokens; theme switch; tree grid; D3 and chart levels | `081f8e1` | Answers to `ui-questions.md` Q1 to Q5 |
| `python`, `react`, `laravel`, `sql`, `cli`, `shell`, `powershell`, `http-api`, `csharp`, `swift`, `swiftui`, `apple-apps`, `windows-apps` | `9da1380` | From the 15 old technology guides. `ios` and `macos` merged into `apple-apps`. `api` became `http-api`, with an OpenAPI template and the API guide template. Python structure checker replaces `check_code_structure.py`. |
| Layout rule: 4-space indents, and a blank line and a comment before each major block; all files converted; `START_HERE.md` restructure note | `9da1380` | Rule in `code-design`. `asd-ste100` comments and `code-review` checks updated. WordPress keeps tabs, tab width 4. |
| Comment rule clarified: a block comment says what the block does for the task; a comment that only repeats the code is deleted | This commit | `asd-ste100` comments, `code-design` layout rule |
| `docs-repository` | This commit | Rules and templates for the root documents and guides. A "Before each commit" table keeps the documents in step with the code. `check_repo_docs.py` with `--since` and `--staged` replaces the old checker. A pre-commit hook template warns, or blocks in strict mode. `code-review` and `docs-features` link to the skill. |
| `docs-repository` commit rule: the agent checks the documents at each commit, also when a person wrote the code | This commit | Rules 9 to 11 in `SKILL.md` and the `AGENTS.md` line |
| `docs-incidents` | This commit | Intake, urgency, safe production actions, closing; record template in `docs/incidents/`; client notice templates |
| `docs-project` | This commit | Architecture document, decision records, design notes in `docs/project/`. Component boundary review rule in `code-design`. |
| `settings`; `ui-navigation` Settings page | This commit | Register in `docs/project/settings.md`. Each entry starts with the interface location path. Deployment configuration and secrets. |
| `preflight` | This commit | One script, two modes: `--setup` for all tools and the security review, session mode for tools and the workspace. Replaces `check_environment.py` and `check_project_layout.py`. Two Windows GUI tools are now `manual`. |
| Author rules match review checks | Uncommitted | `code-design` "Know the checks before you write code" and "Tests". `skill-format.md` rule: each review check has an author rule. |
| `performance`, `logging` | Uncommitted | From `performance.md`, `observability.md`, and `dev/logging.md`. Each has author rules in `SKILL.md` and matching `review.md` checks. |
| `maintenance/scripts/check_skills.py` | Uncommitted | Checks each skill: name matches the folder, description, links, and `tools.json` fields. A check must be a command, not a sentence. With a test. |
| `setup/templates/AGENTS-template.md` (moved from `framework/starter/`) | Uncommitted | Agent trust rules, the lines that skills add to a project's `AGENTS.md`, and who can merge |
| `definition-of-done` | Uncommitted | Final merge check: results for the exact commit, author does not merge, merge is not release. Test run folders in `.agents/runs/`, release test reports in `docs/releases/`, QA hand-off report. Replaces the custom JSON result schema. |
| `defects` | Uncommitted | Root cause first: trace the wrong value back to where it starts, and fix it there. Symptom patch table, temporary guard rules, records in `docs/defects/`, stop after two failed attempts. Root-cause rule in `code-design` and `code-review`. |
| Renames: `feature-docs` to `docs-features`, `repository-docs` to `docs-repository`, `incidents` to `docs-incidents` | This commit | The `docs-` prefix groups the document skills, as `ui-` groups the UI skills |
| `ui-notifications`: choice table for all notification types, toast, page banner, notification bell and panel, push notification rules | This commit | New. Links to the notice box, badge, and form errors. |
| `docs-tasks`: task map, task files with code facts and exact test values, ready check by a separate reader, `check_tasks.py` | This commit | Replaces `task-decomposition`, which made tasks with no facts. Task files go in the feature folder. `maintenance/tests/test_check_tasks.py`. |
| Role agents: `framework/agents/` (4 roles), `build_agents.py` for Claude Code and Codex, `team-workflow` skill, coordinator section in the starter `AGENTS` template | This commit | Replaces the old role entry files. `maintenance/tests/test_build_agents.py`. |
| Evaluation runs: `maintenance/scripts/run_evals.py`, `maintenance/test-project/`, `maintenance/evals/` | This commit | Real Claude Code and Codex sessions in a temporary copy of the test project. Cases are selected by the changed files. Results go to `evals/results.jsonl`. Replaces `SKILL_EVALUATION.md`. `.gitattributes` leaves `maintenance/` out of zip downloads. |
| `tools.json`, `skill-format.md` | `5db9a3f` | Tool lists in `php`, `wordpress`, `security-review`, `web-testing`; the skill format |


### Pending

1. Done: `setup/`. `install.py` makes a plan, installs with `--write`, and records each file in `.agents/setup.json`. An update keeps each file that the project changed. `interview.md` has the questions, `catalog.json` maps the answers to skills, and `START_HERE.md` points to `setup/README.md`. `maintenance/tests/test_install.py` tests the script, and `run_evals.py` builds its test project with the script.
   Still open:
   1. Codex ignores `.codex/agents/` until the owner trusts the project. For `codex exec`, the option is `--trust`. Check the exact step for the interactive app at the first real setup.
   2. The reviewer has Bash, so that it can run tests. Bash can still change files. When the owner wants a hard limit, add a permission rule or a hook in the project settings.
   3. Decide: does the release zip include `setup/`? `install.py` needs `framework/` beside `setup/`.
2. Done: `docs-repository`, `docs-tasks`.
3. Done: `maintenance/` review. New tests for `check_writing`, the structure checkers, `check_feature_docs`, and `check_repo_docs`. Six old test files deleted. The setup work adds tests for the setup scripts.
4. Answer Q6 (stage board drag and drop) and Q7 (tooltip anchor positioning) in `ui-questions.md`. Then delete the file.
   Then test the sidebar, tabs, tooltip, and chart assets in the dark theme. Only the notice, status pill, steps, tree grid, and theme switch are tested in it now.
5. Done: `docs-incidents`, `preflight`, `settings`, `defects`, `definition-of-done`, `docs-tasks`.
6. Rewrite the root files: README, START_HERE, AGENTS.md, PROJECT_MAP. Run `check_repo_docs.py` on the root: it now reports 21 broken links to old paths. Remove the temporary restructure note at the top of START_HERE. Decide on the other root files (see Decisions).
7. Image fixer for `web-testing`: an optional script, separate from the read-only checker. Limits: image files inside the repo only, never CMS uploads or live sites. It never overwrites; it writes WebP or AVIF and resized copies beside the original. Dry run by default. It prints the `srcset` markup. A person reviews the images before commit. Needs approval for `sharp`.
8. One rule for how findings become GitHub issues, in the process skills. The image checker, `code-review`, and `security-review` use it. Default: the agent drafts the issue and asks the owner, unless the project's `AGENTS.md` permits issues without asking.
9. Delete `framework-old/`. Commit the deletion of the old `framework/` files. Open the pull request.

## Old content map

`framework-old/` is not tracked. Each old file is still in Git history under its old `framework/` path.
About 150 old `framework/*` deletions are uncommitted on purpose. Commit them in the final step.

| Old content | New home | State |
| --- | --- | --- |
| `asd-ste100`, `requirements-writer`, `documentation-review` skills; writing standards; requirement, QA, and security templates; `check_php_structure.php`; `php.md`, `wordpress.md` | `asd-ste100`, `docs-features`, `php`, `wordpress` | Deleted |
| `code-review`, `security-review`, `dependency-review`, `qa-verification` skills; `dev/security.md`; `shared/dependencies.md`; `security/review.md`, `agent-input-checks.md`, `authorization-test-data.md`, `security-test-setup.md` | `code-review`, `security-review`, `web-testing` | Deleted |
| `shared/accessibility.md`, `html.md`, `css.md`, `javascript.md`, `typescript.md` | `html`, `css`, `javascript` | Deleted |
| `check_typescript_structure.cjs` | `javascript/scripts/check_js_structure.cjs` | Deleted |
| `check_code_structure.py` | `python/scripts/check_py_structure.py` | Deleted |
| `repository-documentation` skill, `shared/repository-documentation.md`, `repository-documents.md`, `repository-documentation-plan.json`, `check_repository_documentation.py` | `docs-repository` | Deleted |
| Other technology guides (15), `technologies/README.md`, `templates/technology-guide.md`, `shared/templates/api-guide.md` | One skill each; `apple-apps` for iOS and macOS; `http-api/assets/api-guide-template.md` | Deleted |
| `ui-*` skills (38) | `ui-components`, `ui-design`, `ui-motion`, `ui-navigation`, `ui-charts`, `ui-hierarchy`, `ui-notifications` (new) | Deleted |
| `architecture-boundaries.md`, `templates/architecture-decision.md`, `templates/component-boundaries.md` | `docs-project`; review rule in `code-design` | Deleted |
| `environment-preflight` skill, `dev/environment-preflight.md`, `check_environment.py`, `check_project_layout.py`, and their two maintenance tests | `preflight`, with `maintenance/tests/test_preflight.py` | Deleted |
| `agent-security.md` | `setup/templates/AGENTS-template.md` | Deleted |
| `performance.md`, `observability.md`, `dev/logging.md` | `performance`, `logging` | Deleted |
| `test-integrity.md`, `templates/test-coverage-finding.md` | `code-design` Tests, `code-review` general checks, `definition-of-done` | Deleted |
| `release-lifecycle.md` | `definition-of-done/references/release.md`; versions in `docs-repository`; API versions in `http-api` | Deleted |
| `verification-rules.md`, `verification-catalog.json`, `check_verification_catalog.py`, `check_documentation.py`, `tools/README.md` | Not needed. `check_writing.py` and `tools.json` replace the tools. | Deleted |
| `skill-routing.md`, `skill-catalog.json`, `check_skills.py` | Install facts in the setup plan (pending item 1). `maintenance/scripts/check_skills.py` checks the format of each skill. | Deleted |
| `task-decomposition` skill, `documentation.md`, `templates/implementation-task.md`, `doc-writer/AGENTS.md` | `docs-tasks`; names, status, and traceability in `docs-features`. The regression index `docs/qa/regression.md` is not kept. | Deleted |
| `delivery-verification` skill, `supervisor/delivery-gates.md`, `shared/test-execution.md`, `schemas/test-result.schema.json` | `definition-of-done`. QA and SEC Results tables keep a row for each run, for the performance and rework reviews. | Deleted |
| `defect-diagnosis` skill, `defect-management.md`, `templates/defect.md`, `check_defect_records.py` | `defects`. The event log format, the old ID format, its checker, and the success metrics are not kept. | Deleted |
| `settings-design` skill, `configuration-settings.md`, `templates/settings-registry.md` | `settings`; Settings page in `ui-navigation` | Deleted |
| `incident-intake` skill, `shared/incident-management.md`, `templates/incident.md` | `docs-incidents` | Deleted |
| Role entry files: `dev/`, `qa/`, `security/`, `supervisor/` `AGENTS.md`; `supervisor/integration.md`, `ci-checks.md` | `framework/agents/` (developer, reviewer, QA, security); `team-workflow`; coordinator in the starter `AGENTS` template | Deleted |
| `dev/coding.md`, `dev/implementation.md`, `qa/testing.md`, `qa/browser-testing.md`, `qa/browser-test-setup.md` | New rules in `code-design`: formatters, names, errors, rule order, classes and modules by job, and files. Matching checks in `code-review`. Other moved rules: `definition-of-done/references/test-scope.md`; tests before code in `docs-features` QA; 8 test areas in `security-review`; setup checks in `web-testing`; test folders in `team-workflow`. `PROJECT_MAP.md` and the old task-plan list are not kept. | Deleted |
| `project-initialization` skill, `skills/README.md` | Not a skill. The steps are in `setup/README.md`. `START_HERE.md` points to that file. | Deleted |
| `config/`, `asdst-project.jsonc` | `setup/templates/editorconfig` and `gitattributes`; the questions in `setup/interview.md`; the answers in `setup/answers-template.json` | Deleted |

## Working rules

1. Run checkers only on the files you changed. Run the full set once before the merge, including `python3 -I maintenance/scripts/check_skills.py`.
2. Writing check: `python3 -I framework/skills/asd-ste100/scripts/check_writing.py <files or folders>`.
3. Do not commit, push, or merge until the owner says so. Do not ask about it (owner, 2026-12-03). End each message with the Co-Authored-By line.
4. Do not commit the old `framework/*` deletions or `framework-old/` until the final step.
5. Keep replies to the user brief. Put decisions and risks first, in bold.

## Decisions made

- Folder `framework/skills/`, flat. Root keeps only critical files.
- Feature documents: `docs/features/<CODE>-<NNN>-<name>/<CODE>-<NNN>-{REQ,QA,SEC,UX}.md`. Accessibility is part of REQ and UX, not its own document.
- One `code-review` and one `security-review` skill read each technology's reference files.
- Dependency review is part of `security-review`.
- Functions are split by content signals, not by line count. Security-sensitive logic is always in its own named function.
- Shared utility files are permitted for code used in two or more places, one topic per file.
- Agents ask before they install a tool or a package.
- Class, token, and file names in skills are examples. Each project chooses its own convention, records it, and follows it.

## Open decisions and risks

- **Decision (later):** keep, move, or delete each of these: `CHANGELOG.md`, `CONTRIBUTING.md`, `DEPENDENCY_REGISTER.md`, `INSTALL.md`, `PROJECT_MAP.md`, `SECURITY.md`, `THIRD_PARTY_NOTICES.md`, `maintenance/`, `.github/`. Decide when `framework-old/` is almost empty.
- **Decision:** this repository's `CHANGELOG.md` gets no restructure entries. Start it at the first official release.
- **Decision:** setup runs a Python preflight script on the tools of the selected skills. See pending item 1.
- **Decision:** `docs-repository` does not require `DEPENDENCY_REGISTER.md` or `PROJECT_MAP.md`. The old checker required both, and a hashed dependency inventory. Package approval is in `security-review`. A project map can return with the setup work if agents need one.
- **Decision:** the `DEPENDENCY_REGISTER.md` format, SBOM, and release provenance rules were cut from the dependency review. Add them to the starter only if a project needs them.
- **Risk:** the `check` commands for Node and WordPress tools are not yet tested on a real project. Docker, Gitleaks, and Semgrep are not installed on this Mac.
- **Risk:** Node 23 on this Mac no longer gets updates. Change to the current LTS before real testing.
- **Risk:** TypeScript 7 removed its JavaScript parser API. The JS structure checker uses `@babel/parser` for this reason. Check `typescript-eslint` support before a project uses TypeScript 7.
- **Done:** `setup/catalog.json` replaces the old `skill-catalog.json`. A test checks that the catalog names each skill in `framework/skills/`.
- **Risk:** push after each commit. Unpushed work exists only on this disk.
- **Risk:** `main` now has the new skills and the old tracked `framework/` files side by side. The old files go in the final step (pending item 9). Until then, read only `framework/skills/` and this file for current rules.
- **Risk:** ShellCheck, shfmt, PowerShell 7, Ruff, and SwiftLint are not installed on this Mac. The shell template ran on Bash 3.2 and 5. The PowerShell example, the SwiftLint template, and the C# `.editorconfig` and `Directory.Build.props` are not yet run.
- **Risk:** C# has no structure checker. SwiftLint checks function length and complexity, but not control-flow nesting. Reviewers check those by reading the code.
- **Risk:** the Windows and Apple release commands (`signtool`, `notarytool`, `codesign`) are from the vendor documentation. They are not run on a real release.
