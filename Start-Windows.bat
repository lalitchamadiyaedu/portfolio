@echo off
cd /d "%~dp0"
where py >nul 2>nul
if errorlevel 1 (python setup_local.py) else (py -3 setup_local.py)
pause
