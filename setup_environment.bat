@echo off
cd /d "%~dp0"

if not exist ".venv\Scripts\python.exe" (
    echo Creating virtual environment...
    "C:\Users\ELCOT\AppData\Local\Programs\Python\Python312\python.exe" -m venv .venv
)

echo Installing project dependencies...
".venv\Scripts\python.exe" -m pip install -r requirements.txt

echo.
echo Environment setup complete.
echo Start the app with: run_app.bat
pause
