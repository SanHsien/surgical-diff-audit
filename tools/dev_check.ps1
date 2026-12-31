#requires -Version 7.0
[CmdletBinding()]
param()

Set-StrictMode -Version Latest
$ErrorActionPreference = 'Stop'

$repoRoot = Split-Path -Parent $PSScriptRoot
Set-Location -LiteralPath $repoRoot

function Invoke-Step {
    param([Parameter(Mandatory)][string]$Label, [Parameter(Mandatory)][scriptblock]$Body)
    Write-Host "==> $Label"
    & $Body
    if ($LASTEXITCODE -ne 0) { throw "$Label failed with exit code $LASTEXITCODE" }
}

Invoke-Step 'Unit and contract tests' { python -m unittest discover -s tests -v }
Invoke-Step 'Documentation links' { python tools/check_links.py }
Invoke-Step 'CLI help smoke' { python tools/audit_surgical_diff.py --help }

Write-Host 'DEV CHECK PASSED' -ForegroundColor Green
