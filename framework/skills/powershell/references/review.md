# PowerShell review checks

Run these with the checks in [security.md](security.md) and the `cli` skill's review checks.

- Commands are advanced functions with approved verbs and comment-based help.
- Parameters have types and validation attributes.
- Commands return objects. No `Format-*` or `Write-Host` output in place of results.
- Each change is behind `ShouldProcess`, and `-WhatIf` changes nothing.
- Failures that must stop the work use `-ErrorAction Stop`. Native exit codes are checked.
- Scripts use full names, not aliases. `Set-StrictMode` is on.
- The manifest lists exported functions by name.
- PSScriptAnalyzer passes. Each suppression has a reason.
- Pester tests ran on each supported edition. The results are recorded.
