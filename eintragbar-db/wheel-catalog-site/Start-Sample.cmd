@echo off
setlocal
set "PY=%~dp0..\..\.venv\Scripts\python.exe"
if not exist "%PY%" set "PY=python"
"%PY%" -B -X utf8 "%~dp0sample_workshop.py" %*
