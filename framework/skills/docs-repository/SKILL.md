---
name: docs-repository
description: Standards for the documents at the top of a repository - README, LICENSE, CHANGELOG, INSTALL, CONTRIBUTING, SECURITY, third-party notices, and the user, administration, and API guides. Use before each commit that changes the application, when creating a repository, when releasing a version, or when reviewing these documents. Feature requirements and test cases use the docs-features skill instead.
license: MIT
metadata:
  author: "Joe Lippeatt"
  copyright: "Copyright (c) 2026 Joe Lippeatt"
  source: "https://github.com/ext237/developer-framework"
  notice: "Keep the license and copyright notice in each copy of this skill."
---

# Repository documents

**Goal:** a new user can install and use the project, and a new developer can build and change it, from the documents alone.

Feature requirements and test cases are not repository documents. Use the `docs-features` skill for them.
Write all documents with the `asd-ste100` skill.

## Always apply

1. Each repository has a `README.md` and a `LICENSE`. Add the other documents only when the project needs them. See the table below.
2. Keep each fact in one document. Link to it from the other documents. Do not copy instructions.
3. Write only facts that you checked in the code, the configuration, or a real run. Do not guess a command, a version, or a date.
4. Do not create an empty document, or a section that only says the text comes later.
5. Update the documents in the same change as the code. A feature is not done while its documents are wrong or missing.
6. The owner chooses the license. Never choose or change a license, a support policy, or a security contact for the owner.
7. Use sample values in examples. Never put a password, a key, a token, or private data in a document.
8. Test changed installation steps in a clean environment before the change is accepted.
9. When a person asks you to commit, first read the diff. Run the checker with `--since` and the base branch. Tell the person which documents are missing or out of date. Then ask to update them, or to commit without them.
10. Do not wait for a request or a failed check. The checker finds only some gaps. You can read the diff, and find the rest.
11. Give each file in `docs/` a name that says its subject. Agents find documents by their names and first lines.
12. Put one line after the title of each document in `docs/`, before the status fields. The line says what the document is for. The templates have this line.

## Before each commit

**Goal:** the documents in a commit match the code in the same commit. Nobody fixes them in a second commit.

The agent, or the person, that made the change does these steps.

1. Read the diff. Find each change in the table below.
2. Update the documents that the table names, in the same commit.
3. Run the checker with `--since` and the base branch. Check each warning.
4. If the change needs no document update, say why in the pull request.

| The change | Update |
| --- | --- |
| A user-visible feature, fix, or removal | `CHANGELOG.md` Unreleased section; the user guide |
| A change that breaks compatibility | `CHANGELOG.md` with **Breaking** and the steps to update |
| A new or changed requirement, runtime version, or service | The README `Requirements` section; `INSTALL.md` |
| A new, renamed, or removed setting or environment variable | `docs/project/settings.md`; `INSTALL.md` `Configuration` section; the sample settings file, such as `.env.example`; the user or administration guide |
| A changed install, build, start, or test command | The README `Getting started` section; `INSTALL.md`; `CONTRIBUTING.md` |
| A release | The version in the package manifest; the README; the `CHANGELOG.md` release heading |
| An API change | The OpenAPI file; the API guide; `CHANGELOG.md` |
| A new package that ships in the release | `THIRD_PARTY_NOTICES.md`, before the release |
| A new support channel or supported version | `SECURITY.md` |
| A new or removed badge service | The README badges |
| A new component, service, storage, or dependency between components | `docs/project/architecture.md`, and a decision record. The `docs-project` skill covers both. |

Add this line to the project's `AGENTS.md`:

> Before each commit, update the repository documents for the change. Use the table in the `docs-repository` skill. Tell the owner which documents changed, or why none needed a change. This applies to each commit, also when the owner wrote the code.

## Which documents

| Document | Path | Add when |
| --- | --- | --- |
| Overview | `README.md` | Always |
| License | `LICENSE` | Always |
| Installation | `INSTALL.md` | Installation takes more than a few commands. Otherwise, put it in the README. |
| Changes | `CHANGELOG.md` | The project has versions or releases. |
| Contributing | `CONTRIBUTING.md` | More than one person changes the code. |
| Security reporting | `SECURITY.md` | People outside the team use the project. |
| Third-party notices | `THIRD_PARTY_NOTICES.md` | The project ships third-party code whose license requires a notice. |
| User guide | `docs/user-guide/README.md` | Users need more than the README getting-started steps. |
| Administration guide | `docs/administration/README.md` | Someone deploys, monitors, backs up, or updates the project. |
| API guide | `docs/api/README.md` | The project provides or uses an API. |

Keep existing document paths in an existing project. Record a changed path in the README.
`docs/README.md` and `docs/features/` belong to the `docs-features` skill. `docs/project/` belongs to the `docs-project` skill. `docs/incidents/` belongs to the `docs-incidents` skill.

## Read more only when needed

| When the task involves | Read | Template |
| --- | --- | --- |
| The README | [references/readme.md](references/readme.md) | [assets/README-template.md](assets/README-template.md) |
| Installation, configuration, the administration guide | [references/install.md](references/install.md) | [assets/INSTALL-template.md](assets/INSTALL-template.md) |
| The changelog and version numbers | [references/changelog.md](references/changelog.md) | [assets/CHANGELOG-template.md](assets/CHANGELOG-template.md) |
| The license, third-party notices | [references/licensing.md](references/licensing.md) | [assets/THIRD_PARTY_NOTICES-template.md](assets/THIRD_PARTY_NOTICES-template.md) |
| Contributing, security reporting | [references/community.md](references/community.md) | [assets/CONTRIBUTING-template.md](assets/CONTRIBUTING-template.md), [assets/SECURITY-template.md](assets/SECURITY-template.md) |
| The user guide, the API guide | [references/guides.md](references/guides.md) | The `http-api` skill's `assets/api-guide-template.md` |
| Reviewing repository documents | [references/review.md](references/review.md) | |

## Check the documents

Run all the document checks with one command. Each document skill's checker runs when it applies: repository documents, feature documents, the project spec, task files, and writing.

```sh
python3 -I .agents/skills/docs-repository/scripts/check_docs.py --root .
python3 -I .agents/skills/docs-repository/scripts/check_docs.py --root . <changed files>
python3 -I .agents/skills/docs-repository/scripts/check_docs.py --root . --since main
```

1. With no files and no option, the script checks all the documents.
2. With files, `--changed`, `--since`, or `--staged`, it checks the changed documents. The feature, project, and task checkers still read the whole `docs` folder, so the links between documents are checked.
3. The writing check uses the `agent` profile for task files and hand-backs, and `controlled` for each other Markdown file.
4. The script prints one line for each checker, then each failure and warning. Exit 1 means one or more failures. A checker that is not installed is NOT RUN, not a pass.

To run only the repository documents checker:

```sh
python3 -I .agents/skills/docs-repository/scripts/check_repo_docs.py .
python3 -I .agents/skills/docs-repository/scripts/check_repo_docs.py . --expect install,changelog --since main
```

Run this checker on the files that you created or changed, before you hand back the work. Fix each failure in those files.
The checker finds missing required documents, missing headings, broken local links, and changelog errors.
Use `--expect` to name the documents that the project needs, from the table above.
Missing headings are warnings, because an existing project can keep its own headings.

Use `--since` with the base branch to compare the changes with the documents. Use `--staged` to compare only the staged files. The checker warns in these conditions:

- Code changed, but `CHANGELOG.md` did not. Changes to tests, documents, and dotfiles do not count.
- A package manifest changed, but the README did not.
- A sample settings file changed, but `INSTALL.md` did not.

Use `--strict` to count warnings as failures.
Exit 0 means no failures. Exit 1 means failures. Exit 2 means wrong arguments.

The checker cannot prove that a command works, that a fact is true, or that a license is followed. A person or an agent checks those by running the steps.

## Pre-commit hook

[assets/pre-commit-template.sh](assets/pre-commit-template.sh) runs the document check, `check_docs.py --staged`, on the staged files before each commit.

1. Setup copies it to `.git/hooks/pre-commit` and makes it executable, after the owner approves.
2. Setup sets `CHECKER` to the path of `check_docs.py`, and `EXPECT` to the project's document list.
3. By default, the hook prints the warnings and lets the commit continue.
4. With `REPO_DOCS_STRICT=1`, the hook stops the commit until the documents are updated.
5. When a commit needs no document change, use `git commit --no-verify`. Say why in the pull request.

The hook finds likely gaps, not all gaps. It cannot tell if the changelog text is correct. The `Before each commit` steps still apply.

## Tools and files

- [tools.json](tools.json): license list tools for each package manager.
