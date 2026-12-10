@echo off
title Smash Bros POS — Remote Owner Phone Monitor (Cloudflare Tunnel)
cd /d "%~dp0"

echo ============================================================
echo   SMASH BROS — REMOTE PHONE MONITORING TUNNEL
echo ============================================================
echo This exposes your local POS securely over HTTPS so you can
echo open /owner on your phone from anywhere (QAR 0/month).
echo.

where cloudflared >nul 2>&1
if %errorlevel% neq 0 (
    echo [!] cloudflared is not installed yet.
    echo Run this 1-time command in PowerShell to install it free:
    echo     winget install Cloudflare.cloudflared
    echo Then close this window and double-click Start_Remote_Monitor_Tunnel.bat again.
    echo.
    pause
    exit /b 1
)

echo Look below for the https://....trycloudflare.com link,
echo then open:  ^<that-link^>/owner  on your phone and add to Home Screen!
echo.
cloudflared tunnel --url http://127.0.0.1:8765
pause
