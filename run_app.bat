@echo off
setlocal
cd /d "%~dp0"
if not exist ".venv\Scripts\python.exe" (
  echo ERROR: Virtual environment not found. Run setup.bat first.
  pause
  exit /b 1
)
".venv\Scripts\python.exe" -c "import streamlit, pandas, reportlab" >nul 2>&1
if errorlevel 1 (
  echo ERROR: Required dependencies are missing. Run setup.bat.
  pause
  exit /b 1
)
echo Starting HypertensionGuard AI...
".venv\Scripts\python.exe" -m streamlit run app.py
if errorlevel 1 (
  echo ERROR: The application could not start.
  pause
  exit /b 1
)
