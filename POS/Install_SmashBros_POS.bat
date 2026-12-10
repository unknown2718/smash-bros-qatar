@echo off
title Smash Bros POS — One-Time Installer
cd /d "%~dp0"
echo ============================================================
echo   SMASH BROS POS — INSTALLING LOCAL ENVIRONMENT
echo ============================================================
echo.

if not exist ".venv\Scripts\python.exe" (
    echo Creating Python virtual environment...
    python -m venv .venv
)

echo Upgrading pip and installing dependencies...
".venv\Scripts\python.exe" -m pip install --upgrade pip
".venv\Scripts\python.exe" -m pip install -r requirements.txt

echo.
echo ============================================================
echo   INSTALL COMPLETE!
echo   Next: Run Run_Hardware_Check.bat on the kiosk PC, or
echo   double-click Start_SmashBros_POS.bat to launch the POS.
echo ============================================================
pause
