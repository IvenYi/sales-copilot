@echo off
chcp 65001 >nul
echo ========================================
echo   销售助手 - 后端依赖安装
echo ========================================
echo.

cd /d "%~dp0"

echo [1/3] 检查 Python 环境...
python --version >nul 2>&1
if errorlevel 1 (
    echo [错误] 未找到 Python，请先安装 Python 3.10+
    pause
    exit /b 1
)

echo [2/3] 创建虚拟环境...
if not exist "venv" (
    python -m venv venv
    echo [完成] 虚拟环境创建成功
) else (
    echo [跳过] 虚拟环境已存在
)

echo [3/3] 安装依赖包...
venv\Scripts\pip.exe install -r requirements.txt

echo.
echo ========================================
echo   安装完成！
echo ========================================
echo.
echo 运行 "启动后端.bat" 启动服务
echo.
pause
