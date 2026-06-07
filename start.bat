@echo off
chcp 65001 >nul
title 紫微斗数 · 专业排盘系统

cd /d "%~dp0backend"

echo.
echo   ╔══════════════════════════════════╗
echo   ║   紫 微 斗 数 · 专 业 排 盘   ║
echo   ╚══════════════════════════════════╝
echo.

REM 检查 Python
python --version >nul 2>&1
if errorlevel 1 (
    echo [X] 未找到 Python，请先安装 Python 3.9+
    echo     下载: https://www.python.org/downloads/
    pause
    exit /b 1
)
echo Python 版本:
python --version

echo.
echo [1/3] 检查/安装依赖...
pip install -r requirements.txt
if errorlevel 1 (
    echo.
    echo [X] 依赖安装失败
    pause
    exit /b 1
)
echo       依赖就绪

echo.
echo [2/3] 初始化数据库...
python -c "from app.core.database import init_db; init_db()" 2>nul
echo       数据库就绪

echo.
echo [3/3] 启动服务器...
echo.
echo   ┌─────────────────────────────────┐
echo   │  浏览器打开: http://127.0.0.1:5000  │
echo   │  按 Ctrl+C 停止服务器           │
echo   └─────────────────────────────────┘
echo.

start http://127.0.0.1:5000

python run.py

echo.
echo =============================
echo 服务器已停止。
echo 按任意键关闭此窗口...
echo =============================
pause
