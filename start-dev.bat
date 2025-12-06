@echo off
echo Starting Physical AI Textbook development servers...

REM Start API server in a new window
start "API Server" cmd /k "cd /d "%~dp0" && npx ts-node src/server.ts"

REM Start docs server in a new window after a short delay
timeout /t 3 /nobreak >nul
start "Docs Server" cmd /k "cd /d "%~dp0\docs" && npm run start"

echo Development servers started in separate windows.
pause