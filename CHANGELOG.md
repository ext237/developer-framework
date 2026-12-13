# Release changes

## [Unreleased]

The next release is 0.2.0, the first public release. It lists all the content of the framework.

### Added

- Model tiers, `t0` (simple, a local model) to `t3` (strong). `framework/agents/models.json` is the one file that names the model and the effort of each tier. It also gives the tier of each role. `build_agents.py` writes the model into each agent file, and writes tier copies such as `developer-t1` and `reviewer-t3`. The hooks give a tier copy the limits of its role.
  `t4` is only for the code that enforces a security control, and for high-risk code. A `[security]` tag alone sets the lowest tier to `t3`. New tier copies: `developer-t4` and `security-t4`.
  New `docs-tasks` `references/tiers.md`: the rules to choose and raise the tier of a task. It also tells how to run a `t0` task with a local model through Ollama. Each task has a **Tier:** line. `check_tasks.py` fails a Ready task for a `[security]` requirement below `t3`. "Model tiers" in `team-workflow` gives the agent for each tier.
- A token use log. A new `usage-log` Claude Code hook runs at each stop. It writes to `.claude/hooks/state/usage.jsonl` in the main project folder. It writes the agent, the tier, the task ID, and the tokens of each model. It writes no message text, and it never blocks. New `team-workflow` `scripts/usage_report.py` gives totals by agent, task, tier, or model. It flags a run above the tier of its task, and a `t4` run with no task. It also flags a main session on a `t3` or `t4` model. The report also reads the Codex session files of the project, also from worktrees. It also reads the Claude Code session files of each worktree, such as a `t0` run without the hooks. It skips each session that the log has. `--export docs/token-usage.csv` keeps one record of all runs for a spreadsheet.
  A `runner` for each tier in `models.json` chooses the runtime that codes the tasks of the tier: Claude Code or Codex. The coordinator starts the other runtime from its command line in `models.json`. The default sends `t1` and `t2` to Codex, and `t3` and `t4` to Claude Code.
- `code-review` `scripts/check_diff.py` and `references/diff-checks.md`: a script finds the mechanical problems in the lines that a change adds. Examples: suppressions without a reason, debug statements, empty `catch` blocks, local paths, skipped tests, and generated files. The reviewer reads the script output and spends the review on logic and design. New `code-design` author rules match each check.
- `team-workflow` "Review stage" and `assets/findings-template.md`: the reviewers start at the same time on one commit. Each reviewer reports only its own area. The coordinator combines the findings in one list, and the developer fixes them in one pass. A new Advisory severity does not stop the merge.
- SEC cases from the code. After the review stage, the `security` agent adds a case for each new entry point without a case. A new `**Source:**` line tells REQ cases and code cases apart.
- `performance` role agent and `performance` `references/opportunities.md`: an optional agent measures a change and tests faster versions in its run folder. It reports a faster version only when a benchmark proves it. It does not edit the code. The hooks let it edit only its run folder.
- `docs-project` pattern register: `docs/project/patterns.md`, with `references/patterns.md` and `assets/patterns-template.md`. Each interface behavior that repeats, such as the result of a save, has one entry and one call. Agents read the register before interface code. When no entry exists, an agent records the implementation in the code (Found) or lists each one (Conflict). With no implementation, the agent chooses one (Provisional). Only the owner sets Accepted. Setup installs `docs-project` for each web project. The AGENTS template, `ui-design`, `ui-notifications`, `ui-components`, `ui-motion`, `ui-navigation`, `code-review`, `definition-of-done`, and the hand-back template use the register.
- Claude Code hooks: the guard blocks an edit to an interface file until the agent reads `docs/project/patterns.md`. This applies only when the project has the register. Test files and records are not included. The new `after-read` hook records the read. A project sets its interface files with the `ui_files` key in `.agents/hooks.json`.
  The guard does not run for a Codex run, or for a `t0` run in a worktree without the hooks. `docs-tasks` `references/tiers.md` tells the coordinator to put the read of the register in those handoffs for interface code.
- Micro-interaction rules. The UX template and `docs-features` `references/ux.md` describe each interaction with its trigger, rules, feedback, and loops and modes. `ui-design` rule 15: each control shows feedback at once, then the result. `ui-design` `references/forms.md` rule 7: a list of known rules, such as password rules, shows progress while the user types.
- Evaluation runs: the `expect_reads` field checks that a session reads a project file, such as the pattern register. The `severity` field (1 to 4) ranks failed cases. New cases T22 to T25, with untidy requests. The test project has a pattern register and `web/notify.js`.
- `ci` skill `references/ai-review.md` and `assets/ai-review-instructions-template.md`: an AI reviewer for each pull request. It looks for business logic errors, injection, edge cases, N+1 queries, and changes to authentication, payments, or data deletion. A Blocking finding fails a required status check. Major and Minor findings are comments. The `team-workflow` CI rules and the `code-review` high-risk areas changed to match.
- `code-review` `references/general.md`: test checks for all technologies, also in the `code-design` test list. Tests send bad values and the exact limits to each input. Each condition is true one time and false one time. High line coverage is not enough evidence.
- Token review for this repository. Before a pull request, `maintenance/token-review.md` finds excess text in each changed framework file. `maintenance/scripts/token_review.py` measures the text that agents load against `maintenance/token-baseline.tsv`. CI fails a pull request while the review has open items.
- Asset files have no text for the agent. Each copy instruction and each link to a reference file moved to the skill's `.md` files. The SPDX lines stay. The `notice` field of the `ui-*` skills with SPDX assets covers the asset files.
- CI for this repository in `.github/workflows/checks.yml`. Each pull request runs the skill, `dist/`, and writing checks, and all tests.
- A **Work log** section in task files, for what each session tried, the result, and the next step. New `docs-tasks` rules: write it before a session ends with a task not done, and read it before work starts.
- Rules for Claude Code's own memory notes, in the AGENTS template and `WORKING-WITH-AGENTS.md`. Project rules go in the **Lessons** section, not only in the notes.
- `docs-repository` rules: each file in `docs/` has a name that says its subject. Its first line after the title says what it is for. The document templates have this line before their status fields. The feature and task checkers warn when it is missing.
- `email` skill, from a new setup feature: HTML email design and code, inliners, test sends, deliverability, and Mailgun. `scripts/check_email.py` finds code that email apps remove or ignore. A starter template passes the checker.
- `ecwid` skill, from a new setup feature. It covers storefront CSS, the JS API, the REST API, and webhooks. It compares five options for WordPress code.
- `site-operations` skill, from a new setup feature. It covers SSH, WordPress checks and updates with WP-CLI, backups, an operations log, and SiteGround. Each change to a live site needs a backup and the owner's approval.
- 50 skills in the Agent Skills format:
  - Writing: `asd-ste100`, controlled English for instructions, requirements, and code comments.
  - Documents: `docs-features`, `docs-tasks`, `docs-project`, `docs-repository`, and `docs-incidents`.
  - Work process: `team-workflow`, `definition-of-done`, `defects`, `preflight`, `code-design`, `code-review`, `security-review`, `dependencies`, `performance`, `logging`, and `settings`.
  - Languages: `python`, `php`, `javascript`, `html`, `css`, `csharp`, `swift`, `shell`, `powershell`, `sql`, and `lua`.
  - Frameworks: `laravel`, `wordpress`, `react`, and `swiftui`.
  - Platforms and interfaces: `cli`, `http-api`, `apple-apps`, `windows-apps`, `thunderbird-addons`, `lightroom-classic-plugins`, `lightroom-cloud-api`, and `web-testing`.
  - Build and delivery: `containers` and `ci`. Setup installs them only for a project with container files or a CI service.
  - User interface: `ui-design`, `ui-components`, `ui-navigation`, `ui-notifications`, `ui-motion`, `ui-charts`, and `ui-hierarchy`.
  - Search engines: `seo`. Setup installs it only for a public web site.
- Role agents for Claude Code and Codex: `developer`, `reviewer`, `qa`, and `security`. Each agent loads only its own skills. The reviewer does not edit files.
- Setup from `START_HERE.md`: the agent asks the setup questions, shows the install plan, and installs only the selected skills. An update keeps each file that the project changed.
- A guide for people in each project: `docs/WORKING-WITH-AGENTS.md`.
- Checkers for writing, feature documents, task files, repository documents, Python and PHP code structure, and images. ESLint rules for JavaScript code structure.
- Tool checks before work, with the owner's approval for each install.
- A dependency report before each install. The report gives the current stable version from the official source, and security and reliability checks. A 7-day wait after each release. GitHub Actions pinned to a commit SHA.
- Templates for requirements, QA and security test cases, tasks, defects, and repository documents.
- Design tokens for light and dark themes in one file. Components use the tokens with no fallback values. Stylelint rules keep color values in the tokens file.
- UI components with accessible HTML, CSS, and JavaScript: notice box, status pill, tooltip, tabs, step indicator, and theme switch. Rules for drag and drop, the stage board, and the table with a detail panel.
- Release checks: test results for the exact commit, an independent review, and the image report.
- Modern Web Guidance as a recommended tool for web projects, in the `html` skill. When a guide and a skill rule disagree, the guide wins. A guide does not change a control. Agents run only the project's pinned copy.
- A **Browser support** line in the project's `AGENTS.md`, from a new setup question. The default is Baseline Widely available.
- `brand` skill, from a new setup feature. It has a brand brief. It lists the generic defaults to avoid in websites, images, copy, social posts, and print.
- `ui-design` skill: `references/smells.md`, the generic patterns in app screens and their fixes. New rules: each effect needs a job, and interface text has no implementation details. Status pills and badges do not animate a state that does not change.
- `ui-design` skill: more generic patterns in `smells.md`, and a "Mobile screens" table. `references/detector.md` describes an optional detector run before merges. A new setup answer, `ui_detector`, fills the **Generic UI detector** line in `AGENTS.md`. The values are ask, run, or not used. The guard hook blocks the detector's installer.
- `maintenance/REFERENCES.md`: the sources for the hooks, the version rules, the `brand` skill, and the generic patterns.
- Chat versions of the `brand` skill in `dist/`: a skill file and a single Markdown file. `bundle_skills.py` builds them. The README tells how to use them in chat apps, with an attached file or a link.
- Claude Code hooks, from a new setup question. Permission rules block `git push`, releases, some deploy commands, and reading secrets files. A guard blocks edits outside the project, edits to the framework files, and edits that a role does not own. A format hook formats each changed file. A stop check runs lint and the skill checkers on the changed files. After a failure, the agent tries again one time. Then the result is `needs-review`.
- `CLAUDE.md` with the line `@AGENTS.md`, for Claude Code. Claude Code skips `AGENTS.md` when a project has a `CLAUDE.md` without the import. Setup tells the owner when a project file has no import.
- Version rules: agents read the installed version before they use an API. They read the documents that a package has in the project first. New rules in the `laravel`, `wordpress`, and `react` skills.
- `dependencies` skill: `references/upgrade.md`, an upgrade procedure with an upgrade table of searches, before and after code, and checks.
- A **Lessons** section in the project's `AGENTS.md`, for rules that come from mistakes that an agent can make again.
- Chrome DevTools for agents as a recommended tool in the `web-testing` skill, for debugging in a live browser. Rules keep it in a temporary browser profile and away from the owner's own browser. Playwright stays the tool for tests.

These entries describe development changes, not a published release.
Use Git history for individual commits and the approved release process for version and date assignments.
