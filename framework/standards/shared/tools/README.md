# Shared project checking tools

Install only the tools selected by the project verification plan. These sources are shared, not copied into each agent directory.

## Tool catalog

| Tool | Intended roles | Prerequisites | Scope |
| --- | --- | --- | --- |
| `check_documentation.py` | Writer, supervisor, reviewers | Python 3 | General or controlled Markdown writing defects |
| `check_skills.py` | Supervisor, developer | Python 3 | Required skill selection and manifest checks |
| `check_environment.py` | Developer, supervisor | Python 3; Git optional | Selected environment prerequisites, required tools and files, and optional layout check |
| `check_project_layout.py` | Developer, QA, supervisor | Python 3; Git optional | Case collisions, file hazards, and layout review flags |
| `check_code_structure.py` | Developer, code reviewer, QA | Python 3; relevant approved runtimes | Python function sizes and file sizes; delegates supported languages |
| `check_php_structure.php` | Developer, code reviewer | PHP 8 or newer | PHP function heuristics; helper for the shared code checker |
| `check_typescript_structure.cjs` | Developer, code reviewer | Node.js and approved project TypeScript package | JavaScript and TypeScript function heuristics; helper for the shared code checker |

Use `--workflow local`, `--workflow git`, or `--workflow git-ci` according to the project's approved setup. For CI, supply each selected configuration path with `--ci-config`. Use repeated `--require-tool` and `--require-path` options for actual project prerequisites. Add `--check-layout` only when the layout checker is installed beside this tool; use `--check-write` only when a temporary write has been approved. A PASS verifies only these selected checks, not the approved tool versions, successful tests, or full compliance with framework standards.

The two language helpers belong beside `check_code_structure.py`. Install the PHP helper for PHP projects and the JavaScript/TypeScript helper for projects using those languages. The caller checks whether a required helper exists.

## Commands and results

Run commands from the target project root after installing the selected scripts under `standards/shared/tools/`.

```sh
python3 standards/shared/tools/check_documentation.py --profile controlled docs/requirements
python3 standards/shared/tools/check_documentation.py --profile general README.md
python3 standards/shared/tools/check_skills.py --catalog standards/shared/skill-catalog.json --skill-root .agents/skills --assignment task-decomposition --skill asd-ste100 --skill task-decomposition --json
python3 standards/shared/tools/check_environment.py . --workflow git --require-tool python3 --require-path AGENTS.md --check-layout --json
python3 standards/shared/tools/check_project_layout.py .
python3 standards/shared/tools/check_code_structure.py src
```

Use `php standards/shared/tools/check_php_structure.php <php-path>` for a direct PHP check. Do not execute a missing parser or install packages without approval.

- Exit 0: The measured checks ran without blocking findings. This does not replace independent review.
- Exit 1: A measured blocking defect or invalid requested input was detected.
- Exit 2: Scope, required analyzers, or manual review remain NOT VERIFIED. Do not report PASS.

The controlled profile retains sentence limits and is the default for existing callers.
Use the general profile for ordinary prose without hard sentence-length limits.
The skill checker verifies selection and manifest structure, not activation or work quality.
Use the recorded native skill root in its command.

Warnings are advisory unless the project's selected policy makes them blocking. The documentation checker can enforce warnings with `--fail-on-warning`. Layout heuristics do not prove that two directories have the same owner. Inspect their actual use before approving a move.

Record the exact command, working directory, tool version, observed results, and tested revision. These scripts do not replace native language checks, QA, security testing, or formal ASD-STE100 review.
