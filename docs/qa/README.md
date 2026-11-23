# QA Case Library

Give each independent QA case a stable ID.
Use `CASE_FORMAT.md` for the required fields and writing rules.
Use approved document paths and descriptive filenames from the shared documentation guide.
Keep small cases with their requirement or create companion QA documents when useful.

Executable tests belong in `tests/` or the relevant source package.
Link every permanent QA case to the tests that verify its behavior.
A single QA case can require several executable assertions.

Keep actual execution results separate from permanent case definitions.
Use `RESULT_SCHEMA.json` for the structure of an execution record.
Include the case revision, exact tested revision, runner, actual result, and evidence.
Record human QA independently from automated QA.

Use `SECURITY_FIXTURES.md` for repeatable authorization tests.
Apply the current project's approved permission model to every fixture.
Do not create production-like test records without an approved requirement.
Do not treat missing tests as passing tests.

## Test file ownership

Store a test where the selected technology and test runner expect it.
Use one test owner for each feature or application target.
Keep synthetic fixture files under the related tests.
Store temporary test output outside tracked source directories.
Apply the file ownership rules in `../standards/CODING.md` and the selected technology guide.

Directory projects identify tested files with a saved manifest and content hashes.
