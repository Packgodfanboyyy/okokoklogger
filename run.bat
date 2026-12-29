@echo off
title Rick's LoggerBot Builder
cd /d "%~dp0"

where python >nul 2>&1
if errorlevel 1 (
    echo [!] Python not on PATH. Install Python 3.10+ first.
    pause
    exit /b 1
)

echo [*] Installing deps...
python -m pip install --quiet --upgrade pyinstaller discord.py-self pynput watchdog

echo [*] Launching builder UI...
python builder.py

if errorlevel 1 (
    echo [!] Builder crashed. See above.
)
pause
