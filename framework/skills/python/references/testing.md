# Python testing

1. Use pytest, unless the project uses another runner.
2. Test valid, invalid, missing, duplicate, and boundary values for each public function.
3. Test each expected exception, and the cleanup after it.
4. Test each protected operation with an allowed actor and a denied actor.
5. Test interrupted writes, retries, and duplicate jobs when the code has them.
6. Use synthetic data. Never put real credentials or personal data in a test or a fixture.
7. Replace network calls with fakes in unit tests. Test the real contract in integration tests.
8. Use the real database engine for integration tests. SQLite does not prove PostgreSQL or MySQL behavior.
9. Check that logs and error messages do not contain secrets. Use the `caplog` fixture.
10. Use `tmp_path` for files. Do not write in the project folder.
11. Measure coverage with `pytest --cov` when the project sets a coverage goal. Coverage does not prove correctness.
12. Run the formatter, the linter, the type checker, and the structure checker with the tests.
13. Record the commands, exit codes, test counts, Python version, and tested commit.
14. A mechanical Python test file has a target of 5 minutes or less. Stop that file at 15 minutes, or an earlier configured limit. The limits do not apply to other tests.
15. Clean up processes and background loops in teardown, also after a failure or timeout. Stop only work that the test started.
16. When a test hangs, capture safe diagnostic output. If needed, create a temporary, focused diagnostic test with additional logging. Keep secrets and personal data out of logs.
17. Run a diagnostic test only when the owner requests a test run. Remove temporary diagnostic code and logs after they are no longer needed.
