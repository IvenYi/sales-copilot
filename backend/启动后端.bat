@echo off
chcp 65001 >nul
echo ========================================
echo   销售助手 - 后端服务启动
echo ========================================
echo.

cd /d "%~dp0"

if not exist "venv\Scripts\python.exe" (
    echo [错误] 虚拟环境不存在，请先运行安装脚本
    pause
    exit /b 1
)

echo [启动] 正在启动后端服务...
echo [信息] API 文档: http://localhost:8000/api/v1/docs
echo [信息] 健康检查: http://localhost:8000/health
echo.

venv\Scripts\python.exe run.py

pause
