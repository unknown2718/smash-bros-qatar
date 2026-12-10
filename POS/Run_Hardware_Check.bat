@echo off
title Smash Bros POS — Hardware & Printer Discovery
cd /d "%~dp0"
if exist ".venv\Scripts\python.exe" (
    ".venv\Scripts\python.exe" hardware_check.py
) else (
    python hardware_check.py
)
echo.
pause
