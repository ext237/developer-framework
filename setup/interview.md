# Setup interview

Ask these questions in step 3 of the install procedure in `README.md`.
Read the project first. When the project gives the answer, tell the owner that answer and ask for a correction. Do not ask the question.
Ask one group of questions at a time. Write each answer into `.agents/setup.json`, in the field that the table gives.
Save the file after each group. When the setup stops, a new session reads the file and asks only the questions that have no answer.

## Project

| Question | Field | Default or source |
| --- | --- | --- |
| What is the name of the project? | `project_name` | The repository name |
| Which short code identifies the documents of the project? Use upper-case letters and digits. | `project_code` | No default. Example: `DEMO` |
| Which agent programs does the team use: Claude Code, Codex, or both? Setup copies the skills one time for each program. | `runtimes` | No default. Values: `claude`, `codex` |
| Who merges changes? | `owners.merge` | No default |
| Who approves releases? | `owners.release` | The person who merges |
| Does the Git platform enforce the branch protection, or is it a written rule only? | `branch_protection` | `written-rule-only`. The other value is `enforced` |

## Code

The skills for each answer are in `catalog.json`. Give the owner the skill list for the answers before step 5.

| Question | Field | Default or source |
| --- | --- | --- |
| Which programming languages does the project use? | `languages` | The package files and the source files |
| Which source and test folders can Claude Code edit? Give paths from the project root. | `source_dirs` | Setup includes `src/` and `tests/`. For Swift, setup finds root and first-level packages from `Package.swift`. It proposes their source and test folders. For an Xcode project, it proposes the app folder when its name matches the project. Give any other package or app folders here. |
| Which frameworks does the project use? | `frameworks` | The package files |
| Which interfaces does the project have? Examples: web pages, a command line, an HTTP API, an Apple app, a Windows app. Also a Thunderbird add-on, or a Lightroom Classic plug-in. | `interfaces` | The source folders. A Thunderbird add-on has a `manifest.json` with `browser_specific_settings.gecko`. A Lightroom plug-in has a `.lrplugin` or `.lrdevplugin` folder. |
| Does the project build or run in Docker or Podman containers? This means a `Dockerfile`, a `Containerfile`, or a `compose.yaml` file. It does not mean HTML layout containers. | `delivery`: `containers` | A `Dockerfile`, `Containerfile`, `compose.yaml`, or `docker-compose.yml` file in the project |
| Does the project run its checks in a CI service, such as GitHub Actions? CI runs the tests on each push and pull request. | `delivery`: `ci` | A `.github/workflows/` folder, or another CI service's configuration file |
| Is the web site public, and must search engines such as Google find its pages? This selects the SEO (search engine) rules. | `features`: `seo` | Ask only when the interfaces include web pages. Default: no |
| Does the project read or upload photos in a user's Lightroom cloud library, with the Adobe Lightroom API? This is not a Lightroom Classic plug-in. | `features`: `lightroom-cloud-api` | Calls to `lr.adobe.io` in the code. Default: no |
| Does the project make brand content: a brand or marketing site, brand images, copy, social posts, or print? This selects the `brand` skill. | `features`: `brand` | Default: yes when the interfaces include web pages, else no |
| Does the project send email: HTML email, email templates, newsletters, or email from a website form? This selects the `email` skill. | `features`: `email` | Default: no |
| Does the project have an Ecwid store, or code that changes or reads one? This selects the `ecwid` skill. | `features`: `ecwid` | Default: no |
| Do the agents maintain live sites on a host: updates, backups, deploys, or health checks over SSH? This selects the `site-operations` skill. | `features`: `site-operations` | Default: no |
| Which browsers must the web pages support? Give a Baseline target, such as Baseline Widely available or Baseline 2024, or a browser list. Setup writes the answer into the **Browser support** line of `AGENTS.md`. | `browser_support` | Ask only when the interfaces include web pages. Default: `Baseline Widely available` |
| Ask only when the project has interface code: run the generic UI detector before merges? The detector finds generic patterns and some accessibility problems in the code. It needs an npm package that the owner approves first. | `ui_detector` | `ask`. Values: `ask` (the agent asks before each merge), `always`, `never` |
| Does the project need charts, tree data, incident records, or project documents? | `features` | `["project-docs"]` |
| Which chart level do the charts need? Use the table in the `ui-charts` skill. | `chart_level` | Ask only when the features include charts. Values: `svg`, `chartjs`, `d3` |
| Do you want a skill that the answers do not select? | `extra_skills` | `[]` |
| Do you want to leave out a selected skill? | `exclude_skills` | `[]` |

## Git and files

| Question | Field | Default or source |
| --- | --- | --- |
| Do you want the framework files in Git? Answer yes when other people or a cloud agent work on the project. Answer no when only you use the framework, on this computer. **Ask this question for every Git project. Do not use the default without the owner's answer.** | `framework_in_git` | `false`: after the owner answers no, the framework files go in `.gitignore` |
| Ask only when the framework files are in Git: do you want the framework files in the zip downloads and release archives of the project? | `framework_in_archives` | `false`. Setup adds `export-ignore` lines to `.gitattributes` |
| Does Git track the feature documents? | `git_tracks.features` | `true` |
| Does Git track the security test documents? Ask this question for a public repository. | `git_tracks.security_docs` | `true` for a private repository |
| Does Git track the project documents? | `git_tracks.project` | `true` |
| Where do bug reports after release go: GitHub issues, or files in `docs/defects/`? Defects found during development always go in the feature's DEFECTS file, except security defects: see the **Security defects:** line of `AGENTS.md`. Security defects never go into a public issue. | `defect_tracker` | `github`. Values: `github`, `files` |
| Ask only for GitHub issues: can agents create an issue without asking you first? | `issues_without_asking` | `false`: the agent shows each draft and asks |
| Can agents send lessons to the framework repository? A lesson tells the framework maintainer about a problem in a framework file, with a proposed fix. Agents send it with your GitHub account, without asking. It has no project details. | `send_lessons` | `true`. The `team-workflow` skill's `references/lessons.md` has the rules |
| Can the coordinator also send each notice for you as a GitHub issue? GitHub then sends you an email or a phone notification. The notices are always in `agent-logs/notices.md`. | `notice_issues` | `false` |
| Does Git track the defect records in `docs/defects/`? Ask only when `defect_tracker` is `files`. | `git_tracks.defects` | `true` |
| Does Git track the incident records? Incident records hold client data. | `git_tracks.incidents` | `false` |
| Does Git track the source documents in `docs/intake/`? Client emails and notes can hold personal data or secrets. | `git_tracks.intake` | `false` |
| Keep the test run records for each release? | `keep_test_runs` | `false`. The release test reports in `docs/releases/` are always in Git |
| Install the `docs-repository` pre-commit hook? | `pre_commit_hook` | `false`. Only for a Git project |
| Install the `definition-of-done` pre-push hook? Before each push, it runs the merge checks. A failed check or a missing tool stops the push. | `pre_push_hook` | `true`. Only for a Git project |
| Ask only when the runtimes include Claude Code: install the Claude Code hooks? The hooks block edits that a role does not own, `git push`, and secrets files. They format each changed file. Before an agent stops, they run lint and the skill checkers. | `claude_hooks` | `true`. `framework-docs/working-with-agents.md` tells the owner what the hooks do |
| Install the framework `.editorconfig`? The file has `root = true`, so the editor ignores each `.editorconfig` in a parent folder. | `editorconfig` | `false`. The script keeps an `.editorconfig` that the project has |
| Set the line endings of text files in `.gitattributes`? Do not normalize the line endings of old files in the setup branch. | `gitattributes` | `false`. Only for a Git project. Setup adds one line, `* text=auto`, to the setup block |
