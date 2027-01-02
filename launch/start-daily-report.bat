@echo off
chcp 936 >nul
title [daily] Token Ledger 日报调度常驻进程（关掉=日报停更）
rem start-daily-report.bat - human entry for the resident daily-report process (rev17x).
rem Same one-script-one-service form as start-proxy.bat: anchor path self-resolved,
rem zero new config keys (report_hour / report_minute / out_dir are existing keys).
setlocal
set "PY=%~dp0..\.venv\Scripts\python.exe"
if not exist "%PY%" set "PY=%TOKEN_LEDGER_PYTHON%"
if not defined PY set "PY=python"
cd /d "%~dp0.."
echo [start-daily-report] resident loop: boot catch-up + fire once per new day
"%PY%" %~dp0..\reporting\daily_report.py --config "%~dp0..\config.json" --loop
if "%~1"=="--no-pause" exit /b %ERRORLEVEL%
echo [start-daily-report] loop exited. Window stays open so you can read errors.
pause
