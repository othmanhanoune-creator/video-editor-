@echo off
setlocal
cd /d "%~dp0"
if not exist ".venv\Scripts\python.exe" (
  echo Run RUN-FREE-STUDIO.bat first and leave its window open.
  pause
  exit /b 1
)
".venv\Scripts\python.exe" test-full-pipeline.py %*
pause
