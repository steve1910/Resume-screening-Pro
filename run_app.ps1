$ErrorActionPreference = "Stop"
Set-Location -Path $PSScriptRoot
$env:STREAMLIT_BROWSER_GATHER_USAGE_STATS = "false"

if (-not (Test-Path ".\.venv\Scripts\python.exe")) {
    Write-Host "Creating virtual environment..."
    py -3 -m venv .venv
}

try {
    & ".\.venv\Scripts\python.exe" -c "import streamlit" | Out-Null
} catch {
    Write-Host "Installing project dependencies..."
    & ".\.venv\Scripts\python.exe" -m pip install -r requirements.txt
}

Write-Host "Starting Resume Screening app..."
Write-Host "Open this URL if the browser does not open automatically: http://127.0.0.1:8501"
Start-Job -ScriptBlock {
    Start-Sleep -Seconds 5
    Start-Process "http://127.0.0.1:8501"
} | Out-Null
& ".\.venv\Scripts\python.exe" -m streamlit run app.py --server.address 127.0.0.1 --server.port 8501 --server.headless true --browser.gatherUsageStats false
