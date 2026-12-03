# PowerShell scripting

## Advanced functions

```powershell
function Remove-StaleReport {
    <#
    .SYNOPSIS
    Removes report files older than the given number of days.
    .PARAMETER Path
    The report folder.
    .PARAMETER Days
    Files older than this are removed.
    .EXAMPLE
    Remove-StaleReport -Path .\reports -Days 30 -WhatIf
    #>
    [CmdletBinding(SupportsShouldProcess, ConfirmImpact = 'High')]
    [OutputType([System.IO.FileInfo])]
    param(
        [Parameter(Mandatory)]
        [ValidateScript({ Test-Path -LiteralPath $_ -PathType Container })]
        [string] $Path,

        [ValidateRange(1, 3650)]
        [int] $Days = 30
    )

    $cutoff = (Get-Date).AddDays(-$Days)
    Get-ChildItem -LiteralPath $Path -File |
        Where-Object LastWriteTime -lt $cutoff |
        ForEach-Object {
            if ($PSCmdlet.ShouldProcess($_.FullName, 'Remove file')) {
                Remove-Item -LiteralPath $_.FullName -ErrorAction Stop
                $_
            }
        }
}
```

1. Use `-LiteralPath`, not `-Path`, for paths from input. `-Path` treats `[` and `*` as wildcards.
2. Set `ConfirmImpact = 'High'` for destructive commands, so PowerShell asks before it acts.
3. `-WhatIf` must not write, delete, or call a service. Test it.
4. Use parameter sets when different modes take different parameters.
5. Accept pipeline input with `ValueFromPipeline` or `ValueFromPipelineByPropertyName`, and do the work in a `process` block.

## Output

1. Write result objects to the pipeline. Use `[PSCustomObject]` for new result shapes.
2. Use `Write-Verbose`, `Write-Warning`, and `Write-Error` for messages. They use separate streams.
3. Use `Write-Host` only for text that a person must see in an interactive script.
4. Do not return different object types from one command.
5. For a script that another program runs, set the exit code with `exit <code>`. Follow the `cli` skill.

## Errors

1. Many cmdlets write non-terminating errors and continue. Add `-ErrorAction Stop` when the failure must stop the work.
2. Catch specific exception types first, then a general `catch` at the script boundary.
3. Clean up in `finally`.
4. Do not hide an error and report success.
5. Check `$LASTEXITCODE` after each native program.
6. Set `$PSNativeCommandUseErrorActionPreference = $true` in PowerShell 7.4 and later, so a failed native program stops the script.

## Editions

| Topic | PowerShell 7 | Windows PowerShell 5.1 |
| --- | --- | --- |
| Platforms | Windows, macOS, Linux | Windows only |
| File encoding default | UTF-8 without BOM | The system code page |
| Ternary `? :`, `??`, `&&`, `||` | Yes | No |
| `ForEach-Object -Parallel` | Yes | No |

1. Declare the minimum version in the module manifest or with `#Requires -Version 7.4`.
2. Save scripts that 5.1 runs as UTF-8 with BOM when they contain non-ASCII text.
3. Use `Join-Path` and `[System.IO.Path]` for paths. Do not hard-code `\` in cross-platform scripts.

## Performance

1. Filter at the source with `-Filter` or a query parameter. `Where-Object` filters after all items load.
2. Do not add to an array with `+=` in a loop. Use a `List[object]`, or collect the loop's output.
3. Do not call a remote service once per item when one batch call works.
