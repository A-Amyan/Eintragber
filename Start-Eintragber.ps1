param([int]$Port = 8795)
$ErrorActionPreference = 'Stop'
$ProjectRoot = $PSScriptRoot
$Python = Join-Path $ProjectRoot '.venv/Scripts/python.exe'
if (!(Test-Path -LiteralPath $Python)) { $Python = 'python' }
& $Python -B (Join-Path $ProjectRoot 'run.py') --port $Port
