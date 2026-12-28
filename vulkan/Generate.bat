@echo off
setlocal
if not "%~1"=="" exit /b 2
powershell.exe -NoProfile -NonInteractive -ExecutionPolicy RemoteSigned -File "%~dp0cmake\Project.ps1" Generate
exit /b %errorlevel%
