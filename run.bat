@echo off
setlocal

echo Inventory ^& Reorder Intelligence Pipeline
pause

set VENV_DIR=venv
set PYTHON=%VENV_DIR%\Scripts\python.exe

echo.
<nul set /p=Checking virtual environment...

REM Create venv if it doesn't exist
if not exist "%PYTHON%" (
    python -m venv "%VENV_DIR%" >nul 2>&1
    echo CREATED
) else (
    echo FOUND
)

REM Upgrade pip
<nul set /p=Upgrading pip...
"%PYTHON%" -m pip install --upgrade pip >nul 2>&1

echo SUCCESS

REM Install project dependencies
<nul set /p=Installing dependencies...
"%PYTHON%" -m pip install -e ".[dev]" >nul

if errorlevel 1 (
    echo FAILED
    pause
    exit /b 1
) else (
    echo SUCCESS
)

REM Run pipeline
echo.
"%PYTHON%" pipelines\run_full_pipeline.py

echo.
echo Pipeline complete.
echo.
echo Launching Jupyter...

start "" /min "%PYTHON%" -m jupyter lab notebooks

echo Jupyter is running in the background.
echo.
echo To stop Jupyter:
echo - Close the browser tab AND
echo - Press CTRL+C in the Jupyter window
echo.
echo You can close this window when finished.
pause