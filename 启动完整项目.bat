@echo off
chcp 65001 >nul
title 销售助手 - 启动中...
color 0A

echo.
echo    ╔════════════════════════════════════════╗
echo    ║                                        ║
echo    ║         销售助手 - Sales Copilot       ║
echo    ║                                        ║
echo    ╚════════════════════════════════════════╝
echo.
echo    正在为您启动系统，请稍候...
echo.

cd /d "%~dp0"

REM 检查后端虚拟环境
if not exist "backend\venv\Scripts\python.exe" (
    echo    [提示] 首次运行需要安装依赖，这可能需要几分钟...
    echo.
    cd backend
    python -m venv venv
    call venv\Scripts\activate
    pip install -r requirements.txt -i https://pypi.tuna.tsinghua.edu.cn/simple
    cd ..
)

REM 检查前端依赖
if not exist "node_modules" (
    echo    [提示] 正在安装前端依赖，请稍候...
    echo.
    call npm install --registry=https://registry.npmmirror.com
)

echo    [1/2] 启动后端服务...
start "销售助手-后端" cmd /k "title 销售助手-后端服务 && cd /d "%~dp0backend" && venv\Scripts\python.exe run.py"
timeout /t 3 /nobreak >nul

echo    [2/2] 启动前端服务...
start "销售助手-前端" cmd /k "title 销售助手-前端服务 && cd /d "%~dp0" && npm run dev"

echo.
echo    ════════════════════════════════════════
echo.
echo    ✓ 启动完成！
echo.
echo    系统将在 5 秒后自动打开浏览器...
echo.
echo    如果浏览器没有自动打开，请手动访问：
echo    http://localhost:3000
echo.
echo    ════════════════════════════════════════
echo.

REM 等待5秒后自动打开浏览器
timeout /t 5 /nobreak >nul
start http://localhost:3000

echo    您可以关闭此窗口了
echo.
pause >nul
