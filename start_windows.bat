@echo off
setlocal
cd /d "%~dp0"

echo ====================================
echo   C++ Programming Error Advisor
echo ====================================

where py >nul 2>nul
if errorlevel 1 (
    echo ERROR: Python Launcher was not found.
    echo Install Python 3 and enable the Python Launcher.
    pause
    exit /b 1
)

if not exist ".venv\Scripts\python.exe" (
    echo Creating Python virtual environment...
    py -3 -m venv .venv
    if errorlevel 1 (
        echo ERROR: Could not create the virtual environment.
        pause
        exit /b 1
    )
)

echo Installing/checking Python dependencies...
".venv\Scripts\python.exe" -m pip install --upgrade pip
if errorlevel 1 goto :failed
".venv\Scripts\python.exe" -m pip install -r python_dependencies.txt
if errorlevel 1 goto :failed

if not exist "api_config.env" (
    echo.
    echo No api_config.env file found.
    copy "api_config_template.env" "api_config.env" >nul
    echo Created api_config.env from api_config_template.env.
    echo Open api_config.env, add your GEMINI_API_KEY, then run this launcher again.
    pause
    exit /b 1
)

echo.
echo Starting C++ Programming Error Advisor...
".venv\Scripts\python.exe" -m streamlit run user_interface.py
goto :eof

:failed
echo.
echo ERROR: Dependency installation failed.
pause
exit /b 1
