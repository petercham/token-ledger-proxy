@echo off
chcp 936 >nul
cls
title [看门狗] Token Ledger 总控看护（关掉=停看护）
cd /d "%~dp0"
set "PY=%TOKEN_LEDGER_PYTHON%"
if not defined PY set "PY=D:\Strata\.venv\Scripts\python.exe"
if not exist "%PY%" set "PY=python"
echo.
echo   Token Ledger 总控看护
echo   网关 8080 / 引擎 8787 / ComfyUI 门面 8188(清单自报)
echo   服务没在跑会自动启动; 日志: ledger-watchdog.log 与 guard-*.log
echo   关闭此窗口 = 停止看护, 下次开机自动再起
echo.
"%PY%" "%~dp0watchdog-launcher.py"
pause
