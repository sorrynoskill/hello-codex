# activate_venv.ps1
param (
    [string]$ProjectPath = "$env:USERPROFILE\Desktop\hello-codex"
)

Set-Location $ProjectPath

if (!(Test-Path ".\.venv\Scripts\Activate.ps1")) {
    Write-Host "❌ Nu s-a găsit .venv în $ProjectPath"
    exit 1
}

if ($env:VIRTUAL_ENV) {
    Write-Host "✅ Venv este deja activ: $env:VIRTUAL_ENV"
} else {
    Write-Host "🔄 Activez venv din $ProjectPath\.venv"
    & ".\.venv\Scripts\Activate.ps1"
}
