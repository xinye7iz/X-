@echo off

:: 清理 Python 缓存
echo 正在清理 __pycache__ 和 .pyc 文件...
del /s /q "D:\Python\PycharmProjects\PythonProject\projects\day 10\__pycache__" >nul 2>&1
for /r "D:\Python\PycharmProjects\PythonProject\projects\day 10" %%i in (*.pyc) do del "%%i" >nul 2>&1

:: 杀掉可能残留的 Flask 进程
echo 正在终止可能残留的 Flask 进程...
taskkill /f /im python.exe /t >nul 2>&1

:: 启动 Web 服务
echo 正在启动 Web 服务...
PowerShell -Command "Start-Process cmd.exe -ArgumentList '/c', 'D:\Python\PycharmProjects\PythonProject\projects\day 10\start_web.bat' -Wait"

pause