# Python review checks

Run these with the checks in [security.md](security.md).

- Functions follow the `code-design` skill. Security-sensitive logic is in its own named function.
- The structure checker reports no unresolved REVIEW items, and each `structure-reviewed:` reason is convincing.
- Public functions have type annotations. The type checker passes without new `# type: ignore` comments.
- Structured data uses data classes, typed dictionaries, or validated models, not loose dictionaries.
- No mutable default arguments.
- Expected failures raise specific exceptions. Nothing catches `Exception` to hide an error.
- Files, connections, and locks use `with`. Network calls have timeouts.
- Async code does not call blocking functions. Each task is awaited or owned by a task group.
- No query or remote call runs inside a loop where one batch call works.
- Docstrings are present and match the behavior.
- No new package without approval. The lock file changed with `pyproject.toml`.
- Ruff, the type checker, the structure checker, pytest, and pip-audit ran. The commands and exit codes are recorded.
