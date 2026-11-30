@echo off
setlocal
cd /d "%~dp0"
title Changlong Flor Studio
where ffmpeg >nul 2>nul
if errorlevel 1 (
  echo Install FFmpeg first: winget install Gyan.FFmpeg
  pause
  exit /b 1
)
if not exist ".venv\Scripts\python.exe" (
  py -3.11 -m venv .venv
  if errorlevel 1 goto failed
)
if not exist ".venv\studio-installed" (
  ".venv\Scripts\python.exe" -m pip install -r requirements.txt
  if errorlevel 1 goto failed
  echo installed>".venv\studio-installed"
)
set PEAKCUT_HOST=127.0.0.1
set PEAKCUT_PORT=8765
set PEAKCUT_PUBLIC_URL=http://127.0.0.1:8765
set PEAKCUT_ACCOUNTS=0
".venv\Scripts\python.exe" -m studio.launch
if errorlevel 1 goto failed
exit /b 0
:failed
echo Studio setup did not complete. Review the error above.
pause
exit /b 1
