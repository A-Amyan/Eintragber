# Start this deployment snapshot locally without changing the existing Python preview.
$ErrorActionPreference = 'Stop'
$taskWorkspace = Split-Path -Parent $PSScriptRoot
$taskPort = 8796
$taskNode = (Get-Command node -ErrorAction Stop).Source
$taskExisting = Get-NetTCPConnection -LocalPort $taskPort -State Listen -ErrorAction SilentlyContinue
if ($taskExisting) {
    Write-Host "Port $taskPort is already in use. Open http://127.0.0.1:$taskPort/ or choose another preview port."
    exit 1
}
$taskOptions = @{
    FilePath = $taskNode
    ArgumentList = @((Join-Path $PSScriptRoot 'tools/local-preview.mjs'), "$taskPort")
    WorkingDirectory = $taskWorkspace
    WindowStyle = 'Hidden'
    PassThru = $true
    RedirectStandardOutput = (Join-Path $PSScriptRoot '.operator/preview.stdout.log')
    RedirectStandardError = (Join-Path $PSScriptRoot '.operator/preview.stderr.log')
}
$taskPreview = Start-Process @taskOptions
Write-Host "Local preview: http://127.0.0.1:$taskPort/ (process $($taskPreview.Id))"
