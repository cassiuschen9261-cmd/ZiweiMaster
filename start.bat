@echo off
chcp 65001 >nul
title 紫微斗数排盘系统

REM 使用系统 Python (有 Flask 的环境)
set PYTHON=C:\Users\94725\AppData\Local\Programs\Python\Python311\python.exe

cd /d "%~dp0backend"

echo.
echo ========================================
echo     紫 微 斗 数  ·  专 业 排 盘
echo ========================================
echo.

REM 检查 Python
%PYTHON% --version
if errorlevel 1 (
    echo [错误] 未找到 Python
    pause
    exit /b 1
)

echo.
echo [1/3] 检查依赖...
%PYTHON% -m pip install -r requirements.txt -q
echo   完成

echo.
echo [2/3] 初始化数据库...
%PYTHON% -c "from app.core.database import init_db; init_db()" 2>nul
echo   完成

echo.
echo [3/3] 启动服务器...
echo.
echo   浏览器打开: http://127.0.0.1:5000
echo   按 Ctrl+C 停止服务器
echo.

start http://127.0.0.1:5000

%PYTHON% run.py

echo.
echo ============================
echo    服务器已停止
echo ============================
pause
