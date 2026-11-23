# Python Code Standard

**Use when:** The project includes Python application code, services, or scripts.

## Interpreter and packages

1. Record the supported Python version in project configuration.
2. Use a reproducible virtual environment or an approved isolated runtime.
3. Commit the approved dependency lock or reproducible version constraints.
4. Keep development and production dependency groups separate.
5. Use one approved formatter, linter, type checker, and test runner.
6. Record the exact commands and strictness settings in the project setup guide.
7. Do not run a package installer with unreviewed elevated permissions.

## Naming and types

| Element | Required form | Example |
| --- | --- | --- |
| Class | Descriptive `PascalCase` | `InvoiceValidator` |
| Function and variable | Descriptive `snake_case` | `load_invoice_rows` |
| Module and file | Lowercase `snake_case` | `invoice_parser.py` |
| Constant | `UPPER_SNAKE_CASE` | `MAX_BATCH_SIZE` |
| Boolean | Name the true state | `is_invoice_paid` |
| Exception | Name the failure | `InvoiceConflictError` |

1. Add parameter and return annotations to public functions.
2. Use explicit optional types when `None` has an approved meaning.
3. Use `TypedDict`, dataclasses, or validated models for structured data.
4. Use a named options object for three independent options.
5. Use a named options object for more than three independent parameters.
6. Do not use mutable values as default function arguments.
7. Use explicit time zones for instants. Do not confuse a calendar date with a timestamp.
8. Use exact numeric types when a business rule requires exact decimals.

## Docstrings and function responsibilities

1. Give each developer-authored named function a meaningful docstring.
2. Give each nontrivial class a docstring that explains its responsibility.
3. Start with the observable behavior, not a repetition of the function name.
4. Document important input limits, results, exceptions, and side effects.
5. Document permission assumptions for functions that access protected data.
6. Keep each function focused on one testable result.
7. Avoid import-time network calls and hidden file writes.
8. Keep comments correct when behavior changes.

### Python example

```python
from dataclasses import dataclass


@dataclass(frozen=True)
class InvoiceLookup:
    invoice_id: str
    include_lines: bool = False
    expected_version: int | None = None


def find_invoice(request: InvoiceLookup) -> "InvoiceResult":
    """Return an authorized invoice or a typed lookup failure."""
    return invoice_service.find(request)
```

The example illustrates input structure. It does not define an approved invoice feature.

## Input, errors, and files

1. Treat command arguments, files, environment values, and network responses as untrusted.
2. Validate a data structure before use. Do not trust type annotations as runtime validation.
3. Raise specific exceptions for expected failures.
4. Do not catch `Exception` only to hide a failure or return an invalid default.
5. Preserve exception context when a new error describes the same failure.
6. Use context managers for files, transactions, locks, and temporary resources.
7. Close resources on error and cancellation paths.
8. Bound file size, recursion, memory, timeouts, and retry counts where inputs are uncontrolled.
9. Use safe path handling. Reject unexpected directory traversal.
10. Use structured logging without tokens, passwords, or private data.

## Concurrency and state

1. Make shared mutable state explicit. Protect it with an approved synchronization method.
2. Give each background task a stable identity when work can retry.
3. Make repeated execution safe when duplicate delivery is possible.
4. Define the effects of cancellation and interrupted file writes.
5. Use temporary output and atomic replacement where a file must stay valid.
6. Never assume asynchronous code is safe from all data races.

## Tests and review

1. Run the approved formatter and linter.
2. Run the configured type checker and record its result.
3. Run pytest or the approved Python test runner.
4. Test valid, invalid, missing, duplicate, and boundary inputs.
5. Test exceptions, cleanup, interruption, and idempotency when applicable.
6. Use synthetic data. Do not commit real credentials or test secrets.
7. Run integration tests against actual external service contracts when required.
8. Verify that logs and errors do not expose private values.
9. Record the tested commit, commands, failures, and independent review result.

## Server and internal tool security

1. Require trusted authentication on HTTP services and internal tools.
2. Check the actor's permission for each protected operation, record, and field.
3. Validate all incoming data without treating validation as authorization.
4. Filter protected outgoing data before returning it to callers.
5. Reject unapproved Host authority values on Python HTTP services.
6. Bind local Python HTTP services explicitly to `127.0.0.1`, never `0.0.0.0`.
7. Protect local administrative and diagnostic endpoints with approved access controls.
8. Test unauthenticated, denied, malformed, and changed-field requests.
9. Obtain human approval for new Python packages before installation.

## Performance review

1. Check loop costs, repeated parsing, unnecessary copies, and memory growth.
2. Stream or batch large files and datasets when practical.
3. Avoid blocking work on event loops and uncontrolled task creation.
4. Measure runtime, peak memory, and I/O for affected operations.
5. Prefer clear built-in operations before adding optimization dependencies.
6. Record the result in the required performance impact assessment.

## Source structure check

Run `python3 standards/shared/tools/check_code_structure.py <changed-source-paths>` after code changes.
Use the matching language analyzer and record the result.
A missing parser or manual check is NOT VERIFIED, not PASS.
Refactor oversized functions or components before accepting the change.

## Identifier naming and code formatting

### Platform and toolchain rules

- Follow PEP 8 and the selected formatter configuration for Python source.
- Use four spaces for each indentation level. Do not mix tabs and spaces in Python indentation.
- Preserve Python special method names such as `__init__` and public protocol method names.

### Project conventions

- Use `snake_case` for functions, methods, variables, modules, and parameters.
- Use `PascalCase` for classes, `UPPER_SNAKE_CASE` for module constants, and `snake_case` for packages.
- Prefix a non-public implementation name with one underscore. Do not use double underscores without a specific need.
- Name tests `test_<behavior>` and fixtures for the behavior they represent.
- Name Boolean values with `is_`, `has_`, or `can_` when this improves their meaning.
- Use informative exception class names with the `Error` suffix when appropriate.
- Keep import order, quote style, wrapping, and trailing commas under one approved formatter.

### Verification

Run the project-pinned Ruff or Black formatter check and approved Python lint checks.

**Reference:** https://peps.python.org/pep-0008/

## File names and file placement

### Platform and toolchain rules

- Use `pyproject.toml` for modern Python packaging metadata when the selected build backend uses it.
- Keep importable package and module names valid Python identifiers.
- Name modules in lowercase, with underscores when needed, following PEP 8.
- Keep required `__init__.py` files and package resource declarations consistent with packaging.
- Preserve command entry points declared in project packaging metadata.

### Project conventions

- For installable packages, prefer `src/<package_name>/` over a second root package copy.
- Use snake_case module files, such as `order_service.py`.
- Group related features inside the package that owns them.
- Put tests in `tests/` using `test_<behavior>.py`, such as `test_order_service.py`.
- Keep safe fixtures in `tests/fixtures/`.
- Use `<package_name>/__main__.py` for `python -m` entry when required.
- Use package entry points instead of copied executable wrappers when possible.
- Keep wheels, virtual environments, caches, and reports out of tracked source.
- Use the approved service collector or OS state directory for runtime logs.
- Follow the selected Python framework's native paths when it prescribes them.

## Python dependency and ignore paths

Keep `pyproject.toml` and any approved lockfile under the selected packaging tool's rules.
Exclude locally generated `__pycache__/`, `*.pyc`, `.venv/`, `.pytest_cache/`, and `.mypy_cache/`.
Exclude locally generated `build/`, `dist/`, and Python test coverage outputs when applicable.
Do not remove the dependency manifest or checked-in test fixtures.
