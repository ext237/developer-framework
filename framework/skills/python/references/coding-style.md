# Python coding style

The names and folders here are examples. Use the project's recorded convention when it has one.

## Formatting

1. Follow PEP 8. Let Ruff format the code: `ruff format`. Do not format by hand.
2. Use four spaces for indentation. Do not mix tabs and spaces.
3. Keep the line length that the project's Ruff settings give. The template uses 100.
4. Let Ruff sort the imports: standard library, then third party, then the project.

## Names

| Element | Form | Example |
| --- | --- | --- |
| Module, package, file | `snake_case` | `invoice_parser.py` |
| Function, method, variable, parameter | `snake_case` | `load_invoice_rows` |
| Class, exception, type alias | `PascalCase` | `InvoiceValidator`, `InvoiceConflictError` |
| Constant | `UPPER_SNAKE_CASE` | `MAX_BATCH_SIZE` |
| Private name | One leading underscore | `_parse_line` |
| Boolean | The true state, with `is_`, `has_`, or `can_` | `is_paid` |
| Test | `test_<behavior>` | `test_rejects_negative_amount` |

1. Do not use a double leading underscore unless you need name mangling.
2. Keep special method names, such as `__init__`, and protocol method names unchanged.

## Docstrings

1. Give each public module, class, and function a docstring. Use the project's style, such as Google or NumPy style.
2. Start with what the function does or returns, not its name again.
3. State the limits on input, the exceptions, the side effects, and the permission that the function assumes.
4. Update the docstring in the same change as the behavior.

## Project layout

```text
pyproject.toml             Project metadata, dependencies, and tool settings
uv.lock                    Lock file (or the project tool's lock file)
src/<package>/             Importable code
src/<package>/__main__.py  Entry for python -m <package>, when needed
tests/                     test_<module>.py files
tests/fixtures/            Synthetic test data
```

1. Use the `src/` layout for an installable package. A framework can require another layout. Follow it.
2. Group code by feature inside the package, not by kind of file.
3. Declare commands in `[project.scripts]`. Do not copy wrapper scripts.
4. Add `.venv/`, `__pycache__/`, `*.pyc`, `.pytest_cache/`, `.mypy_cache/`, `.ruff_cache/`, `build/`, `dist/`, and coverage output to `.gitignore`.
5. Keep the lock file in Git.

## Commands

```sh
uv run ruff format --check .
uv run ruff check .
uv run mypy src
uv run pytest
uv run pip-audit
python3 -I .agents/skills/python/scripts/check_py_structure.py <changed-paths>
```
