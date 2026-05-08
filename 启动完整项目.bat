@echo off
chcp 65001 >nul
echo ========================================
echo   销售助手 - 完整项目启动
echo ========================================
echo.

cd /d "%~dp0"

echo [1/2] 启动后端服务...
start "销售助手-后端" cmd /k "cd backend && venv\Scripts\python.exe run.py"
timeout /t 3 /nobreak >nul

echo [2/2] 启动前端服务...
start "销售助手-前端" cmd /k "npm run dev"

echo.
echo ========================================
echo   项目启动完成！
echo ========================================
echo.
echo 前端地址: http://localhost:3000
echo 后端地址: http://localhost:8000
echo API 文档: http://localhost:8000/api/v1/docs
echo.
echo 按任意键关闭此窗口...
pause >nul
