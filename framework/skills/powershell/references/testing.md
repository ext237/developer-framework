# PowerShell testing

The `cli` skill's `references/testing.md` applies. This file adds the PowerShell rules.

1. Write tests with Pester 5. Put them in `tests/`, named `<Command>.Tests.ps1`.
2. Test parameter validation: missing, wrong type, and out-of-range values.
3. Test `-WhatIf`. Nothing changes. Use `Should -Invoke` with `-Times 0` on the mocked change command.
4. Test pipeline input by value and by property name.
5. Test a denied permission, a missing file, and a partial failure.
6. Use `TestDrive:` for files. Never run a destructive test in the project folder.
7. Mock external commands and services with `Mock`.
8. Run the tests on each supported edition: PowerShell 7, and Windows PowerShell 5.1 when supported.
9. Run PSScriptAnalyzer with the tests.
10. Record the editions, the commands, the results, and the tested commit.
