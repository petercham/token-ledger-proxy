@echo off
chcp 936 >nul
rem Token 账本反代工具（Strata / Basalt 兼容） - Windows 启动（GBK + CRLF）
cd /d "%~dp0.."
set "PY=%~dp0..\.venv\Scripts\python.exe"
if not exist "%PY%" set "PY=%TOKEN_LEDGER_PYTHON%"
if not defined PY set "PY=python"
if not exist "%~dp0..\config.json" goto :init
goto :check
:init
"%PY%" %~dp0..\bootstrap.py --init
if errorlevel 1 goto :fail
:check
"%PY%" %~dp0..\bootstrap.py --check
if errorlevel 1 goto :fail
start "[看门狗] Token Ledger 总控看护（关掉=停看护）" /min "%PY%" %~dp0..\gateway\ledger_watchdog.py
echo 已启动守护进程，由它负责拉起账本服务。
echo 查看状态： "%PY%" %~dp0..\gateway\switch_proxy.py --check
goto :eof
:fail
echo 自检未通过，没有启动任何服务。按上面的提示修好配置后重试。
exit /b 1
