@echo off
title Smash Bros POS — Hosted Kiosk Mode
set URL=https://smashbros-pos.vercel.app

where msedge >nul 2>&1
if %errorlevel%==0 (
    start "" msedge --kiosk %URL% --edge-kiosk-type=fullscreen --kiosk-printing
    exit /b 0
)

if exist "C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe" (
    start "" "C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe" --kiosk %URL% --edge-kiosk-type=fullscreen --kiosk-printing
    exit /b 0
)

if exist "C:\Program Files\Google\Chrome\Application\chrome.exe" (
    start "" "C:\Program Files\Google\Chrome\Application\chrome.exe" --kiosk %URL% --kiosk-printing
    exit /b 0
)

start "" %URL%
