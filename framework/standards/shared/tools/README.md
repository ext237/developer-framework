# Shared project checking tools

Install only the tools selected by the project verification plan. These sources are shared, not copied into each agent directory.

## Tool catalog

| Tool | Intended roles | Prerequisites | Scope |
| --- | --- | --- | --- |
| `check_documentation.py` | Writer, supervisor, reviewers | Python 3 | Measurable Markdown writing defects |
| `check_task.py` | Writer, developer, supervisor | Python 3 | Required implementation-task sections and declared 60-minute limit |
| `check_project_layout.py` | Developer, QA, supervisor | Python 3; Git optional | Case collisions, file hazards, and layout review flags |
| `check_code_structure.py` | Developer, code reviewer, QA | Python 3; relevant approved runtimes | Python function sizes and file sizes; delegates supported languages |
| `check_php_structure.php` | Developer, code reviewer | PHP 8 or newer | PHP function heuristics; helper for the shared code checker |
| `check_typescript_structure.cjs` | Developer, code reviewer | Node.js and approved project TypeScript package | JavaScript and TypeScript function heuristics; helper for the shared code checker |

The two language helpers belong beside `check_code_structure.py`. Install the PHP helper for PHP projects and the JavaScript/TypeScript helper for projects using those languages. The caller checks whether a required helper exists.

## Commands and results

Run commands from the target project root after installing the selected scripts under `standards/shared/tools/`.

```sh
python3 standards/shared/tools/check_documentation.py docs/requirements
python3 standards/shared/tools/check_task.py docs/tasks/task-example.md --json
python3 standards/shared/tools/check_project_layout.py .
python3 standards/shared/tools/check_code_structure.py src
```

Use `php standards/shared/tools/check_php_structure.php <php-path>` for a direct PHP check. Do not execute a missing parser or install packages without approval.

- Exit 0: The measured checks ran without blocking findings. This does not replace independent review.
- Exit 1: A measured blocking defect or invalid requested input was detected.
- Exit 2: Scope, required analyzers, or manual review remain NOT VERIFIED. Do not report PASS.

Warnings are advisory unless the project's selected policy makes them blocking. The documentation checker can enforce warnings with `--fail-on-warning`. Layout heuristics do not prove that two directories have the same owner. Inspect their actual use before approving a move.

Record the exact command, working directory, tool version, observed results, and tested revision. These scripts do not replace native language checks, QA, security testing, or formal ASD-STE100 review.
