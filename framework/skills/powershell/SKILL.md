---
name: powershell
description: PowerShell standards for scripts and modules - editions, advanced functions, parameters, pipeline output, ShouldProcess, errors, security, PSScriptAnalyzer, and Pester tests. Use when writing, changing, reviewing, or testing a .ps1, .psm1, or .psd1 file, or PowerShell commands in CI.
license: MIT
metadata:
  author: "Joe Lippeatt"
  copyright: "Copyright (c) 2026 Joe Lippeatt"
  source: "https://github.com/ext237/developer-framework"
  notice: "Keep the license and copyright notice in each copy of this skill."
---

# PowerShell

These rules apply to PowerShell scripts and modules. The `cli` skill applies to each script that people or other programs run: help, output, exit codes, and dry runs.

## Always apply

1. Record the supported editions: PowerShell 7 (cross-platform), Windows PowerShell 5.1, or both. Test on each one.
2. Start each script and module with `Set-StrictMode -Version Latest`.
3. Write commands as advanced functions with `[CmdletBinding()]` and an approved `Verb-Noun` name. Check verbs with `Get-Verb`.
4. Declare each parameter with a type and validation attributes, such as `[Parameter(Mandatory)]` and `[ValidateSet()]`.
5. Return objects, not formatted text. Do not use `Format-*` or `Write-Host` for results.
6. Add `SupportsShouldProcess` to each command that changes something, and call `$PSCmdlet.ShouldProcess()` before each change.
7. Use `-ErrorAction Stop` and `try`/`catch` for failures that must stop the work.
8. Never use `Invoke-Expression` with input. Call native programs with an argument array.
9. Use `[securestring]`, `[pscredential]`, or the SecretManagement module for secrets. Never put them in plain text.
10. Add comment-based help to each exported command.
11. Run PSScriptAnalyzer before you hand in a change. Fix each finding, or suppress one with a reason.
12. Do not add a module from the PowerShell Gallery without human approval.

## Read more only when needed

| When the task involves | Read |
| --- | --- |
| Parameters, pipeline input and output, help, errors, modules, editions | [references/scripting.md](references/scripting.md) |
| Input, Invoke-Expression, credentials, execution policy, remoting, local services | [references/security.md](references/security.md) |
| Names, formatting, module layout | [references/coding-style.md](references/coding-style.md) |
| Writing or running tests | [references/testing.md](references/testing.md) |
| Reviewing a script or module | [references/review.md](references/review.md) and [references/security.md](references/security.md) |

## Tools

- [tools.json](tools.json): PowerShell 7, PSScriptAnalyzer, and Pester.
