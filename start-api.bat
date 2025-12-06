@echo off
setlocal
cd /d "%~dp0"
set NODE_PATH=%CD%\node_modules
call node_modules\.bin\nodemon.cmd --exec ts-node src/server.ts