@echo off
setlocal
chcp 65001 >nul
pwsh -NoProfile -ExecutionPolicy Bypass -File "%~dp0switch-celadon-theme.ps1" -Mode Keep -PageColors off
set "rc=%ERRORLEVEL%"
echo.
echo [exit %rc%]
pause
exit /b %rc%
