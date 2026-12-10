@echo off
title Smash Bros POS — Launcher
cd /d "%~dp0"

if not exist ".venv\Scripts\python.exe" (
    echo Virtual environment not found. Please run Install_SmashBros_POS.bat first.
    pause
    exit /b 1
)

echo Starting Smash Bros POS Server on http://127.0.0.1:8765 ...
start "SmashBros POS Server" /min ".venv\Scripts\python.exe" -m uvicorn backend.server:app --host 0.0.0.0 --port 8765

timeout /t 2 /nobreak >nul

:: Launch Edge or Chrome in full-screen kiosk mode
where msedge >nul 2>&1
if %errorlevel%==0 (
    start "" msedge --kiosk http://127.0.0.1:8765 --edge-kiosk-type=fullscreen
    exit /b 0
)

if exist "C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe" (
    start "" "C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe" --kiosk http://127.0.0.1:8765 --edge-kiosk-type=fullscreen
    exit /b 0
)

if exist "C:\Program Files\Google\Chrome\Application\chrome.exe" (
    start "" "C:\Program Files\Google\Chrome\Application\chrome.exe" --kiosk http://127.0.0.1:8765
    exit /b 0
)

start "" http://127.0.0.1:8765
