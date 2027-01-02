@echo off
chcp 936 >nul
cls
title [看门狗] Token Ledger 总控看护（关掉=停看护）
cd /d "%~dp0"
set "PY=%~dp0..\.venv\Scripts\python.exe"
if not exist "%PY%" set "PY=%TOKEN_LEDGER_PYTHON%"
if not defined PY set "PY=python"
rem 运行树才有 config.json；开发仓副本没有，误启会拉起一个无配置的看门狗
if not exist "%~dp0..\config.json" (
  echo [X] 这里不是运行树：本目录上一级没有 config.json。
  echo     服务请从运行树里启动（含 config.json 和 .work/logs/ 的那一份）。
  pause
  exit /b 1
)
echo.
echo   Token Ledger 总控看护
echo   网关 8080 / 引擎 8787 / ComfyUI 分段腿 8189(申报 gate_serve 现值)
echo   服务没在跑会自动启动; 日志: ledger-watchdog.log 与 guard-*.log
echo   关闭此窗口 = 停止看护, 下次开机自动再起
echo.
"%PY%" "%~dp0..\gateway\watchdog-launcher.py"
if errorlevel 1 pause
