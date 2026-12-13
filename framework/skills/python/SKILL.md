---
name: python
description: Python language standards for secure code, types, design, errors, concurrency, performance, formatting, packaging, and testing. Use when writing, changing, reviewing, or testing any Python code - applications, services, scripts, command-line tools, or packages.
license: MIT
metadata:
  author: "Joe Lippeatt"
  copyright: "Copyright (c) 2026 Joe Lippeatt"
  source: "https://github.com/ext237/developer-framework"
  notice: "Keep the license and copyright notice in each copy of this skill."
---

# Python

These rules apply to all Python code.
A framework, such as Django or FastAPI, can replace a naming or file-layout rule for the files it owns. Its own documentation names the change.
Security, design, error, and test rules here always apply.

## Always apply

1. Record the supported Python version in `pyproject.toml` (`requires-python`). Use a supported release.
2. Keep dependencies in `pyproject.toml` with a lock file. Use one tool for the environment, such as uv.
3. Treat each external value as untrusted: arguments, files, environment values, network responses, and stored data.
4. Validate data at runtime when it enters the program. Type annotations do not validate anything.
5. Derive the acting user from trusted context. Authorize each protected read and write.
6. Use parameter binding or the project's query layer for SQL. Never build SQL from strings with input.
7. Never use `eval()`, `exec()`, `pickle` on untrusted data, `yaml.load()` without `SafeLoader`, or `subprocess` with `shell=True` and input.
8. Annotate each public function's parameters and return value. Run the type checker.
9. Shape functions by what they do: follow the `code-design` skill. Put each security-sensitive decision in its own named function.
10. Run the formatter, the linter, and the type checker in check mode before handing in a change.
11. Do not add a package without human approval.

## Read more only when needed

| When the task involves | Read |
| --- | --- |
| Input, authorization, files, subprocesses, secrets, local HTTP services | [references/security.md](references/security.md) |
| Types, data classes, errors, resources, async code, threads, performance | [references/design.md](references/design.md) |
| Naming, formatting, docstrings, imports, project layout, `pyproject.toml` | [references/coding-style.md](references/coding-style.md) |
| Writing or running tests | [references/testing.md](references/testing.md) |
| Reviewing a Python change | [references/review.md](references/review.md) and [references/security.md](references/security.md) |

## Tools and files

- [tools.json](tools.json): uv, Ruff, mypy, pytest, and pip-audit, with check and install commands.
- [assets/pyproject-template.toml](assets/pyproject-template.toml): Ruff, mypy, and pytest settings. Copy the sections into the project's `pyproject.toml`. Change a value only with a reason.
- [scripts/check_py_structure.py](scripts/check_py_structure.py): flags long, highly branched, or deeply nested functions for a structure review. Run `python3 -I .agents/skills/python/scripts/check_py_structure.py <changed-paths>`. Exit 1 means unresolved review items. It needs only the standard library. Run it on the files that you created or changed, before you hand back the work.
