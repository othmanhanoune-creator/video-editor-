@echo off
setlocal
cd /d "%~dp0"
powershell -NoProfile -ExecutionPolicy Bypass -File "%~dp0setup-free-studio.ps1"
if errorlevel 1 (
  echo.
  echo Setup stopped. Read the message above.
  pause
)
