@echo off
chcp 65001 >nul
set PYTHONIOENCODING=utf-8
set PYTHONUTF8=1
echo ============================================================
echo X(Twitter) 视频下载器 - Web版启动脚本
echo ============================================================
echo.

echo 正在检查依赖...
python -c "import flask" 2>nul
if errorlevel 1 (
    echo [!] 未检测到Flask，正在安装...
    pip install flask
    echo.
)

echo [✓] 依赖检查完成
echo.
echo 正在启动Web服务器...
echo 请在浏览器中访问: http://localhost:5000
echo 按 Ctrl+C 停止服务器
echo ============================================================
echo.

python web_app.py

pause
