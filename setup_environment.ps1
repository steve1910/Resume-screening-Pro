$ErrorActionPreference = "Stop"
Set-Location -Path $PSScriptRoot

if (-not (Test-Path ".\.venv\Scripts\python.exe")) {
    Write-Host "Creating virtual environment..."
    & "C:\Users\ELCOT\AppData\Local\Programs\Python\Python312\python.exe" -m venv .venv
}

Write-Host "Installing project dependencies..."
& ".\.venv\Scripts\python.exe" -m pip install -r requirements.txt

Write-Host ""
Write-Host "Environment setup complete."
Write-Host "Start the app with: .\run_app.ps1"
