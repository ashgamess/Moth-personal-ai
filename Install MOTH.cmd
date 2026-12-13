@echo off
setlocal
cd /d "%~dp0"
where uv >nul 2>nul || (echo Install uv first: https://docs.astral.sh/uv/getting-started/installation/ & pause & exit /b 1)
where node >nul 2>nul || (echo Install Node.js 22 or newer first: https://nodejs.org/ & pause & exit /b 1)
where npm >nul 2>nul || (echo npm was not found. Reinstall Node.js with npm enabled. & pause & exit /b 1)
set "MOTH_HOME=%LOCALAPPDATA%\MOTH"
uv sync --locked --extra desktop --extra voice --extra browser --extra ultron-desktop --extra channel-gmail --extra channel-telegram --extra inference-cloud --extra inference-google --extra tools-search
if errorlevel 1 (pause & exit /b 1)
pushd frontend
npm ci
if errorlevel 1 (popd & pause & exit /b 1)
popd
echo.
echo Installation finished. Launch MOTH with Start MOTH.cmd
pause
