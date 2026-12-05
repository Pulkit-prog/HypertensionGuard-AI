@echo off
setlocal
cd /d "%~dp0"
echo [1/4] Checking Python...
python --version >nul 2>&1
if errorlevel 1 (
  echo ERROR: Python was not found. Install Python 3.10 or newer and enable "Add Python to PATH".
  pause
  exit /b 1
)
python -c "import sys; sys.exit(0 if sys.version_info >= (3,10) else 1)"
if errorlevel 1 (
  echo ERROR: Python 3.10 or newer is required.
  pause
  exit /b 1
)
echo [2/4] Creating virtual environment...
if not exist ".venv" python -m venv .venv
if errorlevel 1 (
  echo ERROR: Could not create .venv.
  pause
  exit /b 1
)
".venv\Scripts\python.exe" -c "import sys; sys.exit(0 if sys.version_info >= (3,10) else 1)"
if errorlevel 1 (
  echo ERROR: The existing .venv uses Python older than 3.10.
  echo Recreate .venv with Python 3.10 or newer, then run setup.bat again.
  pause
  exit /b 1
)
echo [3/4] Upgrading pip and installing dependencies...
".venv\Scripts\python.exe" -m pip install --upgrade pip
if errorlevel 1 (
  echo ERROR: Could not upgrade pip.
  pause
  exit /b 1
)
".venv\Scripts\python.exe" -m pip install -r requirements.txt
if errorlevel 1 (
  echo ERROR: Dependency installation failed.
  pause
  exit /b 1
)
echo [4/4] Setup complete.
echo Run run_app.bat to start HypertensionGuard AI.
pause
