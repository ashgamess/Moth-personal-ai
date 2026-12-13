@echo off
setlocal
cd /d "%~dp0"
set "MOTH_HOME=%LOCALAPPDATA%\MOTH"
set "OMNIROUTE_LOCAL_FALLBACK=qwen3:4b-instruct"
set "MOTH_VISION_MODEL=gemma3:4b"
if not exist ".venv\Scripts\pythonw.exe" (
  echo MOTH is not installed yet. Run Install MOTH.cmd first.
  pause
  exit /b 1
)
start "" ".venv\Scripts\pythonw.exe" -m ultron.ultron_desktop --open
