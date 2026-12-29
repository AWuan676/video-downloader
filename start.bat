@echo off
cd /d "%~dp0"
title Tai video - dong cua so nay de tat
if not exist .venv\Scripts\python.exe python -m venv .venv
.venv\Scripts\python -c "import flask, yt_dlp, curl_cffi" 2>nul
if errorlevel 1 (
  echo Lan dau chay, dang cai dat, doi chut...
  .venv\Scripts\python -m pip install -q --disable-pip-version-check -r requirements.txt
)
.venv\Scripts\python app.py
if errorlevel 1 pause
