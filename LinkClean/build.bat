@echo off
chcp 65001 >nul
echo === LinkClean 打包脚本 ===
echo.

REM 检查 PyInstaller 是否安装
where pyinstaller >nul 2>&1
if %errorlevel% neq 0 (
    echo [错误] 未找到 PyInstaller，请先安装：
    echo   pip install pyinstaller
    exit /b 1
)

REM 清理旧文件
echo [1/3] 清理旧的构建文件...
if exist "build" rmdir /s /q "build"
if exist "dist" rmdir /s /q "dist"
if exist "release" rmdir /s /q "release"

REM 打包
echo [2/3] 开始打包...
pyinstaller --onefile --windowed --name "链接格式化工具" --clean src/main.py
if %errorlevel% neq 0 (
    echo [错误] 打包失败！
    exit /b 1
)

REM 移动到 release 目录
echo [3/3] 整理输出...
mkdir release
move "dist\链接格式化工具.exe" "release\链接格式化工具.exe" >nul

REM 清理 PyInstaller 临时文件
rmdir /s /q "build"
rmdir /s /q "dist"
del /q "链接格式化工具.spec" 2>nul

echo.
echo === 打包完成！===
echo 输出文件: release\链接格式化工具.exe
echo.
