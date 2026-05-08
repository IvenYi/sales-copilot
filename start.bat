@echo off
chcp 65001 >nul
title Sales Copilot - Starting...

echo.
echo ========================================
echo   Sales Copilot - Starting System
echo ========================================
echo.

cd /d "%~dp0"

REM Check backend virtual environment
if not exist "backend\venv\Scripts\python.exe" (
    echo [INFO] First run - Installing dependencies...
    echo.
    cd backend
    python -m venv venv
    call venv\Scripts\activate
    pip install -r requirements.txt -i https://pypi.tuna.tsinghua.edu.cn/simple
    cd ..
)

REM Check frontend dependencies
if not exist "node_modules" (
    echo [INFO] Installing frontend dependencies...
    echo.
    call npm install --registry=https://registry.npmmirror.com
)

echo [1/2] Starting backend service...
start "Backend" cmd /k "title Backend Service && cd /d "%~dp0backend" && venv\Scripts\python.exe run.py"
timeout /t 3 /nobreak >nul

echo [2/2] Starting frontend service...
start "Frontend" cmd /k "title Frontend Service && cd /d "%~dp0" && npm run dev"

echo.
echo ========================================
echo.
echo   System started successfully!
echo.
echo   Opening browser in 5 seconds...
echo.
echo   If browser doesn't open automatically:
echo   http://localhost:3000
echo.
echo ========================================
echo.

timeout /t 5 /nobreak >nul
start http://localhost:3000

echo   You can close this window now
echo.
pause >nul
