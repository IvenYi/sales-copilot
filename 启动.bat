@echo off
chcp 65001 >nul
echo ========================================
echo    销售助手 - 一键启动
echo ========================================
echo.

REM 检查 Python 是否安装
python --version >nul 2>&1
if errorlevel 1 (
    echo [错误] 未检测到 Python，请先安装 Python 3.10+
    echo 下载地址: https://www.python.org/downloads/
    pause
    exit /b 1
)

REM 检查 Node.js 是否安装
node --version >nul 2>&1
if errorlevel 1 (
    echo [错误] 未检测到 Node.js，请先安装 Node.js 18+
    echo 下载地址: https://nodejs.org/
    pause
    exit /b 1
)

echo [1/4] 检查前端依赖...
if not exist "node_modules" (
    echo 首次运行，正在安装前端依赖...
    call npm install
)

echo [2/4] 检查后端依赖...
if not exist "backend\venv" (
    echo 首次运行，正在创建 Python 虚拟环境...
    cd backend
    python -m venv venv
    call venv\Scripts\activate
    pip install -r requirements.txt
    cd ..
)

echo [3/4] 启动后端服务...
cd backend
start "销售助手-后端" cmd /k "venv\Scripts\activate && uvicorn app.main:app --host 0.0.0.0 --port 8000"
cd ..

timeout /t 3 /nobreak >nul

echo [4/4] 启动前端服务...
start "销售助手-前端" cmd /k "npm run dev"

echo.
echo ========================================
echo    启动完成！
echo ========================================
echo.
echo 前端地址: http://localhost:3000
echo 后端地址: http://localhost:8000
echo.
pause
