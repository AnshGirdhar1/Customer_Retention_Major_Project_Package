@echo off
setlocal
cd /d "%~dp0"

where py >nul 2>nul
if %errorlevel%==0 (
    set PY=py
) else (
    set PY=python
)

if not exist ".venv" (
    echo Creating Python virtual environment...
    %PY% -m venv .venv
    if errorlevel 1 goto error
)

echo Installing required packages...
".venv\Scripts\python.exe" -m pip install --upgrade pip
".venv\Scripts\python.exe" -m pip install -r requirements.txt
if errorlevel 1 goto error

echo Starting Customer Retention demo...
".venv\Scripts\python.exe" -m streamlit run app.py
goto end

:error
echo.
echo Something went wrong. Check that Python 3.10 or newer is installed.
pause

:end
endlocal
