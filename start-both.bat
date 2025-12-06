@echo off
setlocal

echo Starting API server...
start "API Server" cmd /c "start-api.bat"

timeout /t 3 /nobreak >nul

echo Starting Docs server...
start "Docs Server" cmd /c "start-docs.bat"

echo Both servers started in separate windows.