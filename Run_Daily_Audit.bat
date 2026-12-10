@echo off
title Smash Bros — Daily Food Cost & Inventory Audit
echo ========================================================
echo   SMASH BROS RESTAURANT — RUNNING DAILY AUDIT...
echo ========================================================
echo.

cd /d "%~dp0"
python Automation\daily_sales_and_variance_reporter.py

echo.
echo ========================================================
echo   AUDIT COMPLETE! Opening executive report in browser...
echo ========================================================

for /f "tokens=*" %%a in ('dir /b /od Automation\Daily_Food_Cost_Report_*.html') do set LATEST_REPORT=%%a
start "" "Automation\%LATEST_REPORT%"

pause
