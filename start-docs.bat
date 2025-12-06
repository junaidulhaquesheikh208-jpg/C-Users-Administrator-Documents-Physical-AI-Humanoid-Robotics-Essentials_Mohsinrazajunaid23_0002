@echo off
setlocal
cd /d "%~dp0\docs"
set NODE_PATH=%CD%\..\node_modules
call ..\node_modules\.bin\docusaurus.cmd start