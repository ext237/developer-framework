# PowerShell Code Standard

**Use when:** Work includes PowerShell scripts, modules, or Windows automation commands.

Read `CLI.md` for command contracts, exit codes, safety, and background jobs.

## Compatibility and interface

1. Record whether the script supports Windows PowerShell 5.1 or PowerShell 7+.
2. Test on each declared PowerShell edition and platform.
3. Use approved `Verb-Noun` names for exported functions.
4. Use parameter attributes for required inputs and validated values.
5. Define parameter sets when different modes accept different inputs.
6. Use named parameters for complex calls and unattended automation.
7. Return structured objects for machine results.
8. Do not mix formatted display text into a structured pipeline result.
9. Use approved comment-based help for exported commands and modules.
10. Explain important errors, permissions, and side effects in the help.

## Safety and authorization

1. Use `SupportsShouldProcess` and `$PSCmdlet.ShouldProcess()` for state-changing advanced functions.
2. Verify that `-WhatIf` does not write, delete, or trigger hidden side effects.
3. Respect `-Confirm` and the approved policy for destructive work.
4. Reject untrusted input before building paths, commands, or remote requests.
5. Do not use `Invoke-Expression` on untrusted text.
6. Use parameter-safe native command invocation rather than string evaluation.
7. Require trusted identity and current authorization for protected operations.
8. Check the requested record and fields before reading or writing data.
9. Do not treat a local process, service account, or Windows login as universal authority.
10. Restrict credentials and secrets to approved secure stores.
11. Never disable execution restrictions to bypass a failed security check.
12. Obtain human project manager approval for each new PowerShell module.

## Errors, jobs, and logging

1. Use terminating errors for failures that must stop the operation.
2. Handle nonterminating errors with explicit error-action policy when required.
3. Use `try`, `catch`, and `finally` for expected cleanup and recovery.
4. Do not turn an error into a successful process exit status.
5. Limit retries and keep repeated operations idempotent where required.
6. Preserve pipeline input and output behavior for exported functions.
7. Keep verbose and debug output free of private values.
8. Use structured event names and safe correlation IDs for long-running jobs.
9. Bind local listener endpoints explicitly to `127.0.0.1`.
10. Validate HTTP Host authority if a PowerShell command exposes an HTTP service.

## Tests and performance

1. Run PSScriptAnalyzer with the approved project rules.
2. Run Pester or the approved automated test runner.
3. Test `-WhatIf`, `-Confirm`, pipeline input, and parameter validation.
4. Test denied permissions, malformed input, and partial failure.
5. Test edition compatibility for supported PowerShell versions.
6. Measure pipeline cost, subprocess count, and memory usage.
7. Avoid repeated remote calls and full-array materialization in large pipelines.
8. Record test versions, command outputs, exact commit, and failures.
9. Run the shared performance impact assessment for every script change.
10. Run `tools/check_code_structure.py` and record PowerShell as NOT VERIFIED without an approved analyzer.
11. Require manual function and script complexity review.

## Official reference

[PowerShell analyzer rules](https://learn.microsoft.com/en-us/powershell/utility-modules/psscriptanalyzer/rules-recommendations)
