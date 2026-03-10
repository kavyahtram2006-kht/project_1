@echo off
echo ===================================================
echo   KrishiTech - Starting Production Server
echo ===================================================
echo.
echo Installing dependencies (if any are missing)...
call npm install
echo.
echo Starting the application...
echo The application will open in your default browser automatically.
start http://localhost:3000
node server.js
pause
