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

1. **Skills, not roles.** Each topic is one skill in the Agent Skills format: `SKILL.md`, then `references/`, `assets/`, `scripts/`, and `tools.json`.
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
| Something every project gets at creation | `framework/starter/` (planned) |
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
| Renames: `feature-docs` to `docs-features`, `repository-docs` to `docs-repository`, `incidents` to `docs-incidents` | This commit | The `docs-` prefix groups the document skills, as `ui-` groups the UI skills |
| `tools.json`, `skill-format.md` | `5db9a3f` | Tool lists in `php`, `wordpress`, `security-review`, `web-testing`; the skill format |


### Pending

1. Setup side: profiles, the manifest, the sync script and tool check, and `framework/starter/`. Setup installs the `docs-repository` pre-commit hook after the owner approves. Setup asks about the project's charts and records the chart level (see `ui-charts`).
   Tool preflight, as the owner decided on 2026-12-03:
   1. Setup asks the owner before it copies the `preflight` skill. It copies only the selected skills, so preflight checks only their tools. `START_HERE.md` has these steps in "Tools: preflight before setup work".
   2. Built: the `preflight` skill. Its script reads the `tools.json` files of the selected skills only. It runs each `check` command and lists the missing tools.
   3. The agent checks the current security status of each selected tool, installed or missing: known vulnerabilities, maintenance, and the source. A tool can become unsafe after it is installed.
   4. If the tool is safe, the agent asks the owner to install it. It gives the name, the project URL, a short description, and the install command.
   5. If the tool is not safe, the agent tells the owner why. It does not give the install command. For an installed tool, it recommends a fix or a replacement.
   Documents in Git, as the owner decided on 2026-12-03:
   1. Each project uses the same paths: root files, then `docs/features/`, `docs/project/`, `docs/incidents/`, and the guides in `docs/`.
   2. The setup interview asks which document groups Git tracks. A group outside Git stays at its path and goes in `.gitignore`.
   3. Defaults: repository documents always, features yes, project yes, incidents no. Incident records hold client data.
   4. In a public repository, setup asks before Git tracks the SEC documents.
2. Done: `docs-repository`. The old role file `doc-writer/AGENTS.md` stays until the process skills (item 5) take its task breakdown and handoff rules.
3. Rewrite `maintenance/tests/test_checkers.py` for the new checkers. It still tests the old `check_documentation.py` and `check_code_structure.py`. `test_setup_questionnaire.py` and `test_skill_routing.py` still use the old setup tools. Replace them with the setup work. Update the `check_skills.py` command in `maintenance/SKILL_EVALUATION.md` with the setup work. `maintenance/README.md` and `REFERENCES.md` now link to the skills.
4. Answer Q6 (stage board drag and drop) and Q7 (tooltip anchor positioning) in `ui-questions.md`. Then delete the file.
   Then test the sidebar, tabs, tooltip, and chart assets in the dark theme. Only the notice, status pill, steps, tree grid, and theme switch are tested in it now.
5. Process skills: defects, task decomposition, delivery verification. Done: `docs-incidents`, `preflight`, `settings`.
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
| `shared/release-lifecycle.md` | Versions and changelog in `docs-repository`; API versions in `http-api`; release steps in the process skills | Keep |
| Other technology guides (15), `technologies/README.md`, `templates/technology-guide.md`, `shared/templates/api-guide.md` | One skill each; `apple-apps` for iOS and macOS; `http-api/assets/api-guide-template.md` | Deleted |
| `ui-*` skills (38) | `ui-components`, `ui-design`, `ui-motion`, `ui-navigation`, `ui-charts`, `ui-hierarchy` | Deleted |
| `architecture-boundaries.md`, `templates/architecture-decision.md`, `templates/component-boundaries.md` | `docs-project`; review rule in `code-design` | Deleted |
| `environment-preflight` skill, `dev/environment-preflight.md`, `check_environment.py`, `check_project_layout.py`, and their two maintenance tests | `preflight`, with `maintenance/tests/test_preflight.py` | Deleted |
| `settings-design` skill, `configuration-settings.md`, `templates/settings-registry.md` | `settings`; Settings page in `ui-navigation` | Deleted |
| `incident-intake` skill, `shared/incident-management.md`, `templates/incident.md` | `docs-incidents` | Deleted |
| Process skills, `project-initialization`, `config/`, `templates/`, role folders, other shared standards and tools | Setup side and process skills | Keep |

## Working rules

1. Run checkers only on the files you changed. Run the full set once before the merge.
2. Writing check: `python3 -I framework/skills/asd-ste100/scripts/check_writing.py <files or folders>`.
3. Commit and merge each finished batch without asking (owner, 2026-12-03). End each message with the Co-Authored-By line.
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
- **Risk:** the old `skill-catalog.json` and `verification-catalog.json` in `framework-old/standards/shared/` still name the deleted `ui-*` skills. Replace them in the setup work.
- **Risk:** push after each commit. Unpushed work exists only on this disk.
- **Risk:** `main` now has the new skills and the old tracked `framework/` files side by side. The old files go in the final step (pending item 9). Until then, read only `framework/skills/` and this file for current rules.
- **Risk:** ShellCheck, shfmt, PowerShell 7, Ruff, and SwiftLint are not installed on this Mac. The shell template ran on Bash 3.2 and 5. The PowerShell example, the SwiftLint template, and the C# `.editorconfig` and `Directory.Build.props` are not yet run.
- **Risk:** C# has no structure checker. SwiftLint checks function length and complexity, but not control-flow nesting. Reviewers check those by reading the code.
- **Risk:** the Windows and Apple release commands (`signtool`, `notarytool`, `codesign`) are from the vendor documentation. They are not run on a real release.
