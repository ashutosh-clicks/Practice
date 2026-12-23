@echo off
title find.fm Launcher
echo ===================================================
echo   Launching find.fm Full-Stack Discovery Platform
echo ===================================================
echo.
echo Starting Backend API (Port 8000)...
start "find.fm Backend API" "%~dp0start_backend.bat"

echo Starting Frontend Dev Server (Port 3000)...
start "find.fm Frontend" "%~dp0start_frontend.bat"

echo.
echo Waiting 3 seconds for servers to start...
timeout /t 3 /nobreak >nul

echo Opening find.fm in your browser...
start http://localhost:3000

echo.
echo ===================================================
echo   Both servers are now running!
echo   - Backend:  http://127.0.0.1:8000
echo   - Frontend: http://localhost:3000
echo ===================================================
echo.
echo Keep the two opened command windows running while using find.fm.
echo This window will close automatically in 5 seconds.
timeout /t 5 >nul
