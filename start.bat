@echo off
chcp 65001 >nul
title 紫微斗数 · 专业排盘系统

cd /d "%~dp0backend"

echo.
echo   ╔══════════════════════════════════╗
echo   ║   紫 微 斗 数 · 专 业 排 盘   ║
echo   ╚══════════════════════════════════╝
echo.

python --version >nul 2>&1
if errorlevel 1 (
    echo [X] 未找到 Python，请先安装 Python 3.9+
    echo     下载: https://www.python.org/downloads/
    pause
    exit /b 1
)

echo [1/3] 安装依赖...
pip install -r requirements.txt -q 2>nul
echo       完成

echo [2/3] 初始化数据库...
python setup_db.py

echo.
echo [3/3] 启动服务器...
echo.
echo   ┌─────────────────────────────────┐
echo   │  浏览器打开: http://127.0.0.1:5000  │
echo   │  按 Ctrl+C 停止服务器           │
echo   └─────────────────────────────────┘
echo.
timeout /t 1 /nobreak >nul
start http://127.0.0.1:5000

python run.py

echo.
echo 服务器已停止。
pause
