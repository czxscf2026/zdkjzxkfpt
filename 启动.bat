@echo off
chcp 65001 >nul
title Zhendong LAN Share

echo.
echo ========================================
echo   Zhendong Tech LAN Share v1.0.0
echo ========================================
echo.

cd /d "%~dp0"

where node >nul 2>&1
if errorlevel 1 (
    echo [ERROR] Node.js not installed
    echo Please download from https://nodejs.org
    pause
    exit /b 1
)

if not exist "node_modules" (
    echo Installing dependencies...
    call npm install --registry=https://registry.npmmirror.com
    echo.
)

echo Starting server...
echo.
node server.js

pause