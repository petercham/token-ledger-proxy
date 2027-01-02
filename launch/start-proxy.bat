@echo off
chcp 936 >nul
title [8080] Token Ledger 反代网关（关掉=断服务）
rem start-proxy.bat - human entry for the 8080 ledger proxy (rev17b).
rem The watchdog relaunches the proxy through THIS script too, so one script
rem defines one service everywhere (manual boot == watchdog boot).
setlocal
rem Interpreter default order (OPS-1215-BATPY-1): TOKEN_LEDGER_PYTHON override ->
rem host primary (3.11.5 + aiohttp 3.8.5, same lineage as config proxy_launch) ->
rem .venv -> bare python (fallback arms kept = portable to other machines).
rem 宿主面值例外白纸（OPS-1215-BATPY-1）：anaconda 面值入 git tracked bat＝先例 watchdog-console.bat 面值文案；fail-soft 降级臂保留＝无 aiohttp 谱系装载腿一行归因不变。
set "PY=%TOKEN_LEDGER_PYTHON%"
if not defined PY if exist "C:\ProgramData\anaconda3\python.exe" set "PY=C:\ProgramData\anaconda3\python.exe"
if not defined PY if exist "%~dp0..\.venv\Scripts\python.exe" set "PY=%~dp0..\.venv\Scripts\python.exe"
if not defined PY set "PY=python"
echo [start-proxy] interpreter=%PY%
cd /d "%~dp0.."
echo [start-proxy] proxy on 8080
"%PY%" %~dp0..\gateway\collector_proxy.py --config "%~dp0..\config.json"
if "%~1"=="--no-pause" exit /b %ERRORLEVEL%
echo [start-proxy] proxy exited. Window stays open so you can read errors.
pause
