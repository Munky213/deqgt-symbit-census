# No admin rights required, no execution policy is changed.
param(
    [ValidateSet('demo', 'capture', 'verify-ledger')][string]$Operation = 'demo',
    [string]$Value = '',
    [string]$Ledger = ''
)
$ErrorActionPreference = 'Stop'
Push-Location $PSScriptRoot
try {
    switch ($Operation) {
        'demo' {
            if ($Ledger) { & python -m deqgt_symbit demo --ledger $Ledger }
            else { & python -m deqgt_symbit demo }
        }
        'capture' {
            if (-not $Value) { throw 'Supply -Value with ratio or decimal text.' }
            & python -m deqgt_symbit capture $Value
        }
        'verify-ledger' {
            if (-not $Ledger) { throw 'Supply -Ledger with path to JSONL audit.' }
            & python -m deqgt_symbit verify-ledger $Ledger
        }
    }
    if ($LASTEXITCODE -ne 0) { throw "Python bridge refused or failed (exit code $LASTEXITCODE)." }
} finally {
    Pop-Location
}
