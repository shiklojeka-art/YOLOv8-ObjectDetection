@echo off
title AI Game Bot Setup & Run
echo ===================================================
echo      AI Game Bot - Windows Installer & Launcher
echo ===================================================
echo.

:: Check if Python is installed
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo [ERROR] Python is not found!
    echo Please install Python 3.10 or newer from https://www.python.org/downloads/
    echo Make sure to check "Add Python to PATH" during installation.
    echo.
    pause
    exit
)

:: Create Virtual Environment if it doesn't exist
if not exist "venv" (
    echo [INFO] Creating virtual environment...
    python -m venv venv
)

:: Activate Virtual Environment
call venv\Scripts\activate.bat

:: Install Requirements
echo [INFO] Checking dependencies...
pip install -r requirements.txt

:: Run the Bot
echo.
echo [INFO] Starting the Bot...
echo [INSTRUCTION] Press F1 to Train. Press F2 to Play.
echo.
python main.py

pause
