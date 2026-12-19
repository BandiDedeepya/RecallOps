@echo off
cd /d "%~dp0"
where py >nul 2>&1
if %errorlevel% equ 0 (
  py -3 setup_run.py
) else (
  python setup_run.py
)
pause
