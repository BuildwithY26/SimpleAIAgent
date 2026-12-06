@echo off
cd /d "%~dp0"

set "PYTHON="
if exist "%LOCALAPPDATA%\Programs\Python\Python312\python.exe" set "PYTHON=%LOCALAPPDATA%\Programs\Python\Python312\python.exe"
if not defined PYTHON if exist "%LOCALAPPDATA%\Programs\Python\Python311\python.exe" set "PYTHON=%LOCALAPPDATA%\Programs\Python\Python311\python.exe"
if not defined PYTHON if exist "%LOCALAPPDATA%\Programs\Python\Python310\python.exe" set "PYTHON=%LOCALAPPDATA%\Programs\Python\Python310\python.exe"
if not defined PYTHON (
    py -3 -c "import sys; raise SystemExit(0 if sys.version_info >= (3, 10) else 1)" >nul 2>nul
    if not errorlevel 1 set "PYTHON=py -3"
)
if not defined PYTHON (
    echo Python 3.10 or newer is required. Install Python 3.10+ and run start.bat again.
    goto end
)

if not exist .venv\Scripts\python.exe (
    if "%PYTHON%"=="py -3" (
        py -3 -m venv .venv
    ) else (
        "%PYTHON%" -m venv .venv
    )
)

.venv\Scripts\python.exe -c "import sys; raise SystemExit(0 if sys.version_info >= (3, 10) else 1)"
if errorlevel 1 (
    echo The existing .venv uses an unsupported Python version. Delete .venv, then run start.bat again.
    goto end
)

.venv\Scripts\python.exe -m pip install -r requirements.txt
if errorlevel 1 goto end
if not exist .env copy .env.example .env
findstr /C:"YOUR_API_KEY" .env >nul
if not errorlevel 1 (
 echo Add your Gemini API key to .env and run start.bat again.
 notepad .env
 goto end
)
.venv\Scripts\adk.exe web
:end
pause
