# PowerShell coding style

The names and folders here are examples. Use the project's recorded convention when it has one.

## Formatting

1. Use four spaces for indentation.
2. Use the One True Brace Style: the opening brace on the same line.
3. Write full command and parameter names. Do not use aliases, such as `gci` or `%`, in scripts.
4. Use the PSScriptAnalyzer formatting rules, or `Invoke-Formatter`, to check the layout.

## Names

| Element | Form | Example |
| --- | --- | --- |
| Exported command | Approved verb + singular `PascalCase` noun | `Get-Order` |
| Parameter | `PascalCase` | `-OrderId` |
| Local variable | `camelCase` | `$orderTotal` |
| Switch parameter | The behavior it turns on | `-IncludeArchived` |
| Module file | Module name | `Orders.psm1`, `Orders.psd1` |
| Test file | Command + `.Tests.ps1` | `Get-Order.Tests.ps1` |

1. Keep automatic variable names unchanged, such as `$PSItem` and `$PSCmdlet`.
2. Do not rename a published command or parameter. Add an alias for the old name when you must change it.

## Module layout

```text
Orders/
    Orders.psd1  Manifest, with the same base name as the folder
    Orders.psm1  Loads the function files
    Public/      One exported function per file: Get-Order.ps1
    Private/     Internal helpers
scripts/         Maintenance scripts
tests/           Pester tests
```

List exported functions by name in `FunctionsToExport` in the manifest. Do not use `*`.

## Run the checks

```powershell
Invoke-ScriptAnalyzer -Path . -Recurse -Settings PSGallery
Invoke-Pester -Path ./tests
```
