@echo off
title find.fm Backend API (FastAPI)
cd /d "%~dp0backend"
echo ===================================================
echo   find.fm - FastAPI Backend Server
echo   Running on: http://127.0.0.1:8000
echo   Swagger Docs: http://127.0.0.1:8000/docs
echo ===================================================
.\venv\Scripts\uvicorn.exe main:app --host 127.0.0.1 --port 8000
pause

